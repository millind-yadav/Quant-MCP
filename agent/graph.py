from langgraph.graph import StateGraph
from typing import TypedDict

class AgentState(TypedDict):
    input: str
    output: str

def process_query(state: AgentState):
    """Placeholder node for LangGraph."""
    # TODO(week-2): wire up real tool calls
    return {"output": f"Processed: {state['input']}"}

def build_graph() -> StateGraph:
    workflow = StateGraph(AgentState)
    workflow.add_node("process", process_query)
    workflow.set_entry_point("process")
    workflow.set_finish_point("process")
    return workflow.compile()
