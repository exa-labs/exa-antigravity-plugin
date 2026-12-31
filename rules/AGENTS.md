# Exa web search

The libraries, APIs and tools in this project change every day. When a task depends on information outside the repository, use Exa instead of relying on training data.

- Use `web_search_exa` to find current documentation, changelogs, issues, real-world examples and news.
- Use `web_fetch_exa` to read a URL the user shares, or a search result whose content is not enough.
- Cite the URL of every source you use.

## Antigravity tool discovery

The bundled MCP server appears in Antigravity as `exa-web_exa`. A manually configured server may be named `exa`.

- With lazy loading (the default), look for Exa tools in the deferred or `Lazy:` tool list. Read the tool's cached schema, then use `call_mcp_tool` with that `ServerName` and `ToolName` set to `web_search_exa` or `web_fetch_exa`.
- With eager loading, use the matching direct tool, such as `mcp_exa-web_exa_web_search_exa` or `mcp_exa-web_exa_web_fetch_exa`, or the equivalent `mcp_exa_*` tool for a manually configured server.
- Check both lazy and direct tools before concluding that Exa is unavailable.
