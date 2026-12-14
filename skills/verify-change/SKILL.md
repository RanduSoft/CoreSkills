---
name: verify-change
description: Test a code change in the running app, in an iOS simulator or Android emulator for native, React Native, Flutter or other mobile apps and in a browser for web and frontend work, covering the change and everything around it, compared against the design when there is one, then capture screenshots or a recording for the PR. Called by implement-ticket and watch-pr after the build and tests pass. Use directly when the user asks to test, try, check or demo a change in the simulator, emulator or browser
---

# Verify change

Builds and tests cover the code paths. This skill tests what the user will see, then keeps the proof for the PR

It needs the worktree path, what changed and what to check, usually the acceptance criteria or repro steps. A caller may also pass the device or port to use and a folder for screenshots. Changes with nothing to run, like a backend library or a CI config, skip this skill, the tests are the check

The repo's `AGENTS.md` or `CLAUDE.md` comes first when it says how to run or test the app

## 1. Pick the target

From the files that changed and the project type:

- **Native iOS, iPadOS, watchOS, tvOS, visionOS**: a simulator
- **Native Android**: an emulator
- **React Native, Expo, Flutter, Kotlin Multiplatform, Capacitor**: a simulator and an emulator when the change reaches shared code, otherwise just the platform it touches
- **Web or frontend**: a browser, against the project's local dev server

## 2. Pick the tools

Prefer tools that work through the accessibility tree over driving the simulator screen directly. Tools may be hidden until searched for, so search the tool catalog for "simulator", "emulator" and "browser" before deciding one is missing. Pass the device explicitly on every call, since some tools default to a real phone or tablet that's plugged in. Use the first that's available:

**iOS**
1. MobileBuildMCP, formerly XcodeBuildMCP, or the AXe CLI on its own
2. Device MCP
3. `xcodebuild` and `xcrun simctl`

**Android**
1. Device MCP
2. `emulator` and `adb`

**Browser**
1. A browser built into the agent app, like the Claude desktop app's browser pane
2. A Chrome MCP, like Chrome DevTools MCP or Claude in Chrome
3. Playwright MCP

When only the command line is left, offer once to install the better tool from [references/tools.md](references/tools.md), and carry on with the command line if the user declines. The commands are in [references/cli.md](references/cli.md)

## 3. Run it

- Use the device, port and folder the caller passed. Otherwise boot a simulator or emulator nobody is using, never one the user already has open. `adb devices` maps a running emulator to its serial
- Note the starting state before changing it: appearance, text size, rotation, permissions
- Build and launch with the project's own commands. React Native and Expo need their bundler, Flutter its own run command, each on its own port when several agents run at once
- Start the dev server for web work with the project's own command, in the background, and open it by URL. Don't add config files to the project for the browser tool
- Start capturing logs before launching the app, since some tools only record from the moment you ask
- Local runs can send real analytics and ad requests. Use the build type or flag the project has for turning them off, when it has one
- Sign in only with test accounts from the project's seed or fixture files, or ones the user gave. When the flow needs an account you don't have, ask, or in the background report the check as blocked
- System prompts for tracking, notifications or location block the screen: pick the privacy preserving answer, or set the permission up front when the test needs it, then take the screenshot again

## 4. Test the change and what's around it

Run the checks the change can affect. A copy change doesn't need rotation and offline, a new screen needs most of the list


- **The change**: every acceptance criterion, and for a bug, the repro steps, which should no longer reproduce it
- **The flow around it**: the screens before and after it, other ways into the same screen, and other features that use the code that changed
- **States**: empty, loading, error, offline, very long text
- **Appearance**: light and dark mode, a larger text size, a small screen, rotation and iPad when the app supports them
- **Data**: what should survive a relaunch does
- **Design**: when the ticket links a Figma, Sketch or other design and a design MCP is available, compare the screens with the design: layout, spacing, colors, typography and copy
- **Logs**: new errors or crashes from the app's own process, the browser console or failed network requests. Built in browser panes may only show requests to the page's own site, so check calls to APIs and CDNs with a Chrome MCP or `performance.getEntriesByType('resource')`

When something fails, go back to the code, fix it, rebuild and test again. When a check can't run here, it goes in the report as a step for a person

## 5. Report

- What you tested and on which target (device and OS version, or browser)
- Pass or fail for each acceptance criterion, and for the checks around it
- Differences from the design
- New errors from the logs
- The checks only a person can do, like real hardware, payments, push notifications or third party sign in

Never report a check as passed if it didn't run

Save a screenshot of each changed screen, in light and dark mode when both apply, or a short recording when the change is a flow or an animation. Name them `<KEY>-<screen>-<variant>`, like `ABC-123-settings-dark` or `ABC-123-settings-large-text`, with the screen name alone when there's no ticket. Keep them in the caller's folder or a temporary folder outside the repo, never commit them, and include the paths in the report so `open-pr` can put them in the PR's `# Demo` section. Tools that save screenshots somewhere else need them copied over

## 6. Clean up

Put back the starting state you noted, stop the bundler and dev server, and shut down any simulator or emulator you booted. Delete data the check created on shared servers, like test records or share links, unless the project says test data can stay
