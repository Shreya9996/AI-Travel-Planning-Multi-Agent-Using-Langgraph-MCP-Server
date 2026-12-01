from langchain_mcp_adapters.client import MultiServerMCPClient
from dotenv import load_dotenv
import os
import asyncio

load_dotenv()

openweather_api_key = os.getenv("OPENWEATHER_API_KEY")

client = MultiServerMCPClient(
    {
        "weather": {
            "transport": "stdio",
            "command": r"C:\Users\Admin\OneDrive\Documents\AI_Travel_planning_MultiAgent\My_Agents_and_mcp\langgraph_agents\Scripts\python.exe",
            "args": [
                r"C:\Users\Admin\OneDrive\Documents\AI_Travel_planning_MultiAgent\My_Agents_and_mcp\custome_weather_mcp.py"
            ],
            "env": {"OPENWEATHER_API_KEY": openweather_api_key},
        }
    }
)


async def main():
    print("Loading tools...")

    tools = await client.get_tools()

    print("\nAvailable MCP Tools:")

    for tool in tools:
        print(f"\nName: {tool.name}")
        print(f"Description: {tool. description}")


if __name__ == "__main__":
    asyncio.run(main())
