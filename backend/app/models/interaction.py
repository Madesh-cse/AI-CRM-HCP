from sqlalchemy import Column, Integer, String, Date, Text, Time,  DateTime, ForeignKey
from sqlalchemy.sql import func
from app.database import Base

class Interaction(Base):
    __tablename__ = "interactions"

    id = Column(Integer, primary_key=True, index=True)
    hcp_name = Column(String(255), nullable=False)
    interaction_type = Column(String(100), nullable=False)
    interaction_date = Column(Date, nullable=False)
    interaction_time = Column(Time, nullable=False)
    attendees = Column(Text)
    topics = Column(Text)
    products = Column(Text)
    materials = Column(Text)
    notes = Column(Text)
    follow_up_date = Column(Date)
    ai_summary = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())