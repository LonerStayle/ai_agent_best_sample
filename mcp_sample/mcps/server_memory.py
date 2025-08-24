from mcp.client.stdio import stdio_client, StdioServerParameters
from mcp import ClientSession
from rich import print_json
import json

async def server_memory():
    server_params = StdioServerParameters(
        command="npx",
        args=["@modelcontextprotocol/server-memory"],
        env=None
    )      
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            result = await session.list_tools()
            tools_list = result.tools  # 줬다면 .tools 속성으로 가져오기
            tool_names = [tool.name for tool in tools_list]
            print("Available tools:", tool_names)
            
            # 2. 엔티티 생성
            await session.call_tool("create_entities", {
                "entities": [
                    {"name": "Alice", "entityType": "person", 
                     "observations": ["Loves Python", "Lives in Seoul"]}
                ]
            })
            
            # 3. 그래프 전체 보기
            raw_graph = await session.call_tool("read_graph", {})
            if hasattr(raw_graph, "dict"):
                graph_data = raw_graph.dict()
            else:
                graph_data = raw_graph  # 이미 dict이나 list일 경우
            
            print("\n--- Graph Structure ---")
            print_json(data=graph_data)

            
            # resp = await session.call_tool("create_entities", {
            #     "entities": [{"name": "Alice", "entityType": "person", "observations": ["Loves Python", "Lives in Seoul"]}]
            # })
            # print("CREATE ENTITIES:", resp)

            # resp2 = await session.call_tool("create_relations", {
            #     "relations": [{"from": "Alice", "to": "Bob", "relationType": "knows"}]
            # })
            # print("CREATE RELATIONS:", resp2)

            # 이럴 때 추가 호출도 가능
            # resp_graph = await session.call_tool("read_graph", {})
            # print("GRAPH:", resp_graph)

