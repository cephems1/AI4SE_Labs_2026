#!/usr/bin/env python3
"""
A minimal local MCP (Model Context Protocol) server.

It exposes exactly one tool, `word_count`, which counts the number of
words in a piece of text handed to it by the model. This is deliberately
simple: the point of this assignment is to show the full round trip
(server -> tool catalogue -> model call -> tool execution -> result),
not to build something elaborate.

Run it directly to sanity-check it starts:
    python3 server.py

Normally, though, you don't run it yourself: your coding assistant's MCP
client launches this script as a subprocess and talks to it over stdio
using the Model Context Protocol (JSON-RPC 2.0 framed messages).
"""

from mcp.server.mcpserver import MCPServer

# The server's name, as it will show up in your coding assistant's list
# of connected MCP servers / tools.
mcp = MCPServer("demo-word-count-server")


@mcp.tool()
def word_count(text: str) -> str:
    """Count the number of words in the given text.

    Args:
        text: The text whose words should be counted.

    Returns:
        A short human-readable sentence stating the word count.
    """
    words = text.split()
    return f"The text contains {len(words)} word(s)."


if __name__ == "__main__":
    # "stdio" transport: the server reads/writes MCP protocol messages on
    # stdin/stdout. This is the standard way local MCP servers are run by
    # coding assistants (VS Code Copilot, Claude Code, Claude Desktop, etc.).
    mcp.run(transport="stdio")
