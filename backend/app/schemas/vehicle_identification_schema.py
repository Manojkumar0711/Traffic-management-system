from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class VehicleIdentificationCreate(BaseModel):

    camera_id: str
    track_id: int
    plate_number: str
    vehicle_type: Optional[str] = None
    speed: Optional[float] = None


class VehicleIdentificationResponse(BaseModel):

    id: int
    camera_id: str
    track_id: int
    plate_number: str
    vehicle_type: Optional[str]
    speed: Optional[float]
    first_seen: datetime
    last_seen: datetime

    class Config:
        from_attributes = True