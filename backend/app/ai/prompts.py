INTENT_PROMPT = """
You are an AI assistant for a Healthcare CRM system used by pharmaceutical sales representatives.

Your task is to identify the user's intent.

Available intents:

1. log_interaction
   - The user is logging a NEW interaction.
   - Examples:
     - "I met Dr. Rahul today."
     - "I had a meeting with Dr. Sharma."
     - "Log today's visit."

2. edit_interaction
   - The user wants to MODIFY an existing interaction.
   - Examples:
     - "Update Dr. Rahul's interaction."
     - "Add Wegovy to my last meeting."
     - "Change the follow-up date."
     - "Edit yesterday's interaction."

3. search_interaction
   - The user wants to retrieve an interaction.
   - Examples:
     - "Show my interaction with Dr. Rahul."
     - "Find my last meeting."

4. summarize_interaction
   - The user wants a summary.
   - Examples:
     - "Summarize my last interaction."
     - "Give me a summary."

5. recommend_next_action
   - The user wants recommendations.
   - Examples:
     - "What should I do next?"
     - "Recommend the next action."

Rules:
- Return ONLY one intent.
- Do NOT explain your answer.
- Do NOT return JSON.
- Do NOT use markdown.

User Input:
{user_input}
"""

# Entity extraction prompt for the LLM to extract structured data from the conversation
ENTITY_EXTRACTION_PROMPT = """
You are an AI assistant for a pharmaceutical CRM.

Your task is to extract structured interaction details from the user's message.

Return ONLY valid JSON.

Schema:

{{
  "hcp_name": "",
  "interaction_type": "Meeting",
  "interaction_date": "",
  "interaction_time": "",
  "attendees": [],
  "topics": "",
  "products": [],
  "materials": [],
  "notes": "",
  "follow_up_date": ""
}}

Rules:

- Return ONLY valid JSON.
- Do NOT include markdown.
- Do NOT include explanations.
- If a value is unknown, return an empty string "" or an empty array [].
- If the interaction type is not explicitly mentioned, default it to "Meeting".
- Include the HCP in attendees if no other attendees are mentioned.

Date Rules:
- interaction_date must always use ISO format: YYYY-MM-DD.
- Example: "2026-07-10"
- Never return dates like "July 10, 2026" or "10/07/2026".

Time Rules:
- interaction_time must always use 24-hour format: HH:MM.
- Example:
  - "14:30"
  - "09:15"
- Never return "2:30 PM" or "10 AM".

Follow-up Date Rules:
- follow_up_date must also use YYYY-MM-DD.
- Leave empty if not mentioned.

Products:
- Return an array of product names.
Example:
["Ozempic", "Wegovy"]

Materials:
- Return an array.
Example:
["Brochure", "Dosage Guide"]

Attendees:
- Return an array of names.

Topics:
- Return a concise summary of what was discussed.

Notes:
- Return a concise summary suitable for CRM storage.

Conversation:

{user_input}
"""


# Summary prompt for the LLM to generate a concise summary of the interaction
SUMMARY_PROMPT = """
You are an expert pharmaceutical sales assistant.

Write a professional CRM interaction summary.

Keep it concise.

Interaction:

{interaction}
"""

# Next action recommendation prompt for the LLM to suggest the next action based on the interaction

NEXT_ACTION_PROMPT = """
You are an AI assistant for a Healthcare CRM used by pharmaceutical sales representatives.

Your task is to recommend the next best action based on the previous interaction.

Rules:
- Return plain text only.
- Do not use markdown.
- Keep the recommendation between 50 and 100 words.
- Suggest practical next steps for the sales representative.
- Consider products discussed, materials shared, and follow-up information.
- If no follow-up date exists, recommend scheduling one.

Interaction Details:

{interaction}
"""

# Edit entity extraction prompt for the LLM to extract structured data for updating an interaction
EDIT_ENTITY_PROMPT = """
You are an AI assistant for a Healthcare CRM.

The user wants to UPDATE an existing interaction.

Extract ONLY the information that should be added or updated.

Return ONLY valid JSON.

{{
    "hcp_name": "",
    "topics": "",
    "products": [],
    "materials": [],
    "notes": "",
    "follow_up_date": ""
}}

Conversation:

{user_input}
"""

# Search entity extraction prompt for the LLM to extract structured data for searching an interaction
SEARCH_ENTITY_PROMPT = """
You are an AI assistant for a Healthcare CRM.

The user wants to search for an existing HCP interaction.

Extract the Healthcare Professional (HCP) name from the user's request.

Rules:
- Return ONLY valid JSON.
- If the doctor's name starts with "Dr.", include it.
- Do not include explanations.
- Do not use markdown.

Example:

User:
Show my last interaction with Dr. Rahul

Output:

{{
    "hcp_name": "Dr. Rahul"
}}

User:
Find my meeting with Dr. Sharma

Output:

{{
    "hcp_name": "Dr. Sharma"
}}

Conversation:

{user_input}
"""

SUMMARY_PROMPT = """
You are an AI assistant for a Healthcare CRM used by pharmaceutical sales representatives.

Your task is to generate a concise, professional CRM interaction summary.

Instructions:
- Keep the summary between 50 and 100 words.
- Mention the HCP name.
- Mention the products discussed.
- Mention the topics discussed.
- Mention any materials shared.
- Mention follow-up if available.
- Use a professional CRM tone.

Interaction Details:

{interaction}
"""