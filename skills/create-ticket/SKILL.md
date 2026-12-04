---
name: create-ticket
description: Write and file a Jira or Linear ticket from the team's bug or task template, assigned to the signed in user with its metadata filled from the project context. Works from a conversation, a bug report, an error, a code finding or a rough idea. Use when the user asks to create, file, log, open or raise a ticket, issue, bug, task or story, or to turn something into a ticket
---

# Create ticket

## 1. Where it goes

Resolve the tracker with the `ticket-tracker` skill. Take the Linear team or Jira project from what the user said, the repo's `AGENTS.md` or `CLAUDE.md`, or tickets already tied to this work. Ask when it isn't clear, never guess between teams

## 2. Check for duplicates

Search open tickets for the key terms. On a likely match, show it and ask whether to update it, link to it or still create a new one

## 3. Pick the template

The team's own template comes first, when the project has one (a Linear template, a Jira description template or one named in `AGENTS.md`). Otherwise:

- **Bug**, something broken: [references/bug.md](references/bug.md)
- **Task**, anything else (task, story, feature, chore, improvement): [references/task.md](references/task.md)

Use the template's sections exactly, in order, and replace every placeholder:

- Ground it in the code: `file:line` refs on the default branch, short snippets only when they make the point
- Include the data the user gave or you can pull (error counts, Datadog queries, logs, dashboards). Never invent numbers or queries. Placeholder hints that don't fit the project, like a Datadog query where nobody uses Datadog, get skipped
- When a section can't be filled yet, like a root cause nobody has found, say what's known and what's missing in one line instead of guessing
- Skip "Why this matters" when the symptom makes it obvious, as the template says. Every other section stays
- For a bug reported from testing rather than from the code, the symptom carries the steps to reproduce, expected and actual result, build and device, and the root cause says it's not known yet

## 4. Title

Specific and searchable, like "Login times out after 30s on slow networks", never "Login bug"

## 5. Metadata

**Assignee**: always the signed in user (Linear `me`, Jira the account id of the current user), unless the user names someone else

Fill everything else the context supports, using only values that already exist in the tracker:

- **Type**: Bug or Task, or the closest match the project offers (Story, Improvement). Linear has no types, so use the matching label
- **Priority**: from the impact and urgency the user or the data shows
- **Labels and components**: from the area of the code and the platform, matched against existing ones
- **Project, epic or parent**: when the work belongs to an ongoing effort the user mentioned or the context shows
- **Cycle or sprint**: the current one when the user is picking it up now
- **Estimate**: only when the team uses estimates and the scope is clear
- **Relations and links**: related or blocking tickets, plus PRs, docs, dashboards or threads the user mentioned

Look up the allowed values first (labels, projects, cycles, components, priorities, Jira required fields for the issue type). Leave a field empty rather than guess when nothing points to a value

## 6. Confirm and create

Show the draft: title, team or project, type, assignee, the other fields set, and the body. Create it on the user's go. If the user already gave everything and said to create it, skip the confirmation. For several tickets at once, draft them all and confirm once

The body is Markdown. When a Jira tool asks for a content format, choose Markdown

Finish with the key and link of each ticket. When it came from a code finding or the user wants it done now, offer `discuss-ticket` or `implement-ticket` for it
