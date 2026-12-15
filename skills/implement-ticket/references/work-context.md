# Work context

The one list of facts that travels with a ticket from skill to skill. Every caller passes all of it, every callee reads what it needs and asks only for what's missing

| Field | Set by |
| --- | --- |
| Repo path, worktree path | `implement-ticket` |
| Branch, base branch | `implement-ticket` |
| Workflow, `pr` or `trunk` | `implement-ticket` |
| Ticket key, title, link | `implement-ticket` through `ticket-tracker` |
| Purpose, one line on why the change exists | `implement-ticket` from the ticket |
| Agreed approach | the user's pick in `implement-ticket`, or `discuss-implementation` |
| ADR link | `discuss-implementation`, or the ticket's links |
| Acceptance criteria and decisions | the ticket, `discuss-implementation` and the user's answers |
| Related repos, read only | `implement-ticket` |
| Design links | the ticket |
| Verify commands | `implement-ticket` from the repo |
| App check target, the device, emulator or port to use | `implement-ticket` |
| Start and end status | `implement-ticket` from the team's workflow |
| Demo asset paths | `verify-change` |
| PR number, and whether `open-pr` created the PR or updated an existing one | `open-pr` |
