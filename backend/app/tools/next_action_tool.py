from sqlalchemy import or_

from app.database import SessionLocal
from app.models import Interaction
from app.services.llm_service import (
    extract_search_query,
    generate_next_action,
)


def next_action_tool(state):

    db = SessionLocal()

    try:

        search_term = extract_search_query(
            state["user_message"]
        )

        interactions = db.query(Interaction).filter(
            or_(
                Interaction.hcp_name.ilike(f"%{search_term}%"),
                Interaction.topics_discussed.ilike(f"%{search_term}%"),
                Interaction.materials_shared.ilike(f"%{search_term}%")
            )
        ).all()

        if not interactions:

            state["response"] = (
                f"No interaction history found for '{search_term}'."
            )

            return state

        interaction_text = ""

        for interaction in interactions:

            interaction_text += (
                f"""
HCP Name: {interaction.hcp_name}
Interaction Type: {interaction.interaction_type}
Date: {interaction.interaction_date}
Topics: {interaction.topics_discussed}
Materials Shared: {interaction.materials_shared}
Follow Up: {interaction.follow_up}

-----------------------------
"""
            )

        recommendation = generate_next_action(
            interaction_text
        )

        state["response"] = recommendation

        return state

    finally:

        db.close()