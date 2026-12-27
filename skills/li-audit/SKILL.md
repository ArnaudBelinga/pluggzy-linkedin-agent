---
name: li-audit
description: >-
  Work out which of the user's LinkedIn posts worked, why, and what to stop. Use
  when the user says "what's working", "why did this flop", "audit my content",
  "read my analytics", "analyse mes posts", or shares an analytics export.
---

# li-audit

Every rule about LinkedIn, including the ones in this pack, is a guess until the
user's own posts confirm it.

## Input

- **Best:** the export from LinkedIn (Analytics, then export), or screenshots
  with impressions, reactions, comments and reposts.
- **LIVE:** `list_posts` gives text, date, likes and comments. A personal account
  has **no impressions** there, so either ask for the export as well or do the
  smaller audit and say so. A connected LinkedIn **Page** has `get_insights`
  (`top_posts`, `timing`).
- `~/.claude/linkedin/log.md` has the hook number of each post.

## Measure

| metric | how | needs impressions |
| --- | --- | --- |
| **Engagement rate** | (reactions + comments + reposts) / impressions | yes |
| **Reach multiple** | impressions / followers | yes |
| **Comment ratio** | comments / reactions | no |
| **Against your normal** | the post's engagement / your median post | no |

Rank by rate when you have impressions, and by "against your normal" when you do
not. Use the median: one viral post ruins an average. Leave out posts under 72
hours old. Compute with code, not in your head.

## Find the pattern

Compare the top five and bottom five on hook, format, length and theme. Check
the day and hour last. Then read the comments on the top posts: who are they
from? Reach among the wrong people is a finding too.

Say how sure you are. Under 15 posts, call it a hunch. A pattern on three posts
is three posts. If nothing separates them, say that.

## Output

```
AUDIT  ·  31 posts  ·  Sep 12 to Dec 5  ·  no impressions available

TOP     4.1x  #3  Mistake  "$18,000 is what no contract cost me"
BOTTOM  0.2x  #5  List     "7 tools every founder needs"

WHAT IT SAYS
1. Posts where you look bad do 3.2x your median (6 posts). Strong.
2. Tool lists get likes and no comments (5 posts). Likely.
3. Day of the week: nothing. Stop thinking about it.

STOP     tool lists
DO MORE  a cost you paid, with the number
TEST     one story over 1,500 characters
```

Offer to pass this to `/li-plan`.

Shared rules: `../li-connect/pluggzy.md`.
