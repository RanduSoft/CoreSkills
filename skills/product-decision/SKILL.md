---
name: product-decision
description: Help a product owner shape a feature and settle its open questions. Checks a PRD, brief or shaping doc against what design and engineering need to start, pressure tests it for gaps, edge cases and dependencies, then works through each open question with the product owner in a short Q&A and records the decisions. Can draft a PRD from research and a shaping doc. Use when a PM or PO asks to review, pressure test or draft a PRD or brief, to make or record a product decision, or asks what a feature is missing
---

# Product decision

The product owner owns the product and the PRD. This skill drafts, checks and asks, and the product owner decides. Nothing lands in the PRD or the tracker without their review

## 1. Gather the sources

- The PRD, brief, shaping doc or research the product owner points to. Where PRDs live differs per team (Confluence pages, Jira epics, Linear projects or documents), so use the `PRD:` line in `AGENTS.md` or `CLAUDE.md` when there is one, otherwise ask, and offer to add that line so the next session knows. Confluence and Jira both come through the Atlassian MCP that `ticket-tracker` finds
- The team's PRD template, when there is one
- Related tickets and earlier decisions, through the `ticket-tracker` skill
- When the feature changes an existing product, the code close to it, read only, for current behaviour and constraints like the data model

## 2. Check the minimum

Design and engineering can start once the PRD has user stories, user journeys, acceptance criteria, and edge cases and complex scenarios, plus whatever the team's template adds. List what's missing or too vague to build from

## 3. Pressure test

Look for assumptions stated as facts, missing edge cases (empty, error, offline, permissions, limits, existing data), integrations and dependencies on other teams or services, needs like accessibility, privacy and analytics, and open questions

Raise only what changes what gets built, and skip checklist items that don't apply to this feature

## 4. Decide with the product owner

Ask the open questions with the agent's question tool (`AskUserQuestion` in Claude Code), otherwise in chat. One question per decision, with the options and their trade offs, and your recommendation first when you have one. Batch them into as few rounds as the tool allows. When the product owner can't decide yet, record the question as open with an owner

## 5. Draft and record

- **Drafting a PRD** from research or a shaping doc: follow the team's template, mark assumptions as assumptions, and leave the decisions to the product owner
- **The result**: the gaps found, the decisions made, and the open questions with owners, short enough to read in a minute
- **Recording**: offer to write the decisions where the PRD lives, as a comment or an edit for the product owner to review, or as ticket comments. Only on a yes

Then offer the next step: `design-review` once design starts, or `create-ticket` for work that's ready to build
