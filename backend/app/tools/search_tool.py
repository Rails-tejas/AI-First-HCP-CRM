from sqlalchemy import or_

from app.database import SessionLocal
from app.models import Interaction
from app.services.llm_service import extract_search_query


def search_tool(state):

    db = SessionLocal()

    try:

        # Ask the LLM what the user wants to search
        search_term = extract_search_query(
            state["user_message"]
        )

        interactions = db.query(Interaction).filter(
            or_(
                Interaction.hcp_name.ilike(f"%{search_term}%"),
                Interaction.topics_discussed.ilike(f"%{search_term}%"),
                Interaction.materials_shared.ilike(f"%{search_term}%"),
                Interaction.interaction_type.ilike(f"%{search_term}%")
            )
        ).all()

        if not interactions:

            state["response"] = (
                f"No interactions found for '{search_term}'."
            )

            return state

        result = f"Found {len(interactions)} interaction(s).\n\n"

        for i, interaction in enumerate(interactions, start=1):

            result += (
                f"Interaction {i}\n"
                f"-------------------------\n"
                f"HCP Name: {interaction.hcp_name}\n"
                f"Type: {interaction.interaction_type}\n"
                f"Date: {interaction.interaction_date}\n"
                f"Time: {interaction.interaction_time}\n"
                f"Topics: {interaction.topics_discussed}\n"
                f"Materials: {interaction.materials_shared}\n"
                f"Follow Up: {interaction.follow_up}\n\n"
            )

        state["response"] = result

        return state

    finally:

        db.close()