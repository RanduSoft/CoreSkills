---
name: discuss-ticket
description: Read a Jira or Linear ticket and talk it through before any code changes, covering what it asks for, what is unclear, where it lands in the code and how to approach it. Use when the user shares a ticket key or link and wants to discuss, understand, scope, estimate or plan it, or asks what a ticket is about
---

# Discuss ticket

Reach a shared understanding of a ticket before anyone writes code. Nothing changes in the tracker or the repo unless the user asks

## 1. Load the ticket

Resolve the tracker with the `ticket-tracker` skill, then fetch the ticket with its comments, attachments, parent and linked tickets. Comments often hold the real requirements, repro steps or decisions the description lacks

## 2. Read the code

Find where the ticket lands in this repo: the files, modules and tests involved, plus recent commits in that area. Read only what's close to the problem, searching first and following the trail instead of reading whole folders. Stop once you can explain the change

- **API work**: look for the backend or frontend repo this code talks to, as a local clone next to this repo or named in `AGENTS.md`, otherwise ask for its path or remote URL, and read the real endpoints and payloads there
- **Design links**: when the ticket links Figma, Sketch or another design tool and a design MCP is connected, read the design for what the screens should look like

## 3. Brief the user

Short enough to read in a minute:

- **Ask**: what the ticket wants, in a sentence or two
- **Where**: the files and areas involved
- **Approach**: how you would do it, plus alternatives only when they are genuinely different
- **Risks**: what could break, migrations, other teams or platforms affected
- **Open questions**: what the ticket leaves unanswered that blocks the work

Skip any section with nothing real in it

## 4. Discuss
