# Figma

## Connecting

The official Figma MCP server, directly or through a company gateway like Runlayer, which then lists it in its catalog

- Claude Code: `claude mcp add --transport http figma https://mcp.figma.com/mcp`, then `/mcp` to sign in. Or the plugin: `claude plugin install figma@claude-plugins-official`
- Codex: `codex mcp add figma --url https://mcp.figma.com/mcp`
- Desktop server, when the remote one isn't allowed: in a Figma design file, Dev Mode (Shift+D), "Enable desktop MCP server", then add `http://127.0.0.1:3845/mcp`. It lacks the comment and library tools

Reading needs a Dev or Full seat. View and Collab seats get 20 calls a month, so read only the frames in scope

## Tools for a review

| Need | Tool |
| --- | --- |
| Frame structure, layer names, sizes | `get_metadata` |
| Layout, styles and the components used | `get_design_context` |
| What it looks like | `get_screenshot` |
| Tokens and variables | `get_variable_defs` |
| Which components map to code | `get_code_connect_map` |
| Design system components and libraries | `search_design_system`, `get_libraries` |
| Designer and PM discussion on the file | `get_comments` |
| Figma Make prototypes | paste the Make link, its files come through as resources |

Paste the frame link: the server reads the file and node from it. A link's `node-id=12-34` is node `12:34`

## Inspecting a file

1. **Scope**: start with `get_metadata` on the page or section, find the handoff section and the frames in scope, and skip explorations and abandoned alternatives unless asked
2. **Frames**: fetch `get_design_context` and `get_screenshot` only for the frames in scope
3. **States**: check component variants, instance properties, overrides, nested components and overlays before calling a state missing, since many live in the components rather than in their own frame
4. **Design system**: check that instances come from the library and that colors, spacing and type are bound to variables, with their modes (light, dark). Code Connect shows the mapping to code for the target platform. A missing mapping doesn't prove a component is off system
5. **Prototype**: read triggers, destinations, dismissal and back behaviour where the file has them. Treat Figma Make files as explorations until the designer confirms what made it into the handoff
6. **Accessibility**: draft the intended labels, focus order and announcements. Checking them in the running app is `verify-change`'s job

## Version history

The review compares PRD versions against the baseline the last review recorded, so Figma's own history is optional. No MCP tool reads it. The REST API's `GET https://api.figma.com/v1/files/<file key>/versions` does, with a personal access token in the `X-Figma-Token` header and the `file_versions:read` scope. A file's edit date says little on its own, since an untouched frame can sit in a file edited yesterday

## Writing

The remote server can edit files through `use_figma`, which runs the Figma Plugin API, and can resolve comment threads. It has no tool for posting comments. Place handoff notes on the frames through `use_figma` only for the file's designer and after they approve them. Never change the design itself and never resolve anyone's comment threads

## Sketch

Sketch's Mac app has its own local MCP server at `http://localhost:31126/mcp`, started with ⌘K then "MCP". The same review works through it for teams on Sketch
