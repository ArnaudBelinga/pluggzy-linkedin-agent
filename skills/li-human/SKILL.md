---
name: li-human
description: >-
  Make a draft sound like a person, in English or French: strip em dashes, stock
  AI words and invisible characters, then score it on a five-check style panel.
  Use when the user says "humanize", "does this sound like AI", "de-slop this",
  "remove the em dashes", "ça fait trop IA", or before showing any LinkedIn post,
  comment, reply or message.
---

# li-human

Two scripts in this folder. Run them, do not eyeball it. Use the full path to
this folder.

```bash
python3 humanize.py draft.txt -o clean.txt --report   # fix, then list what is left
python3 detect.py draft.txt clean.txt                 # before and after
```

No Python here? Apply `slop.json` by hand and say that no score was run.

## What the script fixes

- **Invisible characters** nobody types. Joiners inside emoji such as 👨‍💻 stay.
- **Typography:** em dash to comma, curly quotes to straight. Line breaks,
  bullets, arrows, ☑ and French spacing before ? and ! stay.
- **Stock words with a safe swap:** "utilize" to "use", "a crucial step" to "an
  important step", "afin de" to "pour".

Links, #hashtags, @mentions and `{{placeholders}}` are never touched.

## What it leaves to you

Lines marked `CHECK`. Words like "leverage", "unlock", "levier" or "incontournable"
have no safe swap: the right fix depends on the sentence. So do the shapes: "It's
not just X, it's Y", "Ce n'est pas X, c'est Y", staged questions, "Thoughts?".

Rewrite each one and keep the meaning. If it is a real list, or a word the user
truly uses, leave it, and offer to remove it from `slop.json`.

## The five checks

| check | looks at |
| --- | --- |
| BURSTINESS | do sentence lengths vary? |
| SPECIFICITY | numbers and names |
| SLOP DENSITY | stock words |
| FINGERPRINT | invisible characters, em dashes |
| VOICE | I, you, contractions, staged shapes |

PASS is 70 or more with nothing under 55. Under 25 words there is no score, only
CLEAN or REVIEW. Other languages get the first two fixes and a partial panel.

## Rules

1. Never add a fake number or name to lift SPECIFICITY. Ask the user for a real
   one, or accept the lower score.
2. Two rounds at most. If it still fails, write a new draft.
3. Read the result once as the reader. A PASS that sounds odd is not done.
4. Show the text with its score, never the score alone.

## Be honest about it

These are local style heuristics. They are not GPTZero, Originality, Copyleaks or
Turnitin and do not predict them. Never tell anyone their text is
"undetectable", and do not use this to hide AI use where it must be declared,
such as school work.
