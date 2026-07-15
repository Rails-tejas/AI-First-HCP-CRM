from sqlalchemy import or_

from app.database import SessionLocal
from app.models import Interaction
from app.services.llm_service import (
    extract_search_query,
    generate_summary,
)


def summary_tool(state):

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
                f"No interactions found for '{search_term}'."
            )

            return state

        interaction_text = ""

        for interaction in interactions:

            interaction_text += (
                f"""
HCP Name: {interaction.hcp_name}
Interaction Type: {interaction.interaction_type}
Date: {interaction.interaction_date}
Time: {interaction.interaction_time}
Topics: {interaction.topics_discussed}
Materials: {interaction.materials_shared}
Follow Up: {interaction.follow_up}

------------------------------------
"""
            )

        summary = generate_summary(
            interaction_text
        )

        state["response"] = summary

        return state

    finally:

        db.close()