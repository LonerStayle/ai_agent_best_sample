import asyncio
import argparse
from mcps.server_memory import server_memory
from mcps.server_filesystem import server_filesystem

# uv run python mcp_sample/mcp_client.py --mode m

async def run():
    parser = argparse.ArgumentParser(description="옵션 플래그 예제")
    parser.add_argument("--mode", type=str, default="m", help="실행 모드 선택")
    args =  parser.parse_args()
    if args.mode == "m":
        await server_memory()
    else:
        await server_filesystem()
    

asyncio.run(run())