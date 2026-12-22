from google.adk.agents import Agent
from google.adk.agents.remote_a2a_agent import RemoteA2aAgent

worker = RemoteA2aAgent(
    name = "worker_agent",
    description = "Creates files and completes tasks using MCP.",
    agent_card = "http://localhost:8001/.well-known/agent-card.json"
)

INSTRUCTION = """
You coordinate with the remote worker through A2A.
Ask the worker to create a small Python file in its
permitted workspace. Then report what it completed
and which file it created.
"""

reviewer_agent = Agent(
    model = "gemini-3.5-flash-lite",
    name = "reviewer_agent",
    instruction = INSTRUCTION,
    sub_agents = [worker]
)

root_agent = reviewer_agent