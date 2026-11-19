"""MCP servers the agent can use, next to the tools in tools.py.

An MCP server is a separate program that offers tools. agno connects to every
server listed below at the start of each question, and the model sees their
tools like the ones in tools.py: a name, a description and the arguments.

There are none yet. To add one, return it from mcp_servers(), for example:

    MCPTools(command="uvx mcp-server-time")                               # a local server, over stdio
    MCPTools(url="https://example.com/mcp", transport="streamable-http")  # a remote server
"""

from agno.tools.mcp import MCPTools


def mcp_servers() -> list[MCPTools]:
    """A fresh connection for every question: the eval asks several questions at
    the same time, and one connection can't be shared between them."""
    return []
