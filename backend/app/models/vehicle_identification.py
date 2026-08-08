from sqlalchemy import Column, Integer, String, Float, DateTime
from datetime import datetime

from app.database.database import Base


class VehicleIdentification(Base):

    __tablename__ = "vehicle_identification"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    camera_id = Column(
        String,
        nullable=False
    )

    track_id = Column(
        Integer,
        nullable=False
    )

    plate_number = Column(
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

    first_seen = Column(
        DateTime,
        default=datetime.utcnow
    )

    last_seen = Column(
        DateTime,
        default=datetime.utcnow
    )