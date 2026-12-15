---
name: create-ticket
description: Write and file a Jira or Linear ticket sized to the work, from a few lines for a small fix to a full feature ticket from a PRD and design, assigned to the signed in user with its metadata filled from the project context. Works from a conversation, a bug report, an error, a code finding, a PRD, a design or a rough idea. Use when the user asks to create, file, log, open or raise a ticket, issue, bug, task or story, or to turn something into a ticket. Files in Jira or Linear, so GitHub issues go through gh instead
---

# Create ticket

## 1. Where it goes

Resolve the tracker with the `ticket-tracker` skill. Take the Linear team or Jira project from what the user said, the repo's `AGENTS.md` or `CLAUDE.md`, or tickets already tied to this work. Ask when it isn't clear, never guess between teams

## 2. Check for duplicates

Search open tickets for the key terms. On a likely match, show it and ask whether to update it, link to it or still create a new one

## 3. Size it to the work

Include a detail when leaving it out could change what someone builds, how they test it or a decision they need to make. Say it once, where it belongs, and link to the rest. When unsure between two sizes, pick the smaller one. [references/examples.md](references/examples.md) shows the difference

- **Small**: a bug fix, a copy change, a dependency bump, a chore. A clear title and a few lines: what's wrong or what to change, where it is (`file:line`), and how to tell it's done. "The crash no longer happens" is a fine acceptance criterion. No template sections
- **Regular**: a bug whose root cause needs explaining, or a task with several changes: [references/bug.md](references/bug.md) or [references/task.md](references/task.md)
- **Feature from a PRD or design**: [references/feature.md](references/feature.md), filled from the PRD and the design, usually handed over by `design-handoff`. Add the PRD section link, non functional requirements (accessibility, deep links, sensitive data) and analytics events only when the PRD has them for this ticket

The team's own template replaces these when the project has one (a Linear template, a Jira description template or one named in `AGENTS.md`)

**Design**: link one when the ticket carries a visual or interaction decision someone has to see. When it has none and the user gave none, ask once for the Figma or Sketch link, or whether there is a design at all. Bug fixes that restore intended behaviour, exact copy changes, backend work, infrastructure and chores never need one

**Splitting**: one ticket per piece of behaviour that can ship on its own. A flow across six screens can still be one ticket

When filling a template:

- Ground it in the code: `file:line` refs on the default branch when you know them and they help, short snippets only when they make the point
- Include the data the user gave or you can pull (error counts, Datadog queries, logs, dashboards). Never invent numbers or queries. Placeholder hints that don't fit the project, like a Datadog query where nobody uses Datadog, get skipped
- Leave out a section with nothing real in it, rather than filling it with restated or invented text
- When a section can't be filled yet, like a root cause nobody has found, say what's known and what's missing in one line instead of guessing
- For a bug reported from testing rather than from the code, the symptom carries the steps to reproduce, expected and actual result, build and device, and the root cause says it's not known yet

## 4. Title

Specific and searchable, like "Login times out after 30s on slow networks", never "Login bug"

## 5. Metadata

**Assignee**: the signed in user (Linear `me`, Jira the account id of the current user), unless the user names someone else. Tickets drafted from `design-handoff` or for another team's work stay unassigned unless the user says otherwise

Fill everything else the context supports, using only values that already exist in the tracker:

- **Type**: Bug or Task, or the closest match the project offers (Story, Improvement). Linear has no types, so use the matching label
- **Priority**: from the impact and urgency the user or the data shows
- **Labels and components**: from the area of the code and the platform, matched against existing ones
- **Project, epic or parent**: when the work belongs to an ongoing effort the user mentioned or the context shows
- **Cycle or sprint**: the current one when the user is picking it up now
- **Estimate**: only when the team uses estimates and the scope is clear
- **Relations and links**: related or blocking tickets, plus PRs, docs, dashboards or threads the user mentioned
- **ADR**: when the work comes from `discuss-implementation` with an ADR, link it on every ticket: in Jira as a Confluence page link, in Linear as a link attachment

Look up the allowed values first (labels, projects, cycles, components, priorities, Jira required fields for the issue type). Leave a field empty rather than guess when nothing points to a value

## 6. Confirm and create

Show the draft: title, team or project, type, assignee, the other fields set, and the body. Create it on the user's go. If the user already gave everything and said to create it, skip the confirmation, except for drafts from `design-handoff` or `product-decision`, which are always shown first. For several tickets at once, draft them all and confirm once

The body is Markdown. When a Jira tool asks for a content format, choose Markdown

Finish with the key and link of each ticket. When it came from a code finding or the user wants it done now, offer `discuss-implementation` or `implement-ticket` for it
