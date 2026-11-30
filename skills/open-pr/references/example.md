# Example PR

**Title**: `[ABC-123] Use Xcode 26.5 in iOS workflows`

```markdown
# Purpose
Update the iOS GitHub Actions workflows to use the Xcode 26.5 image now available on the hosted macOS runners, so test, release, and TestFlight builds compile against the latest toolchain

# Implementation
Switched the `Select Xcode` step in all three Xcode-using workflows from the default `Xcode.app` symlink to the explicit `/Applications/Xcode_26.5.app/Contents/Developer` path:
- `.github/workflows/test.yml`
- `.github/workflows/release.yml`
- `.github/workflows/beta.yml`

No other workflow shells out to Xcode (the lint job runs on Ubuntu)

# Ticket
[ABC-123](https://example.atlassian.net/browse/ABC-123)
```

