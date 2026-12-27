---
name: li-carousel
description: >-
  Build a LinkedIn carousel (document post): the slide copy, the cover and a
  finished PDF. Use when the user says "carousel", "carrousel", "document post",
  "slides for LinkedIn", or has steps or a list that would die as a text post.
---

# li-carousel

For ideas with a **sequence**: steps, a countdown, a before and after. One claim
cut into eight slides is a text post, so send it to `/li-post`.

## Structure: 6 to 12 slides

```
1      COVER   the hook, eight words or fewer, one line of promise
2      STAKE   why it matters, one sentence
3-N    POINT   one idea each: a 3 to 7 word title, 25 words at most
N+1    RECAP   the whole thing as a list, made to be screenshotted
last   CTA     one action
```

## Copy first

Show the slides as a numbered list, plus the two or three lines of post text
that go above. Run both through `/li-human`. **Build the PDF only once the user
approves the copy.**

## Build it

`build.py` in this folder makes a 1080x1350 PDF with Chrome, Edge or Chromium.
Write the slides as JSON:

```json
{
  "handle": "Alex Morgan",
  "accent": "#F6821F",
  "slides": [
    {"kind": "cover", "title": "Your inbox is losing you deals", "body": "5 fixes, 15 minutes a day"},
    {"kind": "point", "title": "Answer before you scroll", "body": "Open messages first. The feed can wait."},
    {"kind": "recap", "title": "The 5 fixes", "items": ["Messages first", "One list"]},
    {"kind": "cta", "title": "Try it tomorrow at 8:30", "body": "Then tell me how many were waiting."}
  ]
}
```

```bash
python3 build.py slides.json -o carousel.pdf
```

It warns when a slide is too long. Fix the words, do not shrink the type. Then
look at the PDF yourself before handing it over. If the user has brand rules or
a design skill here, those win.

`handle` is the user's own name. Never add a tool's name or logo to it.

## Output

The PDF path and the post text. **The user uploads the PDF on LinkedIn**
(Start a post, Add a document): the connection cannot post documents to a
personal account. In LIVE mode, offer to draft replies later with `/li-reply`.

Shared rules: `../li-connect/pluggzy.md`.
