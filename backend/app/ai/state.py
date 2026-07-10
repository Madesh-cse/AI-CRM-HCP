from typing import TypedDict, Optional


class CRMState(TypedDict):
    user_input: str
    intent: Optional[str]
    extracted_data: dict
    selected_tool: Optional[str]
    tool_result: Optional[dict]
    response: Optional[str]
