---
name: recap
description: Recap what the user got done over a period, for a standup or a retro, from their GitHub PRs, reviews and commits, their JIRA or Linear tickets and their Slack threads, delivered as an HTML page or a table in chat. Use when the user asks for a standup update, a recap, a retro summary, what they did yesterday, this week or this sprint, or what to say at standup
---

# Recap

Pull together what the user did and turn it into something they can read out at standup or bring to a retro. Only their own work, only facts with links, and nothing gets posted anywhere unless they ask

## 1. Settle the window

- **Standup**: from the start of the last working day until now, so Friday on a Monday
- **Retro**: the current or last sprint from the tracker (a JIRA sprint or a Linear cycle), otherwise the last two weeks
- **Anything else**: the dates the user gives

Ask only when it's unclear whether this is for a standup or a retro

## 2. Find the user

- **GitHub**: `gh api user --jq .login`
- **Tracker**: the current user, through the `ticket-tracker` skill
- **Slack**: the current user, through whichever Slack MCP is connected

Use only these accounts' activity. Each source is optional: when one isn't connected, say so in the result and carry on with the others

## 3. Gather

The exact queries are in [references/sources.md](references/sources.md)

- **GitHub**: PRs the user opened, merged or updated, reviews they gave, and direct commits for teams that work without PRs. Stick to the organisation of the current repo when there is one, otherwise ask which organisations count
- **Tracker**: tickets assigned to or reported by the user that changed in the window: done, moved, created or commented on
- **Slack**: threads the user started or took part in, in channels they're a member of. Look for decisions, help given, incidents and announcements rather than every message. Leave out direct messages unless the user asks for them

## 4. Shape it

Merge what belongs together: a PR, its ticket and the thread about it are one item. Each item is one line with its links. Leave out anything that wouldn't be worth saying out loud

**Standup**

- **Done**: what shipped or closed
- **In progress**: open PRs and tickets in progress, with where each one stands
- **Blocked**: what waits on someone or something, and on whom
- **Next**: what's already lined up, taken from open tickets and PRs, never invented

**Retro**

- **Shipped**: what reached users or the main branch
- **Reviews and help**: PRs reviewed, questions answered, people unblocked
- **Decisions**: what got settled in threads or tickets
- **Slowed down**: long waits for review, reopened tickets, failing CI, blocked work
- **Worth raising**: patterns across the period that the team could act on

Skip a section with nothing in it. Describe the user's own part of a thread, without quoting other people

## 5. Deliver

Ask with the agent's question tool (`AskUserQuestion` in Claude Code), otherwise in chat, unless the user already said:

- **Table in chat**: one Markdown table per section, with columns Item and Links
- **HTML page**: one self contained file following [references/html.md](references/html.md), saved to a temporary folder and opened in the browser, with its path in the reply

Then offer the standup version as short text ready to paste into Slack. Post it only when the user explicitly asks
