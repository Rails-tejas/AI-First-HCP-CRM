from sqlalchemy import Column, Integer, String, Text, Date, Time

from app.database import Base


class Interaction(Base):
    __tablename__ = "interactions"

    id = Column(Integer, primary_key=True, index=True)

    hcp_name = Column(String(200), nullable=False)

    interaction_type = Column(String(100))

    interaction_date = Column(Date)

    interaction_time = Column(Time)

    topics_discussed = Column(Text)

    materials_shared = Column(Text)

    follow_up = Column(String(200))