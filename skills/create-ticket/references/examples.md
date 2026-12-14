# Right sized tickets

## Small bug

Good:

```markdown
**Login button does nothing on iPad in landscape**

On the login screen, enter valid credentials and tap Sign in in landscape. Nothing happens. Portrait works

Fix the bug
```

Bad, the same bug:

```markdown
**Login issue**

### Story
As an iPad user, I want to authenticate successfully so that I can access my account

### Business impact
### Root cause
Unknown, needs investigation
### Proposed investigation
### Design references
### Regression matrix
### Analytics considerations
```

The good one names the screen, the steps and the device, and its last line is all the acceptance a fix needs. The bad one has a story nobody asked for and headings with nothing under them

## Feature

Good:

```markdown
**Recover an unsent message after losing connection**

Keep the draft when sending fails. Show Retry beside the failed message

Retrying sends the message once, even if the original request succeeded before the connection dropped

Design: [failed message and retry states](<frame link>)
```

The once only rule earns its line, since leaving it out changes what gets built and tested. The button's color doesn't, the design link covers it
