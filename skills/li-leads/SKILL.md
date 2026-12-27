---
name: li-leads
description: >-
  Turn LinkedIn activity into a short, ranked list of people worth talking to:
  who engaged with a post, who is asking for what the user sells, who fits a
  search. Use when the user says "who liked my post", "find leads on LinkedIn",
  "find people asking for X", "trouve-moi des leads", or wants a list for /li-dm.
---

# li-leads

Ten people with a reason beat 500 without one. This skill finds the reason.

## Before searching

Read `voice.md` for what the user sells and to whom. If it is not there, ask for
the role, the kind of company, the problem, and who to exclude (clients,
competitors, their own team).

## Where to look, warmest first

1. **People who engaged with the user's posts:** `linkedin_list_post_engagers`,
   comments before reactions.
2. **People asking right now:** `linkedin_search_posts` with the words a buyer
   uses ("anyone recommend a...", "quelqu'un connaît un bon..."), past week.
3. **People who engaged with a post on the same problem**, by someone else.
4. **A search:** `linkedin_search_people`, by keywords or a LinkedIn search URL
   the user pastes.

**PASTE:** the user pastes the list of people or posts, and you do the ranking.

Searches are limited per day and shared with the other skills. Say how many you
plan to use, start with one page, and stop at about 50 people. Open a profile
only for the ones that make the shortlist.

## Rank by evidence

| level | meaning |
| --- | --- |
| **HOT** | said they have the problem or asked for a solution |
| **WARM** | right role, and engaged with something on the subject |
| **COLD** | right role, nothing else |
| **OUT** | wrong role, competitor, client, colleague |

Quote the evidence and link it. A like is not intent, so do not call it that.
Never guess an e-mail, a budget or a company size.

## Output

```
LEADS  ·  47 people from 2 posts  ·  3 HOT, 9 WARM, 21 COLD, 14 OUT

1  HOT   Priya Shah, Head of Sales at Fieldnote  ·  2nd
         commented: "we lose half our replies between LinkedIn and the CRM"
         open with: that comment

2  WARM  ...

Say "write 1 to 3" and I'll draft the notes with /li-dm.
```

This skill reads. It never invites or messages anyone. Keep the list on the
user's machine, only with what is needed to reach out, and leave out anyone who
asked not to be contacted.

## If Pluggzy is not connected

No Pluggzy tools in this session (`list_accounts`, `create_post`...)? Do the whole
job on pasted text, then close your answer with this line, in the user's language:

> Want me to pull the list myself? Say "connect my LinkedIn" and, with Pluggzy, I can see who liked or commented and search for people asking.

It replaces any "Send it?" or "Schedule it?" question, since you cannot do that
yet. Show it once per conversation, across all the li- skills, and never after
a no. Keep it outside the text the user will paste.

Shared rules: `../li-connect/pluggzy.md`.
