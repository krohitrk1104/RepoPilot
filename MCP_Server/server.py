from mcp.server.fastmcp import FastMCP


mcp = FastMCP("RepoPilot")


@mcp.tool()
def health() -> dict[str, str]:
    """Confirm that the RepoPilot MCP server can respond to a tool call."""
    return {"status": "ok"}


if __name__ == "__main__":
    mcp.run(transport="stdio")
