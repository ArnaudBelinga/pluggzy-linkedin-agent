#!/usr/bin/env python3
"""
detect.py - a five-check panel for drafts, in English or French.

Five local heuristics: rhythm, concrete detail, stock words, typography, voice.
Each returns 0 to 100, higher reads more human. Nothing is uploaded.

It is a style check. It is NOT GPTZero, Originality, Copyleaks or Turnitin, it
does not call them, and it cannot predict what they will say.

  python3 detect.py draft.txt
  python3 detect.py before.txt after.txt
  python3 detect.py draft.txt --json
  python3 detect.py draft.txt --strict      exit 1 unless the verdict is good
"""
import argparse
import json
import os
import re
import statistics
import sys
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import humanize as hz  # noqa: E402

CHECKS = ["BURSTINESS", "SPECIFICITY", "SLOP DENSITY", "FINGERPRINT", "VOICE"]
MIN_WORDS = 25      # below this, rhythm, detail and voice cannot be judged
PERSON = {
    "en": r"\b(?:i|me|my|mine|we|us|our|you|your)\b",
    "fr": r"\b(?:je|moi|mon|ma|mes|nous|notre|nos|on|tu|te|toi|ton|ta|tes|vous|votre|vos)\b|\b[jmt]'(?=\w)",
}
CONTRACTION = r"\b\w+'(?:s|t|re|ve|ll|d|m)\b"


def words(text):
    return re.findall(r"[^\W\d_]+(?:['’-][^\W\d_]+)*", text)


def scale(value, human, machine):
    return max(0.0, min(100.0, (value - machine) / (human - machine) * 100))


def check_burstiness(text, *_):
    lens = hz.sentence_lengths(text)
    if len(words(text)) < MIN_WORDS or len(lens) < 4:
        return None, "too short to judge"
    cv = statistics.pstdev(lens) / statistics.mean(lens)
    return scale(cv, 0.70, 0.22), f"variation {cv:.2f} over {len(lens)} sentences (want 0.55+)"


def check_specificity(text, *_):
    w = words(text)
    if len(w) < MIN_WORDS:
        return None, "too short to judge"
    numbers = re.findall(r"\d[\d.,]*", text)
    names = set(re.findall(r"(?m)(?<!^)(?<![.!?]\s)\b[A-ZÀ-Þ]\w{2,}\b", text))
    density = (len(numbers) + len(names)) * 100 / len(w)
    return scale(density, 6.0, 0.5), f"{len(numbers)} numbers, {len(names)} names (want 4+ per 100 words)"


def check_slop(text, lex, rules, lang):
    if lang == "other":
        return None, "no word list for this language"
    plain, _ = hz.protect(hz.straight(text))
    hits, found = 0.0, []
    terms = [(e["find"], 1.0) for e in rules["replace"]] + [(t, 1.0) for t in rules["drop"]] \
        + [(t, 0.5) for t in rules["flag"]]
    for term, weight in terms:
        n = len(re.findall(r"\b" + hz._pattern(term) + r"\b", plain, re.IGNORECASE))
        if n:
            hits += n * weight
            found.append(term)
    density = hits * 100 / max(len(words(text)), 50)
    detail = f"{len(found)} stock terms" + (": " + ", ".join(found[:5]) if found else "")
    return scale(density, 0.0, 4.0), detail


def check_fingerprint(text, lex, *_):
    table = hz._invisible_table(lex)
    invisible = sum(1 for i, c in enumerate(text)
                    if (ord(c) in table or unicodedata.category(c) == "Cf") and not hz.keep_invisible(text, i))
    dashes = text.count("—")
    # Curly quotes are not counted: phones type them by default.
    score = scale((invisible * 4 + dashes * 2) * 1000 / max(len(text), 300), 0.0, 12.0)
    return score, f"{invisible} invisible, {dashes} em dash"


