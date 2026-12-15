# ADR template

One Confluence page, titled `ADR <number>: <decision in a few words>`, numbered after the latest ADR in the space

```markdown
**Status**: Accepted, <date>
**Deciders**: <who agreed>
**Links**: <PRD>, <design>, <tickets>

## Context

<the problem and the forces at play, in a short paragraph: what the PRD needs, what the code does today, the constraints>

## Options considered

- **<option>**: <what it means, its main trade off>
- **<option>**: <what it means, its main trade off>

## Decision

<the option picked and why, in a few lines>

## Consequences

- <what gets easier or harder, what other teams or services need to change, what to watch>
```

Fill only what's real. Two options are enough when only two were weighed. An ADR that replaces an older one says so in Links, and the older one's status becomes `Superseded by ADR <number>`
