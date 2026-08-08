from sqlalchemy import Column, Integer, String, Float, DateTime
from datetime import datetime

from app.database.database import Base


class VehicleHistory(Base):

    __tablename__ = "vehicle_history"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    plate_number = Column(
        String,
        nullable=False
    )

    camera_id = Column(
        String,
        nullable=False
    )

    vehicle_type = Column(
        String,
        nullable=True
    )

    speed = Column(
        Float,
        nullable=True
    )

    detected_at = Column(
        DateTime,
        default=datetime.utcnow
    )