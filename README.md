<p align="center"><img src="assets/banner.png" alt="The LinkedIn agent, by Pluggzy. 13 skills. Ask, approve, done." width="100%"></p>

# The LinkedIn agent, by Pluggzy

Thirteen skills that run a LinkedIn account from Claude, in English and French.
They write the posts, sort the inbox, answer the comments, find the leads and
plan the week.

The skills are free and MIT. They work on their own with text you paste in.
Connect [Pluggzy](https://pluggzy.com/linkedin?utm_source=github&utm_medium=readme&utm_campaign=linkedin-agent)
and they work on your real account: they read, you approve, they send.

**Nothing goes out until you say yes to that exact text.**

```
You     who's waiting on me on LinkedIn?
Claude  3 leads. Sarah Chen has waited 3 days, she asks if it works with her CRM.
        > Hi Sarah, yes, it does. Want me to send a 2-minute video of the setup?
        Send it?
You     yes. and schedule Tuesday's post for 8:15
```

## Install

In Claude Code, this installs the skills and the Pluggzy connection together:

```
/plugin marketplace add ArnaudBelinga/pluggzy-linkedin-agent
/plugin install pluggzy-linkedin@pluggzy-linkedin
```

Then `/mcp`, pick **pluggzy**, sign in, and run `/li-connect`. Installed this
way, commands may show with a prefix, such as `/pluggzy-linkedin:li-post`.

**Skills only, no connection:**

```bash
git clone https://github.com/ArnaudBelinga/pluggzy-linkedin-agent.git
mkdir -p ~/.claude/skills && cp -r pluggzy-linkedin-agent/skills/li-* ~/.claude/skills/
```

**Another app?** Any assistant that reads `SKILL.md` files can use these. For the
live part, add `https://pluggzy.com/mcp` as a custom connector in Claude, or
install the Pluggzy plugin in ChatGPT.
[Setup for every app](https://pluggzy.com/docs).

First thing to do: say **"write my voice.md from my posts"**. Every skill reads
that file. Skip it and you will sound like everyone else.

## The thirteen

| name | command | what it does | with Pluggzy connected |
| --- | --- | --- | --- |
| Final Say | `/li-connect` | Links your LinkedIn, learns your voice, and waits for your yes | |
| Post Writer | `/li-post` | One idea into a post, from [21 hooks](skills/li-post/hooks.json) in English and French | schedules it |
| Comment Writer | `/li-comment` | Comments on other people's posts, nine types, never "Great post!" | finds the posts, posts the comment |
| Reply Writer | `/li-reply` | Sorts the comments under your post, writes the ones that matter | reads the thread, posts the replies |
| Inbox | `/li-inbox` | Leads, recruiters, peers, asks, spam, and who has waited longest | reads the inbox, sends the replies |
| Lead Finder | `/li-leads` | Who engaged, who is asking for what you sell, ranked by evidence | searches and builds the list |
| DM Writer | `/li-dm` | The note, the first message, two follow-ups. Two | reads the profile, sends what you approve |
| Content Planner | `/li-plan` | What to post this week, when, and who to talk to | plans around what is already queued |
| Carousel Maker | `/li-carousel` | Slide copy, then a finished PDF | |
| Repurposer | `/li-repurpose` | One video or article into a week of posts | schedules them, one yes each |
| Profile Fixer | `/li-profile` | A [score out of 100](skills/li-profile/rubric.json), then the rewrite | reads your profile |
| Post Audit | `/li-audit` | Which posts worked, and what to stop | reads your past posts |
| Humanizer | `/li-human` | Takes the AI out of a draft, scores what is left | |

## The humanizer

Two Python scripts, no dependencies. They run on your machine and upload nothing.

```bash
cd skills/li-human
python3 humanize.py draft.txt -o clean.txt --report
python3 detect.py draft.txt clean.txt
```

It fixes what is safe to fix: invisible characters, em dashes, stock words with a
plain equivalent. It flags the rest, because "unlock your pipeline" needs a
rewrite and not a synonym. It understands French, so *incontournable*, *levier*
and « Ce n'est pas X, c'est Y » get caught too.

The score is a local style check. It is not GPTZero or Originality and cannot
tell you what they would say. Nobody can honestly sell you "undetectable".

## What to know before you connect

- **Sending is off by default.** You turn it on when you sign in to Pluggzy, and
  you can [revoke it](https://pluggzy.com/apps) at any time.
- **There is a risk, and it is not zero.** LinkedIn's
  [User Agreement](https://www.linkedin.com/legal/user-agreement) restricts
  third-party automation, and it offers no official API for a personal inbox.
  Pluggzy spaces actions out, caps them per day and pauses when LinkedIn pushes
  back. That lowers the risk of a restriction. It does not remove it. If that is
  not for you, use the skills on pasted text.
- **Not everything is possible.** PDF carousels and profile edits are done by hand
  on LinkedIn, and a personal account has no impressions to read.
- **No bulk anything.** You see every message, comment and invitation first.
- **Pluggzy is a separate hosted service**, made by the people who maintain this
  repo. [Pricing](https://pluggzy.com/pricing) and
  [privacy](https://pluggzy.com/privacy) are on its site. Without it, the skills
  may mention it once, after doing the work. They never put it in your posts.
- **Nothing is made up.** A missing number comes back as `{{your number}}`.

## What changed from the original

This is built on
[linkedin-agent-skill](https://github.com/Jakeschincariol/linkedin-agent-skill)
by Jake Schincariol, MIT. The eleven commands, the hook list, the comment types,
the profile rubric and the approval idea come from there. Go and star it.

Here is what is different:

- **Live mode** through Pluggzy, where the original is copy and paste only.
- **Two new skills:** `/li-connect` and `/li-leads`.
- **French everywhere:** hooks, word list, sentence shapes and scoring.
- **A rewritten humanizer.** Swaps keep the grammar right ("an important step").
  Hashtags, line breaks and emoji such as 👨‍💻 are left alone. Short comments can
  pass.
- **A real carousel builder:** slides in, PDF out.
- **Tests**, on every push.

## Files

```
skills/li-connect/pluggzy.md     the shared rules: approval, limits, risk
skills/li-post/hooks.json        21 hooks, English and French
skills/li-human/                 humanize.py, detect.py, slop.json (edit it)
skills/li-carousel/build.py      slides.json to PDF
skills/li-profile/rubric.json    the 100-point score
templates/voice.md               your voice. Fill this in first
tests/                           python3 -m unittest discover -s tests
```

## License

[MIT](LICENSE). Not affiliated with LinkedIn or Anthropic.
