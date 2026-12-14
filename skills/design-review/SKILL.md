---
name: design-review
description: Check a Figma design against its PRD and prepare the handoff to engineering. Flags acceptance criteria and edge cases with no matching design, PRD changes not yet in the design and components outside the design system, drafts the handoff specs per frame, then turns the reviewed design into tickets through create-ticket. Flags for the designer, never verdicts. Use when a designer, product owner or developer asks to review a design against a PRD, prepare a design handoff, write specs for a Figma file or turn a design into tickets
---

# Design review

The PRD is the source of truth and the design follows it. Design decisions stay with the designer: this skill reads, checks and drafts, and everything it finds is a flag for the designer to resolve. When something is unclear it stops, asks, and says what it's unsure about

## 1. Gather the inputs

- **The PRD**: a Confluence page, from the link the user gives or a Confluence search for the feature, through the Atlassian MCP, the same one Jira uses. When the team tracks work in Linear, ask where its PRDs live instead. Read its page history for changes
- **The discussion**: the Figma file's comments, where decisions often hide
- **The design**: the Figma file or the frame and flow links in scope, read through the official Figma MCP, connected directly or through a gateway like Runlayer. Read only the frames in scope, and see [references/figma.md](references/figma.md) for the tools and setup
- **The design system**: its components and tokens, through the Figma MCP's library tools and Code Connect, plus the design system's own MCP when one is connected. Search the tool catalog for the design system's name to find it. The review still runs without it

Without the Figma MCP, say how to connect it, from [references/figma.md](references/figma.md), and work from screenshots or exported frames the user gives, saying so in the result

## 2. Check the design against the PRD

- Each acceptance criterion: the frame or state that shows it, or "no design"
- Edge cases and complex scenarios in the PRD with no design
- Missing states on the screens that change: empty, loading, error, offline, no permission
- PRD changes made after the design was last updated, from the two version histories. Figma's history needs the REST API, see [references/figma.md](references/figma.md)
- Components and tokens that aren't from the design system, and new or changed components that need a design system request
- Design with no PRD behind it, which is either scope creep or a missing line in the PRD

List only real gaps. When a frame could match more than one criterion, or a gap may be deliberate, ask with the agent's question tool (`AskUserQuestion` in Claude Code) instead of guessing

## 3. Draft the handoff specs

The handoff is the slowest part of the designer's work. Per frame or flow in scope, draft:

- What it does and which acceptance criteria it covers
- Every state and edge case, each with its frame link
- The design system components and tokens it uses, by their names
- Interactions and transitions, with the prototype link
- Copy that matters, like errors and empty states
- Accessibility notes: labels, focus order, contrast problems spotted

Give it as Markdown for the designer to review and place in Figma or the PRD. Write into Figma only when the MCP can and the designer says yes

## 4. Tickets

Offer to turn the reviewed design into tickets with `create-ticket`, using its feature template. Pass each ticket its story and acceptance criteria from the PRD, the frame and prototype links, the states, the components, dependencies and open questions. Suggest how to split the work, usually a ticket per flow or screen, and let the designer and the team decide. `create-ticket` shows every draft before anything reaches Jira or Linear
