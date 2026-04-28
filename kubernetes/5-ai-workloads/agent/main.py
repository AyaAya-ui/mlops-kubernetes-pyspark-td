"""
Math Agent using PydanticAI + FastMCP server.

The agent connects to the MCP server (exposed via SSE) and uses its math
tools to answer calculation questions.

Usage:
    MCP_SERVER_URL=http://localhost:8000/sse python main.py
"""

import asyncio
import os

import httpx
from pydantic_ai import Agent
from pydantic_ai.mcp import MCPServerSSE
from pydantic_ai.models.openai import OpenAIChatModel
from pydantic_ai.providers.openai import OpenAIProvider

MCP_SERVER_URL = os.getenv("MCP_SERVER_URL", "http://localhost:8000/sse")
OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434/v1")
MODEL_NAME = os.getenv("MODEL_NAME", "mistral")


def build_agent() -> Agent:
    """Build a PydanticAI agent connected to local Ollama and the MCP server."""
    http_client = httpx.AsyncClient(timeout=120.0)
    provider = OpenAIProvider(
        base_url=OLLAMA_BASE_URL,
        api_key="ollama",  # required but unused by Ollama
        http_client=http_client,
    )
    model = OpenAIChatModel(MODEL_NAME, provider=provider)
    mcp_server = MCPServerSSE(url=MCP_SERVER_URL)

    return Agent(
        model=model,
        mcp_servers=[mcp_server],
        system_prompt=(
            "You are a helpful math assistant. "
            "Always use the available tools to perform calculations. "
            "Show the result clearly."
        ),
    )


async def main() -> None:
    print(f"Math Agent starting...")
    print(f"MCP Server : {MCP_SERVER_URL}")
    print(f"LLM        : {MODEL_NAME} @ {OLLAMA_BASE_URL}")
    print("-" * 50)

    agent = build_agent()

    questions = [
        "What is 42 + 58?",
        "What is 100 - 37?",
        "What is 6 multiplied by 7?",
        "What is 144 divided by 12?",
        "What is 2 to the power of 10?",
    ]

    async with agent.run_mcp_servers():
        for question in questions:
            print(f"\nQ: {question}")
            result = await agent.run(question)
            print(f"A: {result.output}")


if __name__ == "__main__":
    asyncio.run(main())
