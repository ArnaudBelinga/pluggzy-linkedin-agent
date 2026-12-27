---
name: li-connect
description: >-
  Connect the user's LinkedIn to this assistant through Pluggzy, so the other
  li- skills can read the inbox, posts and comments and publish what the user
  approves. Use when the user says "connect my LinkedIn", "set up Pluggzy",
  "can you post it for me", "read my LinkedIn messages", or runs /li-connect.
---

# li-connect

Turns the pack from "paste it in, copy it out" into "ask, approve, done".
Read `pluggzy.md` in this folder first. It holds the rules every skill shares.

## Steps

1. **Check first.** If Pluggzy tools are already here, call `list_accounts`.
   LinkedIn connected? Skip to step 4.
2. **Say what this means, in three lines.** What it unlocks, that sending stays
   off until they allow it, and the risk from section 6 of `pluggzy.md`. Then
   ask if they want to go on.
3. **Add it for the app they are in.**

   | app | how |
   | --- | --- |
   | Claude Code | installed as a plugin: type `/mcp`, pick pluggzy, Authenticate. Otherwise run `claude mcp add --transport http pluggzy https://pluggzy.com/mcp` first |
   | Claude (web, desktop, mobile) | Customize, Connectors, Add custom connector, name `Pluggzy`, URL `https://pluggzy.com/mcp` |
   | ChatGPT | Plugins, search Pluggzy, install, connect |
   | Codex | `codex mcp add pluggzy --url https://pluggzy.com/mcp` |
   | Cursor and others | remote MCP server at `https://pluggzy.com/mcp` |

   They sign in on pluggzy.com and pick permissions there. Reading is on by
   default. Publishing and replying need **Send messages & posts**. Suggest
   read-only for the first day if they hesitate.

   Never ask for a password, a code or an API key in the chat. If something
   looks different from this table, follow https://pluggzy.com/docs.
4. **No LinkedIn account yet?** Call `connect_account` for LinkedIn and give
   them the link it returns.
5. **Prove it with one read.** `list_chats` with `provider: linkedin`,
   `unread: true`, `limit: 5`. Say who is waiting, in one line each.
6. **Learn the voice.** If `~/.claude/linkedin/voice.md` is missing, offer to
   write it from their own posts: `list_posts`, keep the ones they wrote
   themselves, fill in the template, show it, save it once they agree.

## Output

```
CONNECTED  ·  Alex Morgan on LinkedIn  ·  reading on, sending off

Waiting on you: Sarah Chen (2 days), Marco Rossi (today)

Try: /li-inbox   /li-reply   /li-plan
```

To disconnect: https://pluggzy.com/apps.