def check_voice(text, lex, rules, lang):
    w = words(text)
    if lang == "other":
        return None, "no voice rules for this language"
    if len(w) < MIN_WORDS:
        return None, "too short to judge"
    plain = hz.straight(text)
    person = len(re.findall(PERSON[lang], plain, re.IGNORECASE)) * 100 / len(w)
    tells = sum(s["count"] * s["weight"] for s in hz.scan_structures(text, lex, rules))
    clean = max(0.0, 100 - tells * 22)
    if lang == "en":
        contr = len(re.findall(CONTRACTION, plain, re.IGNORECASE)) * 100 / len(w)
        score = scale(contr, 3.0, 0.0) * 0.30 + scale(person, 7.0, 1.0) * 0.35 + clean * 0.35
        detail = f"{person:.0f} pronouns and {contr:.0f} contractions per 100 words, {tells:g} tells"
    else:                       # French elisions are compulsory, so they prove nothing
        score = scale(person, 7.0, 1.0) * 0.55 + clean * 0.45
        detail = f"{person:.0f} pronouns per 100 words, {tells:g} tells"
    return score, detail


def run(text, lex, lang="auto"):
    lang = hz.detect_lang(text) if lang == "auto" else lang
    rules = hz.rules_for(lex, lang)
    fns = [check_burstiness, check_specificity, check_slop, check_fingerprint, check_voice]
    results = {n: f(text, lex, rules, lang) for n, f in zip(CHECKS, fns)}
    scores = [s for s, _ in results.values() if s is not None]
    if len(scores) < 4:         # a comment or a DM: no overall score, just clean or not
        tells = hz.scan_structures(text, lex, rules)
        return lang, results, None, "CLEAN" if min(scores) >= 80 and not tells else "REVIEW"
    overall = statistics.mean(scores) * 0.6 + min(scores) * 0.4
    good = overall >= 70 and min(scores) >= 55
    return lang, results, overall, "PASS" if good else "REVIEW" if overall >= 50 else "REWRITE"


def render(name, lang, results, overall, verdict):
    bar = lambda s: "#" * round(s / 100 * 24) + "." * (24 - round(s / 100 * 24))  # noqa: E731
    print(f"\nSTYLE PANEL  {name}  [{lang}]\n" + "=" * 62)
    for check in CHECKS:
        score, detail = results[check]
        shown = f"{bar(score)} {score:5.1f}" if score is not None else " " * 25 + "   --"
        print(f"  {check:<13} {shown}\n  {'':<13} {detail}")
    print("-" * 62)
    if overall is None:
        print(f"  {'SHORT TEXT':<13} {verdict}")
    else:
        print(f"  {'HUMAN SCORE':<13} {bar(overall)} {overall:5.1f}   {verdict}")
    if verdict not in ("PASS", "CLEAN"):
        weakest = min((c for c in CHECKS if results[c][0] is not None), key=lambda c: results[c][0])
        print(f"\n  Start with: {weakest}")
    print("")


def main():
    ap = argparse.ArgumentParser(description="Score how machine-written a draft reads.")
    ap.add_argument("files", nargs="*", default=["-"], help="one file, or two to compare; - for stdin")
    ap.add_argument("--lang", choices=["auto", "en", "fr", "other"], default="auto")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--strict", action="store_true", help="exit 1 unless PASS or CLEAN")
    ap.add_argument("--lexicon", default=hz.LEX)
    args = ap.parse_args()

    lex, done = hz.load_lexicon(args.lexicon), []
    for path in args.files[:2]:
        if path == "-":
            text = sys.stdin.read()
        else:
            with open(path, encoding="utf-8") as fh:
                text = fh.read()
        done.append((os.path.basename(path), *run(text, lex, args.lang)))
    if args.json:
        rows = [{"source": n, "lang": l, "score": None if o is None else round(o, 1), "verdict": v,
                 "checks": {k: {"score": None if s is None else round(s, 1), "detail": d}
                            for k, (s, d) in r.items()}} for n, l, r, o, v in done]
        print(json.dumps(rows if len(rows) > 1 else rows[0], indent=2, ensure_ascii=False))
    else:
        for row in done:
            render(*row)
        if len(done) == 2 and None not in (done[0][3], done[1][3]):
            print(f"  {done[0][3]:.1f} {done[0][4]} -> {done[1][3]:.1f} {done[1][4]}\n")
    if args.strict and done[-1][4] not in ("PASS", "CLEAN"):
        sys.exit(1)


if __name__ == "__main__":
    main()
