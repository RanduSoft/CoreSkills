---
name: design-handoff
description: Help a designer with the handoff from a Figma design to engineering. Drafts handoff notes on the frames themselves, finds what changed in the PRD since the last review, spots scenarios and states the design doesn't cover yet, and drafts the tickets through create-ticket. Each job runs on its own, and everything it finds is a flag for the designer to resolve. Use when a designer, product owner or developer asks to write handoff notes or specs for a Figma file, check a design against its PRD, see what changed in a PRD, find missing states or edge cases, or turn a design into tickets
---

# Design review

The PRD is the source of truth and the design follows it. Design decisions stay with the designer: this skill reads, checks and drafts, and everything it finds is a flag for the designer to resolve

Each job below runs on its own. Do the one the user asked for, and offer the others when they'd help, without running a full audit by default

Writes stay small and owned: notes on frames only by the file's designer, comments on the PRD page only, and never resolving or deleting anyone's comments

Include a detail when leaving it out could change what someone builds, how they test it or a decision they need to make. Say it once, where it belongs, and link to the rest

## Inputs

- **The PRD**: a Confluence page, from the link the user gives or a Confluence search for the feature, through the Atlassian MCP, the same one JIRA uses. When the team tracks work in Linear, ask where its PRDs live instead
- **The design**: the Figma file or the frames and flows in scope, through the official Figma MCP, connected directly or through a gateway like Runlayer. [references/figma.md](references/figma.md) has the setup, the tools and the order to inspect a file in
- **The design system**: whatever the team uses, through the Figma MCP's library tools and Code Connect, plus the design system's own MCP when one is connected. Search the tool catalog for its name to find it
- **The discussion**: the Figma file's comments, where decisions often hide

Without the Figma MCP, say how to connect it and work from screenshots or exported frames the user gives, saying so in the result

## Jobs

### Handoff notes

The designer's biggest time sink, so the most useful job. For the flow in scope:

- Write notes against named frames: what the screen does, which acceptance criteria it covers, its states, the design system components and tokens it relies on, interactions with the prototype link, copy that matters and intended accessibility (labels, focus order, error announcements, text resizing)
- Describe shared behaviour once per flow, and note exceptions on the frames where they happen
- Show the notes to the designer. Once approved, offer to place them on the frames in Figma, which the Figma MCP can do, but only when the person running this owns the design work on that file. Anyone else gets the notes as Markdown grouped by frame, to pass to the designer

### PRD changes since the last review

The Atlassian MCP reads a page's current content and version number, not its history, so each review leaves a baseline on the PRD page for the next one

- Find the latest comment on the PRD page that starts with `Design review baseline`. It holds the page version and the acceptance criteria and edge cases checked last time
- Compare the PRD as it is now against that list, then inspect only the designs the changed items touch
- Flag each change the design doesn't reflect yet, with the PRD section and the frame, as a question. Like: "PRD 4.2 now allows cancelling during upload. The progress overlay has no cancel control. Is it handled elsewhere?"
- Without a baseline, report what's out of step today and say there was nothing to compare against
- End every review by offering to post a new `Design review baseline` comment on the PRD page, with the page version, the date, the frames reviewed and a one line list of the acceptance criteria and edge cases checked

### Coverage

- Each acceptance criterion: the frame or state that shows it, or no design yet
- Edge cases and complex scenarios in the PRD with no design
- States the changed screens need and don't have: check component variants and properties first, since many states (disabled, loading, error) already exist in the design system's components without their own frame
- Components and tokens that don't come from the design system, and new or changed components that need a design system request

Flag only gaps that change what gets built. Designers settle plenty of details a PRD shouldn't specify, so those aren't gaps

### Tickets

Draft the tickets with `create-ticket`, using its feature template, one ticket per piece of behaviour that can ship on its own. Each gets its story and acceptance criteria from the PRD, the frame and prototype links, the relevant states, components, dependencies and open questions. The designer and the team decide the split, and every draft is shown before anything reaches JIRA or Linear

## Questions

When something is unclear, like a frame that could match two criteria or a gap that may be deliberate, collect the questions and ask them in batches with the agent's question tool (`AskUserQuestion` in Claude Code), saying what you're unsure about. Keep working on everything the questions don't affect
