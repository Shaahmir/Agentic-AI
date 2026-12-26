import os
import database

from pathlib import Path
from dotenv import load_dotenv
from agent_framework import Agent, MCPStdioTool
from agent_framework.devui import serve
from agent_framework.gemini import GeminiChatClient

load_dotenv(override = True)

MODEL = "gemini-3.5-flash-lite"

client = GeminiChatClient(
    model = MODEL
)

WORKSPACE = Path(__file__).parent.resolve() / "mnt"
WORKSPACE.mkdir(parents = True, exist_ok = True)

def list_todos() -> list[dict]:
    """List every todo on the board. A goal has parent_id None; a step has parent_id set to its goal's id."""
    return database.list_todos()

def plan_steps(goal_id: int, steps: list[str]) -> dict:
    """Break a goal into an ordered checklist of steps on the board. Pass the goal's id and a short list of step descriptions."""
    return {
        "goal_id": goal_id,
        "step_id": [database.add_step(goal_id, step) for step in steps]
    }

def complete_task(task_id: int, result: str) -> dict:
    """Mark a todo (a step or the goal) with this id as done and record a short result summary."""
    database.complete_todo(task_id, result)
    return {
        "task_id": task_id,
        "status": "done"
    }


filesystem = MCPStdioTool(
    name = "filesystem",
    command = "npx",
    args = ["-y", "@modelcontextprotocol/server-filesystem", str(WORKSPACE)],
    cwd = str(WORKSPACE)
)

INSTRUCTIONS = """
You are a careful worker with a shared todo board and a set of file tools.
Take the pending goal and see it through. Begin by laying out a short plan:
the handful of concrete steps the work itself breaks down into, added to the board under the goal. 
Then carry them out with your file tools, marking each step done as you finish it. Once the steps are all done, 
close the goal. Your files live in the single folder your tools are allowed to use.
"""

worker = Agent(
    client = client,
    name = "worker_agent",
    instructions = INSTRUCTIONS,
    tools = [list_todos, plan_steps, complete_task, filesystem]
)

serve(
    entities = [worker],
    port = 8000,
    auto_open = True,
    auth_enabled = False
)