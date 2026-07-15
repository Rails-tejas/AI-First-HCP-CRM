from datetime import datetime

from app.services.llm_service import extract_interaction


def log_tool(state):

    extracted_data = extract_interaction(
        state["user_message"]
    )

    now = datetime.now()

    # If AI doesn't return a date, use today's date
    if not extracted_data.get("interaction_date"):
        extracted_data["interaction_date"] = now.strftime("%Y-%m-%d")

    # If AI doesn't return a time, use the current time
    if not extracted_data.get("interaction_time"):
        extracted_data["interaction_time"] = now.strftime("%H:%M")

    # If interaction type is missing
    if not extracted_data.get("interaction_type"):
        extracted_data["interaction_type"] = "In-person Visit"

    # Save extracted fields so frontend can auto-fill the form
    state["form_data"] = extracted_data

    # Chat response
    state["response"] = (
        "✅ Interaction logged successfully.\n\n"
        f"HCP Name: {extracted_data.get('hcp_name')}\n"
        f"Type: {extracted_data.get('interaction_type')}\n"
        f"Date: {extracted_data.get('interaction_date')}\n"
        f"Time: {extracted_data.get('interaction_time')}\n"
        f"Topics Discussed: {extracted_data.get('topics_discussed')}\n"
        f"Materials Shared: {extracted_data.get('materials_shared')}\n"
        f"Follow Up: {extracted_data.get('follow_up')}"
    )

    return state