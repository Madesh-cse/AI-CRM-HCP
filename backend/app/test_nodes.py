from app.ai.node import (
    detect_intent_node,
    extract_entities_node,
)

from app.ai.state import CRMState


state: CRMState = {
    "user_input": """
    I met Dr. Rahul today.

    We discussed Ozempic for diabetes treatment.

    I shared a clinical brochure.

    Follow up next Monday.
    """,

    "intent": None,

    "extracted_data": {},

    "selected_tool": None,

    "tool_result": None,

    "response": None,
}


print("INITIAL STATE")
print(state)

print("\n----------------------------\n")

state = detect_intent_node(state)

print("AFTER INTENT DETECTION")
print(state)

print("\n----------------------------\n")

state = extract_entities_node(state)

print("AFTER ENTITY EXTRACTION")
print(state)