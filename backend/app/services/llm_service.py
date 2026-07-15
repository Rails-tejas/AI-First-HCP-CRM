import os
import json
import re

from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0,
    api_key=GROQ_API_KEY
)


# --------------------------------------------------
# Generic LLM
# --------------------------------------------------

def ask_llm(prompt: str):

    response = llm.invoke(prompt)

    return response.content


# --------------------------------------------------
# LOG TOOL
# --------------------------------------------------

def extract_interaction(text: str):

    prompt = f"""
You are an AI Healthcare CRM Assistant.

Extract the interaction information.

Return ONLY valid JSON.

Schema:

{{
    "hcp_name":"",
    "interaction_type":"",
    "interaction_date":"",
    "interaction_time":"",
    "topics_discussed":"",
    "materials_shared":"",
    "follow_up":""
}}

Rules

- If interaction date isn't mentioned use today's date.
- If interaction time isn't mentioned use current time.
- Convert natural language dates into YYYY-MM-DD.
- Convert times into HH:MM.

Conversation

{text}
"""

    response = llm.invoke(prompt)

    content = response.content.strip()

    content = re.sub(r"```json|```", "", content).strip()

    try:
        return json.loads(content)

    except Exception:

        return {
            "hcp_name": "",
            "interaction_type": "",
            "interaction_date": "",
            "interaction_time": "",
            "topics_discussed": content,
            "materials_shared": "",
            "follow_up": ""
        }


# --------------------------------------------------
# EDIT TOOL
# --------------------------------------------------

def update_interaction(user_message, current_data):

    prompt = f"""
You are an AI Healthcare CRM Assistant.

Current Interaction

{json.dumps(current_data, indent=2)}

User Request

{user_message}

Update ONLY the requested fields.

Do NOT change any other fields.

Return ONLY JSON.

Schema

{{
    "hcp_name":"",
    "interaction_type":"",
    "interaction_date":"",
    "interaction_time":"",
    "topics_discussed":"",
    "materials_shared":"",
    "follow_up":""
}}
"""

    response = llm.invoke(prompt)

    content = response.content.strip()

    content = re.sub(r"```json|```", "", content).strip()

    try:

        updated = json.loads(content)

        for key in current_data:

            if updated.get(key) in ["", None]:
                updated[key] = current_data[key]

        return updated

    except:

        return current_data


# --------------------------------------------------
# SEARCH TOOL
# --------------------------------------------------

def extract_search_query(user_message):

    prompt = f"""
You are an AI Healthcare CRM Assistant.

Extract ONLY the search keyword.

Examples

Show interactions with Dr Sharma

↓

{{
    "search":"Dr Sharma"
}}

Show diabetes interactions

↓

{{
    "search":"Diabetes"
}}

Return ONLY JSON.

User

{user_message}
"""

    response = llm.invoke(prompt)

    content = response.content.strip()

    content = re.sub(r"```json|```", "", content).strip()

    try:

        return json.loads(content)["search"]

    except:

        return user_message


# --------------------------------------------------
# SUMMARY TOOL
# --------------------------------------------------

def generate_summary(interactions):

    prompt = f"""
You are an expert Healthcare CRM assistant.

Summarize these interactions.

{interactions}

Mention

- Number of interactions
- Main discussion topics
- Materials shared
- Follow-up status

Return professional English.
"""

    response = llm.invoke(prompt)

    return response.content


# --------------------------------------------------
# NEXT ACTION TOOL
# --------------------------------------------------

def generate_next_action(interactions):

    prompt = f"""
You are an experienced Pharmaceutical CRM assistant.

Based on these interaction records

{interactions}

Suggest the next best actions.

Keep the answer under 6 bullet points.
"""

    response = llm.invoke(prompt)

    return response.content