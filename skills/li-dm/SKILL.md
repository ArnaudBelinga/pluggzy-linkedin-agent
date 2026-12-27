---
name: li-dm
description: >-
  Write LinkedIn connection notes, first messages and follow-ups that get
  replies. Use when the user says "write a connection request", "DM this
  person", "invite these people", "how do I follow up", "message de prospection
  LinkedIn", or is reaching out to someone specific.
---

# li-dm

The note makes the accept easy. The first message starts a conversation.
Neither is a pitch.

## Get the specifics

One question, three parts: **who** (name, role, company), **why today** (a post
they wrote, something they shipped, a person in common) and **what the user
wants** from it.

- **LIVE:** `get_profile`, then `list_posts` with their `user_id`, to find a real
  reason. Use only what you read there. Leave out anything personal that would
  feel watched.
- No reason to write to them today? Say so. That message is not worth sending.

## The invitation note

```
{one specific thing about them} + {who you are, one line} + {no ask}
```

200 characters at most, and show the count. Free LinkedIn accounts get only a
few notes a month, so save them for the people who matter and send the rest
without one.

```
Saw your post on killing the discovery call. We did the same in March and it
worked. I run ops at a 12-person studio and would like to follow along.
```

## The first message, once they accept

- Two to four sentences. Pick up the specific thing from the note.
- Give something first: a number, a template, an answer.
- One small ask. No calendar link yet.

## Follow-ups: two, then stop

- **+4 days:** something new. Nothing new, no follow-up.
- **+10 days:** say it is the last one, and mean it.

## Never

- Invent a mutual contact, or claim to have read something the user has not.
- "I hope this message finds you well", or "J'espère que vous allez bien".
- Send the same text to a list with the name swapped.

## Output

The note with its length, the first message, both follow-ups with their dates,
all through `/li-human`, in the recipient's language.

## Sending (LIVE)

- **One person:** `linkedin_send_invitation`, or `start_chat` for a connection,
  after a yes to that name and text.
- **Several:** show a table of person, reason and exact text. The user approves
  line by line. Then `linkedin_schedule_outreach` with only the approved lines.
  **Say before the yes that a queued batch cannot be cancelled.** Keep batches
  to 20.
- **Follow-ups are never queued ahead.** Check `get_messages` first. If they
  replied, the follow-up is dead and `/li-inbox` takes over.

Shared rules: `../li-connect/pluggzy.md`.
