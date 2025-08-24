import asyncio
from rich import print_json
from mcp.client.stdio import stdio_client, StdioServerParameters
from mcp import ClientSession

async def server_filesystem():
    params = StdioServerParameters(
        command="npx",
        args=["@modelcontextprotocol/server-filesystem"],
        env=None
    )

    async with stdio_client(params) as (r, w):
        async with ClientSession(r, w) as session:
            await session.initialize()

            tools = (await session.list_tools()).tools
            print("사용 가능한 도구들:", [t.name for t in tools])

            # 예: 디렉토리 목록 가져오기
            # resp = await session.call_tool("list_directory", {"path": "/data"})
            # print("\n--- 디렉토리 내용 ---")
            # print_json(data=resp)

            # # 예: 파일 내용 읽기 (파일이 있을 경우)
            # resp2 = await session.call_tool("read_file", {"path": "/path/to/dir1/example.txt"})
            # print("\n--- example.txt 내용 ---")
            # print(resp2.get("content"))

