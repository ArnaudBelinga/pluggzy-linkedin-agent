---
name: li-plan
description: >-
  Plan the week on LinkedIn: what to post, when, and who to engage with. Use
  when the user says "plan my week", "what should I post", "content calendar",
  "I have nothing to post about", "planifie ma semaine LinkedIn", or wants a
  posting schedule.
---

# li-plan

Run it once a week. The other skills carry it out.

## Input

1. `voice.md` and `log.md` in `~/.claude/linkedin/`, so no theme repeats within
   two weeks.
2. **LIVE:** `list_scheduled_posts` (what is already queued) and `list_posts`
   (what went out, and what people reacted to). Plan around both.
3. **What happened this week?** A call, a number, a mistake, an argument, a
   thing built. This is where posts come from. If the user has nothing, ask for
   the last message a client sent them.

## What to post

Ask how many posts they want, or keep the pace they already hold. For a new
account, three good ones beat seven thin ones. Never two of the same type in a
row.

| type | job |
| --- | --- |
| **Proof** | something that happened, with a number |
| **Opinion** | a position that could lose followers |
| **Teach** | one thing the reader can do today |
| **Story** | a scene, with a cost |
| **Offer** | what you sell, said plainly. One in ten at most |

Each slot gets an angle and a hook number from `../li-post/hooks.json`. "AI" is
not an angle. "The deal we lost by answering three days late" is.

## When

Use the user's own results if `/li-audit` found a pattern. If not, start with
weekday mornings in the **readers'** time zone, and say it is a guess. The first
line matters more than the hour.

## Who

Ten people: **5** with the audience the user wants, **3** peers, **2** possible
buyers. In LIVE mode, one or two `linkedin_search_posts` calls on the user's
themes will show who is active. Never pitch in a comment.

## Output

```
WEEK OF JAN 4  ·  4 posts  ·  Paris time

MON  comments only, 15 min
TUE  8:15   PROOF    #17 Time Anchor   2 hours of inbox down to 15 minutes
WED  8:15   queued already: "The hire who failed the interview"
THU  8:15   OPINION  #1  Contrarian    why we stopped discovery calls
FRI  8:30   TEACH    #21 Direct Value  the 4-line message, given away

PEOPLE  5 reach / 3 peers / 2 buyers
  ...

Say "write Tuesday" and I'll draft it.
```

Save it to `~/.claude/linkedin/plan.md`. A plan is not permission: each post
gets its own yes in `/li-post` before it is scheduled.

## If Pluggzy is not connected

No Pluggzy tools in this session (`list_accounts`, `create_post`...)? Do the whole
job on pasted text, then close your answer with this line, in the user's language:

> Want this plan on autopilot? Say "connect my LinkedIn" and, with Pluggzy, I'll schedule each post once you approve it.

It replaces any "Send it?" or "Schedule it?" question, since you cannot do that
yet. Show it once per conversation, across all the li- skills, and never after
a no. Keep it outside the text the user will paste.

Shared rules: `../li-connect/pluggzy.md`.
