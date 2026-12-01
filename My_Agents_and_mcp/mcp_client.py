from langchain_mcp_adapters.client import MultiServerMCPClient
from dotenv import load_dotenv
from langchain_groq import ChatGroq
import os

load_dotenv()
import asyncio

from langgraph.checkpoint.postgres import PostgresSaver
from langgraph.prebuilt import ToolNode, tools_condition
from typing import TypedDict, Annotated
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage, BaseMessage
from langgraph.graph import StateGraph, START, END

OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY")
AVIATION_STACK_API_KEY = os.getenv("AVIATION_STACK_API_KEY")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

client = MultiServerMCPClient(
    {
        "aviationstack": {
            "transport": "stdio",
            "command": "uvx",
            "args": ["aviationstack-mcp"],
            "env": {"AVIATION_STACK_API_KEY": AVIATION_STACK_API_KEY},
        },
        "weather": {
            "transport": "stdio",
            "command": r"C:\Users\Admin\OneDrive\Documents\AI_Travel_planning_MultiAgent\My_Agents_and_mcp\langgraph_agents\Scripts\python.exe",
            "args": [
                r"C:\Users\Admin\OneDrive\Documents\AI_Travel_planning_MultiAgent\My_Agents_and_mcp\custome_weather_mcp.py"
            ],
            "env": {"OPENWEATHER_API_KEY": OPENWEATHER_API_KEY},
        },
        "tavily": {
            "transport": "streamable_http",
            "url": f"https://mcp.tavily.com/mcp/?tavilyApiKey={TAVILY_API_KEY}",
        },
    }
)


GROQ_API_KEY = os.getenv("GROQ_API_KEY")
DATABASE_URL = os.getenv("DATABASE_URL")


llm = ChatGroq(model="openai/gpt-oss-120b")

search_tool = None
aviation_tool = {}


async def intialize_mcp_tools():

    global search_tool, aviation_tool

    if search_tool is not None and aviation_tool:
        return

    tools = await client.get_tools()

    search_tool = next(tool for tool in tools if tool.name == "tavily_search")

    aviation_tool = {tool.name: tool for tool in tools if tool.name != "tavily_search"}


async def tavily_search(query: str):

    await intialize_mcp_tools()
    response = await search_tool.ainvoke({"query": query})
    return response


async def aviation_mcp_call(tool_name: str, tool_args: dict = None):

    tools = await client.get_tools()

    tool = next(tool for tool in tools if tool.name == tool_name)

    result = await tool.ainvoke(tool_args or {})
    return result


async def get_airport_info():
    await intialize_mcp_tools()
    tool = aviation_tool.get("list_airports")

    if tool is None:
        return "Airport tool is unavailable"

    result = await tool.ainvoke({})

    return result


async def get_airlines_info():
    await intialize_mcp_tools()
    tool = aviation_tool.get("list_airlines")

    if tool is None:
        return "Airline tool is unavailable "

    result = await tool.ainvoke({})

    return result


weather_tool = None
forcast_tool = None


async def initialize_weather_tools():

    global weather_tool, forcast_tool

    if weather_tool is not None and forcast_tool is not None:
        return

    tools = await client.get_tools()

    weather_tool = next(tool for tool in tools if tool.name == "get_current_weather")
    forcast_tool = next(tool for tool in tools if tool.name == "get_forcast")


async def get_current_weather(city: str):
    await initialize_weather_tools()

    result = await weather_tool.ainvoke({"city": city})
    return result


async def get_weather_forecast(city: str):
    await initialize_weather_tools()

    result = await forcast_tool.ainvoke({"city": city})
    return result


def Destination_Extractor(text: str):

    prompt = f""" Extract only the city or country name 
    Query : {text}
    return onlt destination name without any other text or explanations .
    """
    response = llm.invoke(prompt)

    return response.content.strip()


async def main():

    print("Loading MCP tools...")

    await intialize_mcp_tools()
    await initialize_weather_tools()

    print("\nMCP initialization completed!")


if __name__ == "__main__":
    asyncio.run(main())
