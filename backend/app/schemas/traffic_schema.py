from pydantic import BaseModel

class TrafficDataCreate(BaseModel):
    camera_id: str
    vehicle_count: int
    car_count: int
    bike_count: int
    bus_count: int
    truck_count: int
    density: str
    congestion: str
    signal_timings: dict
    average_speed: float