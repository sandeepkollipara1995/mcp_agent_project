import pytest
import asyncio
from agent.mcp_agent import MCPAgentWrapper

@pytest.mark.asyncio
async def test_agent_wrapper_initialization():
    wrapper = MCPAgentWrapper(model_name="qwen2.5:3b")
    await wrapper.initialize()
    
    assert wrapper.agent is not None, "Agent should be initialized"
    assert wrapper.client is not None, "MCP Client should be initialized"

@pytest.mark.asyncio
async def test_agent_query():
    wrapper = MCPAgentWrapper(model_name="qwen2.5:3b")
    await wrapper.initialize()
    
    response = await wrapper.query("What is 2 + 2?")
    assert isinstance(response, str)
    assert len(response) > 0
