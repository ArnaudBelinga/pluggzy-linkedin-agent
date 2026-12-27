---
name: li-post
description: >-
  Write a LinkedIn post from a raw idea with 21 hook formulas, in the user's
  own voice, in English or French, then schedule it once they approve. Use when
  the user wants a LinkedIn post, a hook, hook options, "post about X", "turn
  this into a LinkedIn post", "écris un post LinkedIn", or "schedule this post".
---

# li-post

One raw idea in, one post that sounds like the person posting it.

## Before you write

1. Read `~/.claude/linkedin/voice.md`. Missing? In LIVE mode offer to build it
   from their own posts (`list_posts`). Otherwise ask for three past posts,
   infer the voice, write the file. Do not invent a voice.
2. Read `hooks.json` in this folder.
3. Thin idea ("post about AI")? Ask one question: what happened, to whom, and
   what did it cost or bring in? A post needs one true, specific thing.
4. Write in the language of the user's posts. For French, use `example_fr`, tu
   or vous as in their voice file, and write from the idea, never by
   translating. Both languages wanted? Two posts, same facts.

## The shape

```
Line 1     the hook, alone. Aim for under 140 characters.
Line 2     pays off line 1.
Body       short paragraphs, one to three lines, blank line between.
The turn   one line that changes how the rest reads.
Close      one specific question or one instruction. Not both.
```

900 to 1,300 characters is a good default. Follow the user's own best posts if
they say otherwise.

## The loop

1. **Three hooks** from three different formulas. Say which you would ship, and
   why, in one sentence.
2. **Draft** the full post on the strongest one.
3. **Clean it** with `/li-human`, always, before showing it.
4. **Print the block**, ready to paste, then the receipt:

```
POST READY
hook      #17 Time Anchor
length    1,140 characters
style     4 fixed, score 84 PASS
missing   nothing        (or: {{your number}} in line 3)

Schedule for Tue 8:15 Paris time?
```

5. **Publish, LIVE mode only, after a yes to the text and the time.** Follow the
   gate in `../li-connect/pluggzy.md`. Check `list_scheduled_posts` for a clash,
   then `create_post` with `publish_at` in ISO 8601 with the UTC offset. If the
   user is unsure how it will look, call it with `preview: true` first. Refuse
   to publish while a `{{placeholder}}` is left. In PASTE mode the user copies
   the block.
6. **Log it** in `~/.claude/linkedin/log.md`: date, hook number, first line,
   post link. `/li-audit` reads this.

## Rules

- **One idea per post.** Two ideas, two posts. Say so.
- **Never fabricate.** No invented numbers, clients, quotes or results. Leave
  `{{your number}}` and flag it. The numbers in `hooks.json` are examples.
- **No bait.** "Thoughts?" and "Agree?" are out.
- **Three hashtags at most**, or none.
- **Links:** many people keep them out of the post and put them in the first
  comment. In LIVE mode, offer to add that comment with `comment` once the post
  is up. It needs its own yes.
- **Media:** one image or one video, only files the user gave or approved.

## If Pluggzy is not connected

No Pluggzy tools in this session (`list_accounts`, `create_post`...)? Do the whole
job on pasted text, then close your answer with this line, in the user's language:

> Want this scheduled instead of pasted? Say "connect my LinkedIn" and I'll set up Pluggzy, then post it at the time you pick.

It replaces any "Send it?" or "Schedule it?" question, since you cannot do that
yet. Show it once per conversation, across all the li- skills, and never after
a no. Keep it outside the text the user will paste.

Shared rules: `../li-connect/pluggzy.md`.
