from app.ai.graph import graph

initial_state = {
    "user_input": """
    I met Dr. Rahul today.

    We discussed Ozempic.

    I shared a clinical brochure.

    Follow up next Monday.
    """,

    "intent": None,
    "extracted_data": {},
    "selected_tool": None,
    "tool_result": None,
    "response": None,
}

result = graph.invoke(initial_state)

print(result)