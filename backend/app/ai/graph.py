from sqlalchemy.orm import Session
from langgraph.graph import StateGraph, START, END

from app.ai.state import CRMState
from app.ai.node import (
    detect_intent_node,
    extract_entities_node,
    tool_selection_node,
    create_execute_tool_node,
)


def build_graph(db: Session):

    builder = StateGraph(CRMState)

    builder.add_node("detect_intent", detect_intent_node)
    builder.add_node("extract_entities", extract_entities_node)
    builder.add_node("tool_selection", tool_selection_node)

    # Pass db into execute node
    builder.add_node(
        "execute_tool",
        create_execute_tool_node(db)
    )

    builder.add_edge(START, "detect_intent")
    builder.add_edge("detect_intent", "extract_entities")
    builder.add_edge("extract_entities", "tool_selection")
    builder.add_edge("tool_selection", "execute_tool")
    builder.add_edge("execute_tool", END)

    return builder.compile()