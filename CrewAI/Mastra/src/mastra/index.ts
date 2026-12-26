import path from 'node:path';
import fs from "node:fs";
import { fileURLToPath } from 'node:url';

import 'dotenv/config';
import * as database from "./database";

import { Agent } from '@mastra/core/agent';
import { createTool } from "@mastra/core/tools";
import { z } from "zod";

import { MCPClient } from "@mastra/mcp";
import { Mastra } from "@mastra/core/mastra";

const MODEL = "openai/gpt-6-luna";
const WORKSPACE = path.join(path.dirname(fileURLToPath(import.meta.url)), "..", "..", "mnt")
fs.mkdirSync(WORKSPACE, { recursive: true});

const list_todos = createTool({
  id: "list_todos",
  "description": "List every todo on the board. A goal has parent_id None; a step has parent_id set to its goal's id.",
  execute: async () => {
    return database.list_todos();
  }
})

const plan_steps = createTool({
  id: "plan_steps",
  "description": "Break a goal into an ordered checklist of steps on the board. Pass the goal's id and a short list of step descriptions.",
  inputSchema: z.object({
    goal_id: z.number(),
    steps: z.array(z.string())
  }),
  execute: async ({goal_id, steps}) => {
    return {
      goal_id: goal_id,
      step_id: steps.map(step => database.add_step(goal_id, step))
    };
  }
})

const complete_task = createTool({
  id: "complete_task",
  "description": "Mark a todo (a step or the goal) with this id as done and record a short result summary.",
  inputSchema: z.object({
    task_id: z.number(),
    result: z.string()
  }),
  execute: async ({task_id, result}) => {
    database.complete_todo(task_id, result)
    return {
        "task_id": task_id,
        "status": "done"
    };
  }
})

const filesystem = await new MCPClient({
  servers: {
    filesystem: {
      command: "npx",
      args: ["-y", "@modelcontextprotocol/server-filesystem", WORKSPACE],
      stderr: "ignore",
      cwd: WORKSPACE

    }
  }
}).listTools();

const INSTRUCTIONS = `
You are a careful worker with a shared todo board and a set of file tools.
Take the pending goal and see it through. Begin by laying out a short plan:
the handful of concrete steps the work itself breaks down into, added to the board under the goal. 
Then carry them out with your file tools, marking each step done as you finish it. Once the steps are all done, 
close the goal. Your files live in the single folder your tools are allowed to use.
`

const agent = new Agent({
  id: 'assistant',
  model: MODEL,
  name: 'Assistant',
  instructions: INSTRUCTIONS,
  tools: {list_todos, plan_steps, complete_task, ...filesystem}
});

export const mastra = new Mastra({
  agents: { assistant: agent }
});
