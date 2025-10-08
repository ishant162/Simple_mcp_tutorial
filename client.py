import asyncio

from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent

from langchain_groq import ChatGroq

from dotenv import load_dotenv
load_dotenv()


async def main():
    client = MultiServerMCPClient(
        {
            "math": {
                "command": "python",
                "args": [
                    "mathserver.py"  # Ensure correct abs path
                ],
                "transport": "stdio",
            },
            "weather": {
                # Ensure Server is running here
                "url": "http://localhost:8000/mcp",
                "transport": "streamable_http",
            }
        }
    )

    import os
    api_key = os.getenv("GROQ_API")
    tools = await client.get_tools()
    model = ChatGroq(model="qwen/qwen3-32b", groq_api_key=api_key)
    agent = create_react_agent(model, tools)

    math_response = await agent.ainvoke({
        "messages": [
            {"role": "user", "content": "What's the weather in Seattle?"}
        ]
    })
    print("Math Response: ", math_response['messages'][-1].content)

asyncio.run(main())
