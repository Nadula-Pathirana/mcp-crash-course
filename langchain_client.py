import asyncio
from dotenv import load_dotenv

load_dotenv()

# pyrefly: ignore[missing-import]
from langchain_mcp_adapters import MultiMcpServer
from langchain_openai import ChatOpenAI
# pyrefly: ignore[missing-import]
from langchain.prebuilt import create_react_agent

llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)

async def main():
    print("Connecting to MCP Server...")

if __name__ == "__main__":
    asyncio.run(main())


    