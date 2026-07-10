from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.schemas.ai_chat import ChatRequest, ChatResponse
from app.ai.graph import build_graph
from app.database import get_db


router = APIRouter(
    prefix="/ai",
    tags=["AI Assistant"]
)


@router.post(
    "/chat",
    response_model=ChatResponse
)
def ai_chat(
    request: ChatRequest,
    db: Session = Depends(get_db),
):

    graph = build_graph(db)

    initial_state = {
        "user_input": request.message,
        "intent": None,
        "extracted_data": {},
        "selected_tool": None,
        "tool_result": None,
        "response": "",
    }

    result = graph.invoke(initial_state)

    return {
        "intent": result["intent"],
        "extracted_data": result["extracted_data"],
        "tool_result": result["tool_result"],
        "response": result.get("response", ""),
    }