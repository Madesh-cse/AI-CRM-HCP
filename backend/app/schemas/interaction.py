from datetime import date, time, datetime
from typing import List, Optional

from pydantic import BaseModel


class InteractionCreate(BaseModel):
    hcp_name: str
    interaction_type: str
    interaction_date: Optional[date] = None
    interaction_time: Optional[time] = None
    attendees: List[str] = []
    topics: str
    products: List[str] = []
    materials: List[str] = []
    notes: str
    follow_up_date: Optional[date] = None


class InteractionUpdate(BaseModel):
    hcp_name: Optional[str] = None
    interaction_type: Optional[str] = None
    interaction_date: Optional[date] = None
    interaction_time: Optional[time] = None
    attendees: Optional[List[str]] = None
    topics: Optional[str] = None
    products: Optional[List[str]] = None
    materials: Optional[List[str]] = None
    notes: Optional[str] = None
    follow_up_date: Optional[date] = None
    ai_summary: Optional[str] = None


class InteractionResponse(BaseModel):
    id: int
    hcp_name: str
    interaction_type: str
    interaction_date: date
    interaction_time: time
    attendees: str
    topics: str
    products: str
    materials: str
    notes: str
    follow_up_date: Optional[date]
    ai_summary: Optional[str]
    created_at: datetime
    
    class Config:
        from_attributes = True