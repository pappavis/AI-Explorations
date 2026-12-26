import asyncio, sys
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def check():
    async with stdio_client(
        StdioServerParameters(
            command=sys.executable, args=["scripts/zangman.py", "--mcp"]
        )
    ) as (r, w):
        async with ClientSession(r, w) as s:
            await s.initialize()
            print([t.name for t in (await s.list_tools()).tools])
            resp = await s.call_tool("check_dependencies", {})
            print(resp.content[0].text)
            assert not getattr(resp, "is_error", getattr(resp, "isError", True))


asyncio.run(check())
