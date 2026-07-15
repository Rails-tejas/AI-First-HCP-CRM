from app.services.llm_service import update_interaction


def edit_tool(state):
    """
    Updates only the requested fields while keeping
    all other form fields unchanged.
    """

    current_data = state.get("form_data", {})

    updated_data = update_interaction(
        state["user_message"],
        current_data
    )

    state["form_data"] = updated_data

    state["response"] = (
        "✅ Interaction updated successfully.\n\n"
        f"HCP Name: {updated_data.get('hcp_name')}\n"
        f"Type: {updated_data.get('interaction_type')}\n"
        f"Date: {updated_data.get('interaction_date')}\n"
        f"Time: {updated_data.get('interaction_time')}\n"
        f"Topics: {updated_data.get('topics_discussed')}\n"
        f"Materials: {updated_data.get('materials_shared')}\n"
        f"Follow Up: {updated_data.get('follow_up')}"
    )

    return state