from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class AlertCreate(BaseModel):

    camera_id: str
    alert_type: str
    message: str
    vehicle_id: Optional[int] = None
    speed: Optional[float] = None


class AlertResponse(BaseModel):

    camera_id: str
    id: int
    alert_type: str
    message: str
    vehicle_id: Optional[int] = None
    speed: Optional[float] = None

    
    created_at: datetime

    class Config:
        from_attributes = True