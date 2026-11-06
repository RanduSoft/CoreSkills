# Plan agent prompt

Fill every `<placeholder>` before handing it over. Leave out a section that has nothing in it

```markdown
You are planning <KEY> in the worktree at "<worktree path>", based on origin/<base>. Read only: change no files, run no builds, write nothing to the tracker
Quote every path in commands, it may contain spaces

## Writing
Succinct, no filler, no em dashes, no periods at the end of sentences

## Ticket
Fetch it with its comments, attachments and linked tickets: <tool and parameters for this tracker>. Tracker tools may be hidden until you search the tool catalog for them
The ticket says what to build. How to build it is your job to find out

Decisions already made:
<decisions and answers from discuss-ticket, or "none">

