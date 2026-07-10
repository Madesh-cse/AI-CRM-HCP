import json

from langchain_core.messages import HumanMessage

from app.ai.state import CRMState
from app.ai.prompts import (
    INTENT_PROMPT,
    ENTITY_EXTRACTION_PROMPT,
    EDIT_ENTITY_PROMPT,
    SEARCH_ENTITY_PROMPT,
    
)
from sqlalchemy.orm import Session

from app.ai.tools import log_interaction_tool

from app.services.groq_service import llm

from app.ai.tools import (
    log_interaction_tool,
    edit_interaction_tool,
    search_interaction_tool,
    summarize_interaction_tool,
    recommend_next_action_tool,
)


def detect_intent_node(state: CRMState) -> CRMState:
    """
    Detect the user's intent using the LLM.
    """

    prompt = INTENT_PROMPT.format(
        user_input=state["user_input"]
    )

    response = llm.invoke(
        [HumanMessage(content=prompt)]
    )

    state["intent"] = response.content.strip().lower()

    return state


def extract_entities_node(state: CRMState) -> CRMState:
    """
    Extract structured information from the user's message.
    Uses different prompts depending on the detected intent.
    """

    # Choose prompt based on intent
    if state["intent"] == "edit_interaction":

        prompt = EDIT_ENTITY_PROMPT.format(
            user_input=state["user_input"]
        )
    elif state["intent"] in ["search_interaction", "summarize_interaction", "recommend_next_action"]:
        prompt = SEARCH_ENTITY_PROMPT.format(
            user_input=state["user_input"]
        )

    else:

        prompt = ENTITY_EXTRACTION_PROMPT.format(
            user_input=state["user_input"]
        )

    response = llm.invoke(
        [HumanMessage(content=prompt)]
    )

    content = response.content.strip()

    # Remove markdown code blocks if returned by the LLM
    if content.startswith("```json"):
        content = (
            content
            .replace("```json", "")
            .replace("```", "")
            .strip()
        )

    try:

        extracted = json.loads(content)

    except json.JSONDecodeError:

        extracted = {}

    state["extracted_data"] = extracted

    return state


def tool_selection_node(state: CRMState) -> CRMState:
    """
    Select the tool based on the detected intent.
    """

    tool_mapping = {
        "log_interaction": "log_interaction",
        "edit_interaction": "edit_interaction",
        "search_interaction": "search_interaction",
        "summarize_interaction": "summarize_interaction",
        "recommend_next_action": "recommend_next_action",
    }

    state["selected_tool"] = tool_mapping.get(
        state["intent"],
    )

    return state


def create_execute_tool_node(db: Session):
    """
    Creates an execute tool node with access to the database session.
    """

    def execute_tool_node(state: CRMState) -> CRMState:
        tool = state.get("selected_tool")

        if tool == "log_interaction":
            result = log_interaction_tool(
                db=db,
                extracted_data=state["extracted_data"],
            )
            # Automatically generate AI summary & recommendation
            if result.get("status") == "success":
                hcp_name = state["extracted_data"].get("hcp_name")
                if hcp_name:
                    summary_result = summarize_interaction_tool(
                        db=db,
                        extracted_data={"hcp_name": hcp_name},
                    )
                    recommendation_result = recommend_next_action_tool(
                        db=db,
                        extracted_data={"hcp_name": hcp_name},
                    )

                    result["summary"] = summary_result.get("summary", "")
                    result["recommendation"] = recommendation_result.get(
                        "recommendation", ""
                    )

            state["tool_result"] = result
            state["response"] = result.get("message", "")

        elif tool == "edit_interaction":
            result = edit_interaction_tool(
                db=db,
                extracted_data=state["extracted_data"],
            )
            state["tool_result"] = result
            state["response"] = result.get("message", "")

        elif tool == "search_interaction":
            result = search_interaction_tool(
                db=db,
                extracted_data=state["extracted_data"],
            )
            state["tool_result"] = result
            state["response"] = result.get("message", "")

        elif tool == "summarize_interaction":
            result = summarize_interaction_tool(
                db=db,
                extracted_data=state["extracted_data"],
            )
            state["tool_result"] = result
            state["response"] = result.get("message", "")

        elif tool == "recommend_next_action":
            result = recommend_next_action_tool(
                db=db,
                extracted_data=state["extracted_data"],
            )
            state["tool_result"] = result
            state["response"] = result.get("recommendation", result.get("message", ""))

        else:
            state["tool_result"] = {
                "status": "error",
                "message": "Tool not implemented."
            }
            state["response"] = state["tool_result"]["message"]

        return state

    return execute_tool_node

