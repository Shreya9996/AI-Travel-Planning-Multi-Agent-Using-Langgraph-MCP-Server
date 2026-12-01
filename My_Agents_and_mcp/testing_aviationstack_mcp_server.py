from langchain_mcp_adapters.client import MultiServerMCPClient
from dotenv import load_dotenv
import os
import asyncio

load_dotenv()

aviation_api_key = os.getenv("AVIATION_STACK_API_KEY")

if not aviation_api_key:
    raise ValueError("AviationStack API key not found in .env")

client = MultiServerMCPClient(
    {
        "aviationstack": {
            "transport": "stdio",
            "command": "uvx",
            "args": ["aviationstack-mcp"],
            "env": {"AVIATION_STACK_API_KEY": aviation_api_key},
        }
    }
)


async def main():

    print("Loading AviationStack MCP tools...")

    tools = await client.get_tools()

    print("\nAvailable Tools:")

    for tool in tools:
        print("\nTool Name:", tool.name)
        print("Description:", tool.description)


if __name__ == "__main__":
    asyncio.run(main())
