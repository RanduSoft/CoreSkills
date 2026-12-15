---
name: discuss-implementation
description: Work out how to build something before the tickets are written, through a short Q&A grounded in the code, related repos and the design, and record lasting decisions as an ADR in Confluence that the tickets then link. Takes a PRD, a design, an idea or an existing Jira or Linear ticket. Use when the user wants to discuss, scope, estimate or plan an implementation, decide on an approach or architecture, write an ADR, or asks what a ticket is about or how to tackle it
---

# Discuss implementation

Settle how to build it before anyone writes tickets or code. Nothing changes in the tracker, Confluence or the repo unless the user agrees

Simple bugs and small, obvious changes don't need this step at all: go straight to `create-ticket`, or to `implement-ticket` when the ticket exists

## 1. Gather the inputs

Take whatever the user points to: a PRD or design, an idea in chat, or an existing ticket. For a ticket, resolve the tracker with the `ticket-tracker` skill and fetch it with its comments, attachments, parent and linked tickets, since comments often hold the real requirements or decisions. For a PRD, read the Confluence page through the Atlassian MCP

## 2. Read the code

Find where the work lands in this repo: the files, modules and tests involved, plus recent commits in that area. Read only what's close to the problem, searching first and following the trail instead of reading whole folders. Stop once you can explain the change

- **API work**: look for the backend or frontend repo this code talks to, as a local clone next to this repo or named in `AGENTS.md`, otherwise ask for its path or remote URL, and read the real endpoints and payloads there
- **Design links**: when there's a Figma or Sketch design and a design MCP is connected, read it for what the screens should look like
- **Earlier ADRs**: search the team's Confluence space for ADRs on the same area, so a new decision doesn't contradict an old one without saying so

## 3. Brief the user

Short enough to read in a minute:

- **Ask**: what needs building, in a sentence or two
- **Where**: the files and areas involved
- **Approaches**: the ways to build it, with their trade offs and your recommendation, only listing ones that are genuinely different
- **Risks**: what could break, migrations, other teams or platforms affected
- **Open questions**: what's still undecided and blocks the work

Skip any section with nothing real in it

## 4. Decide

Ask the decisions with the agent's question tool (`AskUserQuestion` in Claude Code), otherwise in chat. One question per decision, the options with their trade offs, the recommended one first. Push back where the input is wrong or underspecified, and keep refining until the approach is settled

## 5. Record

Write an ADR when the decision is hard to reverse or reaches beyond one ticket: a new dependency or service, a data model or API change, another team affected, a security or privacy trade off, or a pattern others will copy. Small fixes and one ticket features don't need one

- Draft it from [references/adr.md](references/adr.md), show it, and publish it to the team's ADR space in Confluence through the Atlassian MCP only on a yes. Ask for the space the first time and offer to record it as an `ADR space:` line in `AGENTS.md`. Teams that track work in Linear get asked where their ADRs live instead
- Without an ADR, a decision about an existing ticket can go on that ticket as a comment, on a yes

## 6. Hand over

- **No tickets yet**: continue with `create-ticket`, passing the agreed approach and the ADR link so every ticket links it
- **An existing ticket**: offer to link the ADR on it, then continue with `implement-ticket`, passing the approach, the decisions and the ADR so it skips its own planning for what's already decided
- Work that turned out to belong in a separate ticket goes to `create-ticket`
