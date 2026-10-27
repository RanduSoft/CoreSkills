# Ticket operations

Names as the official servers expose them. Gateways may add prefixes or suffixes, and other servers use their own names, so match by what the tool does

| Operation | Linear | Jira (Atlassian) |
| --- | --- | --- |
| Current user | `whoami` | `getJiraCurrentUser` or `atlassianUserInfo` |
| Read a ticket | `get_issue` | `getJiraIssue` |
| Read comments | `list_comments` | `listJiraIssueComments` |
