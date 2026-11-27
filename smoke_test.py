import asyncio
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def main():
    script = Path(__file__).with_name("server.py").resolve()
    params = StdioServerParameters(command=sys.executable, args=[str(script)])
    async with stdio_client(params) as (reader, writer):
        async with ClientSession(reader, writer) as session:
            await session.initialize()
            tools = await session.list_tools()
            assert "next_departure" in {tool.name for tool in tools.tools}

            for at, departure, wait in [
                ("07:15", "07:40", 25),
                ("07:40", "07:40", 0),
                ("09:00", None, None),
            ]:
                result = await session.call_tool(
                    "next_departure", {"route": "m1", "at": at}
                )
                assert not result.isError
                assert result.structuredContent == {
                    "route": "M1", "departure": departure, "wait_minutes": wait
                }

            for route, at in [("M3", "07:00"), ("M1", "24:00")]:
                result = await session.call_tool(
                    "next_departure", {"route": route, "at": at}
                )
                assert result.isError

    print("6 checks passed over MCP stdio.")


if __name__ == "__main__":
    asyncio.run(main())
