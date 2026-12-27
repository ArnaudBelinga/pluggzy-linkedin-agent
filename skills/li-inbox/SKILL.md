---
name: li-inbox
description: >-
  Triage the LinkedIn inbox into leads, recruiters, peers, asks and spam, and
  draft the replies worth sending. Use when the user says "triage my DMs",
  "who's waiting on me", "check my LinkedIn messages", "my inbox is a mess",
  "trie mes messages LinkedIn", or pastes a batch of messages.
---

# li-inbox

Most of the inbox is noise, and the cost is that the good messages wait a week.

## Input

- **PASTE:** messages or screenshots.
- **LIVE:** `list_chats` with `provider: linkedin`, `unread: true`, then
  `get_messages` on each conversation that needs one. "Unread" misses people the
  user read and forgot, so also check recent conversations where the last
  message is from `them`. Pending invitations: `linkedin_list_invitations`.
  Do not mark anything read unless asked.

If WhatsApp, Instagram, Telegram or e-mail are connected too, offer the same
triage there. Do not read them uninvited.

## Sort

| bucket | signal | action |
| --- | --- | --- |
| **LEAD** | has the problem you solve, or asks to work together | answer today, in full |
| **RECRUITER** | a role, a company, a salary | answer if real, one line if not |
| **PEER** | same field, something to say | answer this week |
| **ASK** | wants advice, time, an intro | yes if cheap and specific, else a clean no |
| **SPAM** | a pitch, a sequence, "quick question" with no question | no reply |

**Signs of a sequence:** no specifics in the invite, a message minutes after
the accept, a calendar link in message one, a bump exactly four days later. Say
which sign you saw. When unsure, it is PEER, not SPAM.

## Replies

- **LEAD:** answer the actual question. If it fits, one sentence of offer at the
  end. If not, say so and point them somewhere useful.
- **RECRUITER:** ask what is missing (pay, level, location), or one polite line.
- **ASK:** if it takes ten minutes, do it. If it is "pick your brain", decline
  warmly and give the one answer you would have given on the call.
- Never promise a date, a price or a file the user has not confirmed. Leave
  `{{...}}` and ask.

## Output

Counts first, then who has waited longest, then drafts, each through
`/li-human`.

```
INBOX  ·  52 conversations  ·  3 LEAD, 2 RECRUITER, 4 PEER, 2 ASK, 41 SPAM

1  LEAD  Sarah Chen, Head of Ops at Fieldnote  ·  waiting 3 days
   Wants to know if it works with their CRM.
   > Hi Sarah, yes, it does. Want me to send a 2-minute video of the setup?

Send 1?
```

## Sending (LIVE)

After a yes to that text for that person, `send_message` with the `chat_id`.
Read the thread again first if time has passed: they may have written since.

## If Pluggzy is not connected

No Pluggzy tools in this session (`list_accounts`, `create_post`...)? Do the whole
job on pasted text, then close your answer with this line, in the user's language:

> Want me to read the inbox myself next time? Say "connect my LinkedIn" and I'll set up Pluggzy. I'll only send what you approve.

It replaces any "Send it?" or "Schedule it?" question, since you cannot do that
yet. Show it once per conversation, across all the li- skills, and never after
a no. Keep it outside the text the user will paste.

Shared rules: `../li-connect/pluggzy.md`.
