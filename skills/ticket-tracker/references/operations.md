# Ticket operations

Names as the official servers expose them. Gateways may add prefixes or suffixes, and other servers use their own names, so match by what the tool does

| Operation | Linear | Jira (Atlassian) |
| --- | --- | --- |
| Current user | `whoami` | `getJiraCurrentUser` or `atlassianUserInfo` |
| Read a ticket | `get_issue` | `getJiraIssue` |
| Read comments | `list_comments` | `listJiraIssueComments` |
| Search | `list_issues` with a query or filters | `searchJiraIssuesUsingJql` |
| Teams or projects | `list_teams`, `list_projects` | `listJiraProjects` |
| Create | `save_issue` without an id | `createJiraIssue` |
| Required fields | team is enough | `getJiraIssueTypeMetaWithFields` |
| Update fields | `save_issue` with the id | `editJiraIssue` |
| Available statuses | `list_issue_statuses` for the team | `listJiraIssueTransitions` for the issue |
| Change status | `save_issue` with the state | `transitionJiraIssue` with the transition id |
| Assign | `save_issue` with assignee `me` or a name | `editJiraIssue` with an account id from `lookupJiraAccountId` |
| Comment | `save_comment` | `addOrEditJiraIssueComment` |
| Labels | `list_issue_labels` | allowed values from `getJiraIssueTypeMetaWithFields` |
| Priorities and components | priority is a number, 1 urgent to 4 low, 0 none | allowed values from `getJiraIssueTypeMetaWithFields` |
| Cycles or sprints | `list_cycles` for the team | boards and sprints tools, reached through `discover` |
| Projects, epics, parents | `project`, `milestone` and `parentId` on `save_issue` | epic or parent issue key on create |
| Relations and links | `relatedTo`, `blocks`, `blockedBy` and `links` on `save_issue` | issue links through `discover` |
| Branch name | the issue's suggested git branch name | none, build `<KEY>-<title in lowercase kebab case>` |

## Linear notes

- Tools accept readable references: `ABC-123`, team keys, `me`
- `get_issue` returns linked tickets only with `includeRelations: true`
- Linear has no issue types. Bug, feature and the like are labels
- Older Linear servers name the current user tool `get_authenticated_user`

## Jira notes

- The Atlassian v2 server lists only its main tools. Reach the rest (transitions, projects, issue type fields, user lookup) through `discover`, then `executeRead` or `executeWrite`
- Older v1 connections use `getVisibleJiraProjects`, `getTransitionsForJiraIssue`, `addCommentToJiraIssue` and `getJiraProjectIssueTypesMetadata`
- Self hosted servers like `sooperset/mcp-atlassian` use snake case: `jira_get_issue`, `jira_search`, `jira_create_issue`, `jira_update_issue`, `jira_transition_issue`, `jira_add_comment`

## Jira through acli

The fallback when the Atlassian MCP is down. Install with `brew tap atlassian/homebrew-acli && brew install acli`, sign in with `acli jira auth login --web`

| Operation | Command |
| --- | --- |
| Signed in as | `acli jira auth status` |
| Read a ticket | `acli jira workitem view <KEY> --fields '*all' --json` |
| Read comments | `acli jira workitem comment list --key <KEY> --json` |
| Change status | `acli jira workitem transition --key "<KEY>,<KEY>" --status "<status name>" --yes` |
| Assign | `acli jira workitem assign --key <KEY> --assignee "@me" --yes` |
| Comment | `acli jira workitem comment create --key <KEY> --body-file <file>` |

acli can't list the transitions available to a ticket. It moves by status name, so take the names from the MCP or from the ticket's current workflow, and report the error verbatim when a name doesn't match
