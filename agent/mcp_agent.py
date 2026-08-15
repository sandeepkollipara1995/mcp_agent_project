import os
import logging
from typing import Optional
from dotenv import load_dotenv

from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain_ollama import ChatOllama
from langgraph.prebuilt import create_react_agent

load_dotenv()

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - [%(levelname)s] - %(name)s - %(message)s"
)
logger = logging.getLogger("MCPAgentWrapper")


class MCPAgentWrapper:
    """Wrapper class to manage MCP client initialization and LangGraph ReAct agent execution."""

    def __init__(
        self,
        model_name: str = "qwen2.5:3b",
        api_token: Optional[str] = None,
        system_prompt: Optional[str] = None
    ):
        self.model_name = model_name
        self.api_token = api_token or os.getenv("BRIGHT_DATA_API_TOKEN")
        self.system_prompt = system_prompt or (
            "You are a web search agent with access to Bright Data tools to fetch the latest real-time web data."
        )

        if not self.api_token:
            logger.warning("BRIGHT_DATA_API_TOKEN is missing! MCP server initialization may fail.")

        self.client: Optional[MultiServerMCPClient] = None
        self.agent = None

    async def initialize(self):
        """Initializes the MCP client and builds the LangGraph ReAct agent."""
        logger.info("Initializing MultiServerMCPClient connection to Bright Data MCP...")
        
        self.client = MultiServerMCPClient({
            "bright_data": {
                "command": "npx",
                "args": ["@brightdata/mcp"],
                "env": {
                    "API_TOKEN": self.api_token or ""
                },
                "transport": "stdio",
            }
        })

        logger.info("Fetching tools from MCP servers...")
        tools = await self.client.get_tools()
        logger.info(f"Loaded {len(tools)} tool(s) successfully.")

        logger.info(f"Initializing ChatOllama model: {self.model_name}")
        llm = ChatOllama(model=self.model_name)

        logger.info("Building ReAct agent...")
        self.agent = create_react_agent(
            model=llm,
            tools=tools,
            prompt=self.system_prompt
        )
        logger.info("Agent initialization complete.")

    async def query(self, question: str) -> str:
        """Sends a prompt to the agent and returns the final response string."""
        if not self.agent:
            raise RuntimeError("Agent is not initialized. Call `await initialize()` first.")

        logger.info(f"Processing query: '{question}'")
        
        inputs = {"messages": [{"role": "user", "content": question}]}
        response = await self.agent.ainvoke(inputs)
        
        # Extract the last message content from response
        messages = response.get("messages", [])
        if messages:
            return messages[-1].content
        
        return "No response received from agent."
