# Sources

`<start>` is the first day of the window as `YYYY-MM-DD`

## GitHub

| Need | Command |
| --- | --- |
| PRs opened or updated | `gh search prs --author=@me --updated=">=<start>" --owner <org> --json title,url,state,repository,updatedAt` |
| PRs merged | the same with `--merged-at=">=<start>"` |
| Reviews given | `gh search prs --reviewed-by=@me --updated=">=<start>" --owner <org> --json title,url,repository` |
| Direct commits, for teams without PRs | `gh search commits --author=<login> --committer-date=">=<start>" --owner <org> --json sha,commit,repository` |

Leave out `--owner` when the user wants every organisation. Merge commits that belong to a listed PR into that PR

## JIRA

`searchJiraIssuesUsingJql` with:

```
(assignee = currentUser() OR reporter = currentUser()) AND updated >= "<start>" ORDER BY updated DESC
```

Done tickets, status changes and the user's own comments matter. A ticket that was only touched by someone else doesn't

## Linear

`list_issues` with assignee `me`, updated after `<start>`, plus issues the user created in the window

## Slack

Any Slack MCP works, the official one, a community server or one behind a gateway like Runlayer. Find its tools by what they do: who the current user is, searching messages, reading a thread. Tools may be hidden until you search the tool catalog for "slack". The names below are the official server's

1. `slack_read_user_profile` with no user id gives the user's own id
2. `slack_search_public` with `from:<@USER_ID> after:<day before start>` finds their messages in public channels. `slack_search_public_and_private` covers private channels and asks the user for consent first
3. `slack_read_thread` on the threads that look like decisions, incidents or help given, to get the outcome right

Search allows about 10 calls a minute, so search once or twice and read only the threads that matter. When no Slack tools turn up, say so and offer the official server: `/plugin install slack` in Claude Code, which needs a workspace admin's approval. If the user's search syntax differs, adapt the query to what the server documents
