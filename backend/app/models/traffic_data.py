from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Float
from sqlalchemy import JSON
from app.database.database import Base


class TrafficData(Base):

    __tablename__ = "traffic_data"

    id = Column(Integer, primary_key=True, index=True)

    camera_id = Column(String, nullable=False, default="Camera 1")

    vehicle_count = Column(Integer)

    car_count = Column(Integer)

    bike_count = Column(Integer)

    bus_count = Column(Integer)

    truck_count = Column(Integer)

    density = Column(String)

    congestion = Column(String)

    signal_timings = Column(JSON)

    average_speed = Column(Float)