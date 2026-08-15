import argparse
import asyncio
import sys
import logging
from agent.mcp_agent import MCPAgentWrapper

logger = logging.getLogger("CLI")

def parse_args():
    parser = argparse.ArgumentParser(
        description="Run real-time web search queries using Bright Data MCP & LangGraph Agent."
    )
    parser.add_argument(
        "query",
        type=str,
        nargs="?",
        help="The question or task prompt to pass to the agent."
    )
    parser.add_argument(
        "--model",
        type=str,
        default="qwen2.5:3b",
        help="Ollama model name to use (default: qwen2.5:3b)."
    )
    return parser.parse_args()


async def main():
    args = parse_args()
    
    # Prompt user interactively if command line argument is missing
    user_query = args.query
    if not user_query:
        print("\n--- Interactive MCP Search Agent ---")
        user_query = input("Enter your question: ").strip()

    if not user_query:
        print("Error: No query provided. Exiting.")
        sys.exit(1)

    print(f"\n[+] Starting agent with Ollama model '{args.model}'...")
    print(f"[+] Query: {user_query}\n")

    agent_wrapper = MCPAgentWrapper(model_name=args.model)
    
    try:
        await agent_wrapper.initialize()
        answer = await agent_wrapper.query(user_query)
        
        print("\n" + "=" * 50)
        print("AGENT RESPONSE:")
        print("=" * 50)
        print(answer)
        print("=" * 50 + "\n")

    except Exception as e:
        logger.error(f"Execution failed: {e}", exc_info=True)


if __name__ == "__main__":
    asyncio.run(main())
