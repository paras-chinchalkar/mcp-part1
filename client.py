from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain_groq import ChatGroq
from langgraph.prebuilt import create_react_agent
from dotenv import load_dotenv
import asyncio
import os

load_dotenv()

# Define model
model = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0
)

# Create agent (no tools here, but you can pass them if needed)
agent = create_react_agent(model, tools=[])

async def main():
    math_response = await agent.ainvoke(
        {"messages": [{"role": "user", "content": "what is (3*5)*12"}]}
    )
    print("Math response:", math_response["messages"][-1].content)

asyncio.run(main())
