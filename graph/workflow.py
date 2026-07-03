from langgraph.graph import StateGraph, END

from models.state import AgentState
from agents.planner import planner_node
from agents.analyzer import analyzer_node


workflow = StateGraph(AgentState)

workflow.add_node("planner", planner_node)
workflow.add_node("analyzer", analyzer_node)

workflow.set_entry_point("planner")

workflow.add_edge("planner", "analyzer")
workflow.add_edge("analyzer", END)

graph = workflow.compile()