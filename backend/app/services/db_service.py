from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models import Interaction


def save_interaction(data):

    db: Session = SessionLocal()

    interaction = Interaction(
        hcp_name=data["hcp_name"],
        interaction_type=data["interaction_type"],
        interaction_date=None,
        interaction_time=None,
        topics_discussed=data["topics_discussed"],
        materials_shared=data["materials_shared"],
        follow_up=data["follow_up"],
    )

    db.add(interaction)

    db.commit()

    db.refresh(interaction)

    db.close()

    return interaction.id