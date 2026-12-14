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

## Version history

No MCP tool reads a file's history. To compare PRD changes with design changes, the REST API's `GET https://api.figma.com/v1/files/<file key>/versions` returns them, with a personal access token in the `X-Figma-Token` header and the `file_versions:read` scope. Without a token, compare the PRD's change dates with what the frames show today, and say the history wasn't checked

## Writing

The remote server can edit files through `use_figma` and resolve comment threads, and it has no tool for posting comments. Write into Figma only when the designer says yes, and prefer giving the specs as Markdown for them to place

## Sketch

Sketch's Mac app has its own local MCP server at `http://localhost:31126/mcp`, started with ⌘K then "MCP". The same review works through it for teams on Sketch
