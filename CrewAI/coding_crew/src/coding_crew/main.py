#!/usr/bin/env python
import sys
import warnings

from datetime import datetime

from coding_crew.crew import CodingCrew

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

assignment = """
Write solution.py in the sandbox implementing Dijkstra's shortest-path
algorithm from scratch (stdlib only, use heapq — no third-party packages).

Define shortest_paths(edges, source): edges is a list of (u, v, weight)
tuples; return a dict of shortest distances from source to every reachable
node. Also define has_negative_edge(edges) -> bool.

Hardcode this graph: A->B(4), A->C(1), C->B(2), B->D(1), C->D(5), D->E(3),
B->E(7). If has_negative_edge is True, print "INVALID GRAPH" and stop.
Otherwise print shortest distances from A as sorted "NODE: DISTANCE" lines,
then print "MAX: <largest distance>".

Run the file and confirm the output is correct. Then, without writing or
running any code, reason through what happens if C->D's weight changed from
5 to 0 — would any shortest path change? Include that reasoning in your
answer.
"""

def run():
    """
    Run the crew.
    """
    inputs = {
        'assignment': assignment,
        'current_year': str(datetime.now().year)
    }

    try:
        CodingCrew().crew().kickoff(inputs=inputs)
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")


def train():
    """
    Train the crew for a given number of iterations.
    """
    inputs = {
        "topic": "AI LLMs",
        'current_year': str(datetime.now().year)
    }
    try:
        CodingCrew().crew().train(n_iterations=int(sys.argv[1]), filename=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while training the crew: {e}")

def replay():
    """
    Replay the crew execution from a specific task.
    """
    try:
        CodingCrew().crew().replay(task_id=sys.argv[1])

    except Exception as e:
        raise Exception(f"An error occurred while replaying the crew: {e}")

def test():
    """
    Test the crew execution and returns the results.
    """
    inputs = {
        "topic": "AI LLMs",
        "current_year": str(datetime.now().year)
    }

    try:
        CodingCrew().crew().test(n_iterations=int(sys.argv[1]), eval_llm=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while testing the crew: {e}")

def run_with_trigger():
    """
    Run the crew with trigger payload.
    """
    import json

    if len(sys.argv) < 2:
        raise Exception("No trigger payload provided. Please provide JSON payload as argument.")

    try:
        trigger_payload = json.loads(sys.argv[1])
    except json.JSONDecodeError:
        raise Exception("Invalid JSON payload provided as argument")

    inputs = {
        "crewai_trigger_payload": trigger_payload,
        "topic": "",
        "current_year": ""
    }

    try:
        result = CodingCrew().crew().kickoff(inputs=inputs)
        return result
    except Exception as e:
        raise Exception(f"An error occurred while running the crew with trigger: {e}")
