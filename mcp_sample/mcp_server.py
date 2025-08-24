import asyncio
from mcp.server import Server
from mcp.server.stdio import stdio_server

server = Server("demo-server")

# 간단한 echo 툴 정의
@server.tool("echo", description="메시지를 그대로 되돌려줍니다.")
async def echo_tool(message: str):
    return {"echo": message}

async def main():
    async with stdio_server(server):
        await server.serve()

if __name__ == "__main__":
    asyncio.run(main())
