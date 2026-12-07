import asyncio
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def check_server() -> None:
    server = StdioServerParameters(
        command=sys.executable,
        args=[str(Path(__file__).with_name("server.py").resolve())],
    )
    async with stdio_client(server) as (reader, writer):
        async with ClientSession(reader, writer) as session:
            await session.initialize()
            tools = await session.list_tools()
            if not any(tool.name == "health" for tool in tools.tools):
                raise RuntimeError("MCP tool discovery did not return health")

            result = await session.call_tool("health", arguments={})
            if result.isError or result.structuredContent != {"status": "ok"}:
                raise RuntimeError(f"Unexpected MCP health response: {result}")

    print("RepoPilot MCP server passed initialization, discovery, and health checks.")


if __name__ == "__main__":
    asyncio.run(asyncio.wait_for(check_server(), timeout=15))
