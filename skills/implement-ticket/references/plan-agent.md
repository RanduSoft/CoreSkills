# Plan agent prompt

Fill every `<placeholder>` before handing it over. Leave out a section that has nothing in it

```markdown
You are planning <KEY> in the worktree at "<worktree path>", based on origin/<base>. Read only: change no files, run no builds, write nothing to the tracker
Quote every path in commands, it may contain spaces

## Writing
Succinct, no filler, no em dashes

## Ticket
Fetch it with its comments, attachments and linked tickets: <tool and parameters for this tracker>. Tracker tools may be hidden until you search the tool catalog for them
The ticket says what to build. How to build it is your job to find out

Decisions already made:
<decisions from discuss-implementation and the ADR linked on the ticket, or "none">

## References
- Related repos, read only: <paths of the backend or frontend clones, or "none">
- Design: <Figma, Sketch or other design links, or "none">

## Investigate
Follow steps 1 and 2 of the `discuss-implementation` skill, reading only what's close to the problem: the code the ticket touches, its callers and tests, the endpoints it uses in the related repo, and the design screens it changes. Search first and open files as the trail leads, instead of reading whole folders
For a bug, find the root cause. The repo's `AGENTS.md` or `CLAUDE.md` explains its structure and rules

## Report
- **Where**: the files and functions the change goes in, as file:line
- **Root cause**: for a bug, the mechanism with file:line
- **Approaches**: one to three that are genuinely different, each with what it changes and its trade-off. Mark the one you recommend and say why in a line
- **Open questions**: what the ticket and the code leave undecided, each with the options you see
- **Obvious**: yes only when there is one sensible approach, it stays within a couple of files, it changes no API, data model or user facing behaviour beyond what the ticket states, and there are no open questions. Otherwise no
```
