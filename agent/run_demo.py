import asyncio
import os
import sys
from agent.graph import build_graph

async def main():
    if not os.environ.get("ANTHROPIC_API_KEY"):
        print("Note: ANTHROPIC_API_KEY environment variable is not set.")
        print("Set it to run the LangGraph demo against a real LLM.")
        print("Exiting demo gracefully.")
        sys.exit(0)

    print("Running demo agent...")
    graph = build_graph()
    state = {"input": "What is the price of AAPL?", "output": ""}
    # The current graph is synchronous, but we handle standard invocation.
    result = graph.invoke(state)
    print(f"Result: {result}")
    print("Agent run complete.")

if __name__ == "__main__":
    asyncio.run(main())
