from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class VehicleHistoryCreate(BaseModel):

    plate_number: str
    camera_id: str
    vehicle_type: Optional[str] = None
    speed: Optional[float] = None


class VehicleHistoryResponse(BaseModel):

    id: int
    plate_number: str
    camera_id: str
    vehicle_type: Optional[str]
    speed: Optional[float]
    detected_at: datetime

    class Config:
        from_attributes = True