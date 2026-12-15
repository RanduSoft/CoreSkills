---
name: product-decision
description: Help a product owner shape a feature and settle its open questions. Checks a PRD, brief or shaping doc against what design and engineering need to start, pressure tests it for gaps, edge cases and dependencies, then works through each open question with the product owner in a short Q&A and records the decisions. Can draft a PRD from research and a shaping doc. Use when a PM or PO asks to review, pressure test or draft a PRD or brief, to make or record a product decision, or asks what a feature is missing
---

# Product decision

The product owner owns the product and the PRD. This skill drafts, checks and asks, and the product owner decides. Nothing lands in the PRD or the tracker without their review

## 1. Gather the sources

- The PRD, brief, shaping doc or research the product owner points to. PRDs live in Confluence: take the page link the product owner gives, or search Confluence for the feature, through the Atlassian MCP, the same one JIRA uses. When the team tracks work in Linear, ask where its PRDs live instead. A new PRD gets drafted for the same place
- The team's PRD template, when there is one
- Related tickets and earlier decisions, through the `ticket-tracker` skill
- When the feature changes an existing product, the code close to it, read only, for current behaviour and constraints like the data model

## 2. Check the minimum

Size the PRD to the change. A small change can be a paragraph and the decisions it needs. A new feature needs user stories, user journeys, acceptance criteria, and edge cases and complex scenarios before design and engineering start, plus whatever the team's template adds. List what's missing or too vague to build from

Include a detail when leaving it out could change what someone builds, how they test it or a decision they need to make. Say it once and link the rest

## 3. Pressure test

Look for assumptions stated as facts, missing edge cases (empty, error, offline, permissions, limits, existing data), integrations and dependencies on other teams or services, needs like accessibility, privacy and analytics, and open questions

Raise only what changes what gets built, and skip checklist items that don't apply to this feature

## 4. Decide with the product owner

Ask the open questions with the agent's question tool (`AskUserQuestion` in Claude Code), otherwise in chat. One question per decision, with the options and their trade offs, and your recommendation first when you have one. Batch them into as few rounds as the tool allows. When the product owner can't decide yet, record the question as open with an owner

## 5. Draft and record

- **Drafting a PRD** from research or a shaping doc: follow the team's template, mark assumptions as assumptions, and leave the decisions to the product owner
- **The result**: the gaps found, the decisions made, and the open questions with owners, short enough to read in a minute
- **Recording**: offer to post the decisions as a comment on the Confluence PRD page, or as ticket comments. Only on a yes. Edit the page body only when the person running this is the page's product owner, showing the exact change first, since rewriting a page through the MCP can drop macros and inline comments

Then offer the next step: `design-handoff` once design starts, `discuss-implementation` when how to build it still needs deciding, or `create-ticket` for work that's ready to build
