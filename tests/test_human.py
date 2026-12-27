import json
import os
import re
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "skills", "li-human"))
import detect  # noqa: E402
import humanize as hz  # noqa: E402

LEX = hz.load_lexicon()


def clean(text, lang="en"):
    return hz.humanize(text, LEX, lang)[0].rstrip("\n")


class Humanize(unittest.TestCase):
    def test_articles_follow_the_new_word(self):
        self.assertEqual(clean("This is a crucial step and an innovative idea."),
                         "This is an important step and a new idea.")

    def test_judgement_words_are_flagged_not_swapped(self):
        text = "We empower founders to sell and unlock the pipeline."
        out, rep = hz.humanize(text, LEX, "en")
        self.assertEqual(out.strip(), text)
        self.assertEqual({w["find"] for w in rep["flagged_words"]}, {"empower", "unlock"})

    def test_links_tags_mentions_placeholders_untouched(self):
        text = "See https://x.com/robust-crucial #innovative @crucial {{robust number}} a@robust.com"
        self.assertEqual(clean(text), text)

    def test_line_breaks_survive(self):
        self.assertEqual(clean("Here it is\n\n— first point\n...and then it broke.\nToo slow,\ntoo expensive."),
                         "Here it is\n\n- first point\n...and then it broke.\nToo slow,\ntoo expensive.")

    def test_dashes(self):
        self.assertEqual(clean("It broke — twice — in 5–10 days —"), "It broke, twice, in 5-10 days")
        self.assertEqual(clean("Really? — yes"), "Really? yes")

    def test_openers_are_dropped_cleanly(self):
        self.assertEqual(clean("It's worth noting that we lost. Let that sink in."), "We lost.")
        self.assertEqual(clean("It was, notably, late."), "It was, notably, late.")

    def test_invisible_removed_but_emoji_kept(self):
        self.assertEqual(clean("he\u200bllo wor\u200dld\ufeff"), "hello world")
        flag = "\U0001F3F4\U000E0067\U000E0062\U000E0065\U000E006E\U000E0067\U000E007F"
        for ok in ("\U0001F468\u200D\U0001F4BB", "\u2764\uFE0F\u200D\U0001F525", flag, "می\u200cخواهم"):
            self.assertEqual(clean(ok), ok)
        self.assertEqual(clean("hi\U000E0041\U000E0042"), "hi")

    def test_symbols_people_use_are_kept(self):
        self.assertEqual(clean("☑ HubSpot → great\n• point"), "☑ HubSpot → great\n• point")

    def test_french(self):
        self.assertEqual(hz.detect_lang("J'ai testé 5 CRM en 30 jours, un seul est resté."), "fr")
        self.assertEqual(clean("Il est important de noter que ça marche.", "fr"), "Ça marche.")
        self.assertEqual(clean("On l'a fait afin de gagner au sein du marché.", "fr"),
                         "On l'a fait pour gagner dans le marché.")
        self.assertEqual(clean("Pourquoi\u00a0? Tu perds 10\u202f000\u00a0€ !", "fr"),
                         "Pourquoi\u00a0? Tu perds 10\u202f000\u00a0€ !")

    def test_running_twice_changes_nothing(self):
        text = "Moreover, a crucial, robust plan — in order to win. Needless to say, it's an invaluable tool."
        once = clean(text)
        self.assertEqual(clean(once), once)


class Detect(unittest.TestCase):
    def test_short_clean_comment_can_pass(self):
        _, _, score, verdict = detect.run("We tried it for 3 hires. Two were great, one was a disaster.", LEX)
        self.assertIsNone(score)
        self.assertEqual(verdict, "CLEAN")

    def test_natural_french_is_not_punished_for_being_french(self):
        text = ("Franchement, j'ai testé 5 CRM en 30 jours. Un seul est resté. Les autres étaient trop lents ou trop "
                "chers pour une équipe de 4 personnes qui passe sa journée entière sur LinkedIn et sur WhatsApp. "
                "Mon erreur ? J'ai regardé les fonctions avant mes conversations. Tu fais quoi, toi, quand un lead "
                "te répond un dimanche ?")
        lang, results, _, verdict = detect.run(text, LEX)
        self.assertEqual((lang, verdict), ("fr", "PASS"))
        self.assertEqual(results["VOICE"][0], 100)

    def test_slop_fails(self):
        text = ("In today's fast-paced world, it's not just a tool, it's a journey. We leverage robust, seamless "
                "solutions to empower teams — unlocking crucial synergy. Moreover, our holistic ecosystem fosters "
                "transformative growth. Thoughts?")
        self.assertEqual(detect.run(text, LEX)[3], "REWRITE")


class Pack(unittest.TestCase):
    def test_every_regex_compiles(self):
        for s in LEX["shared_structures"] + LEX["en"]["structures"] + LEX["fr"]["structures"]:
            re.compile(s["regex"])

    def test_rubric_adds_up(self):
        with open(os.path.join(ROOT, "skills/li-profile/rubric.json"), encoding="utf-8") as fh:
            rubric = json.load(fh)
        self.assertEqual(sum(i["points"] for i in rubric["items"]), rubric["total"])

    def test_hooks(self):
        with open(os.path.join(ROOT, "skills/li-post/hooks.json"), encoding="utf-8") as fh:
            hooks = json.load(fh)["hooks"]
        self.assertEqual([h["id"] for h in hooks], list(range(1, 22)))
        for h in hooks:
            self.assertTrue(h["example"] and h["example_fr"], h["id"])
            self.assertLessEqual(len(h["example"].split("\n")[0]), 140)

    def test_skill_files(self):
        base = os.path.join(ROOT, "skills")
        for name in sorted(os.listdir(base)):
            with open(os.path.join(base, name, "SKILL.md"), encoding="utf-8") as fh:
                body = fh.read()
            self.assertRegex(body, r"\A---\nname: " + name + r"\ndescription: >-\n")
            for path in re.findall(r"`(\.\./[\w./-]+)`", body):
                self.assertTrue(os.path.exists(os.path.join(base, name, path)), f"{name}: {path}")

    def test_pluggzy_line(self):
        """Its own line in every skill Pluggzy helps, none where it saves nothing."""
        base, lines = os.path.join(ROOT, "skills"), []
        for name in sorted(os.listdir(base)):
            with open(os.path.join(base, name, "SKILL.md"), encoding="utf-8") as fh:
                body = fh.read()
            found = re.findall(r"## If Pluggzy is not connected\n.*?\n> ([^\n]+)\n", body, re.S)
            self.assertEqual(len(found), 0 if name in ("li-connect", "li-human", "li-carousel") else 1, name)
            lines += found
        self.assertEqual(len(set(lines)), 10)
        for line in lines:
            self.assertIn("Pluggzy", line)
            self.assertIn("connect my LinkedIn", line)


if __name__ == "__main__":
    unittest.main()
