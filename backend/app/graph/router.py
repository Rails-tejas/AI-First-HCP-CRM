from app.services.llm_service import ask_llm


def detect_intent(state):
    """
    Detects the user's intent using the LLM.

    Possible intents:
    - LOG
    - EDIT
    - SEARCH
    - SUMMARY
    - NEXT_ACTION
    """

    prompt = f"""
You are an AI Healthcare CRM assistant.

Classify the user's request into ONLY ONE of these intents:

LOG
EDIT
SEARCH
SUMMARY
NEXT_ACTION

Rules:

- LOG:
  User wants to create or record a new interaction.

Examples:
- Log interaction
- Add interaction
- Record meeting
- Save today's visit

-------------------------

- EDIT:
  User wants to modify an existing interaction or form.

Examples:
- Change interaction type
- Update topics
- Edit follow up
- Modify doctor's name
- Replace materials shared

-------------------------

- SEARCH:
  User wants to find previous interactions.

Examples:
- Search Dr Sharma
- Find interaction
- Show previous meetings

-------------------------

- SUMMARY:
  User wants a summary.

Examples:
- Summarize interactions
- Give summary

-------------------------

- NEXT_ACTION:
  User asks for recommendations.

Examples:
- What should I do next?
- Recommend next action

Return ONLY one word.

User Message:

{state["user_message"]}
"""

    intent = ask_llm(prompt).strip().upper()

    valid = {
        "LOG",
        "EDIT",
        "SEARCH",
        "SUMMARY",
        "NEXT_ACTION",
    }

    if intent not in valid:
        intent = "NEXT_ACTION"

    state["intent"] = intent

    return state