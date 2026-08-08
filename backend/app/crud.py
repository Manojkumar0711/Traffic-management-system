from sqlalchemy.orm import Session
from app.models.traffic_data import TrafficData
from app.models.alert import Alert
from app.models.vehicle_identification import VehicleIdentification
from datetime import datetime
from app.models.vehicle_history import VehicleHistory


def create_traffic_data(db: Session, data):

    traffic = TrafficData(
        camera_id=data.camera_id,
        vehicle_count=data.vehicle_count,
        car_count=data.car_count,
        bike_count=data.bike_count,
        bus_count=data.bus_count,
        truck_count=data.truck_count,
        density=data.density,
        congestion=data.congestion,
        signal_timings=data.signal_timings,
        average_speed=data.average_speed
    )

    db.add(traffic)
    db.commit()
    db.refresh(traffic)

    return traffic


def get_latest_traffic_data(db: Session, camera_id: str):

    return (

        db.query(TrafficData)

        .filter(TrafficData.camera_id == camera_id)

        .order_by(TrafficData.id.desc())

        .first()

    )


def create_alert(db: Session, data):

    alert = Alert(
        camera_id=data.camera_id,
        alert_type=data.alert_type,
        message=data.message,
        vehicle_id=data.vehicle_id,
        speed=data.speed,

    )

    db.add(alert)
    db.commit()
    db.refresh(alert)

    return alert


def get_alerts(db: Session, camera_id: str):

    return (
        db.query(Alert)
        .filter(Alert.camera_id == camera_id)
        .order_by(Alert.id.desc())
        .limit(20)
        .all()
    )

def clear_alerts(db: Session):

    db.query(Alert).delete()

    db.commit()

def save_vehicle_identification(db: Session, data):

    vehicle = (

        db.query(VehicleIdentification)

        .filter(
            VehicleIdentification.plate_number == data.plate_number
        )

        .first()

    )

    if vehicle:

        vehicle.camera_id = data.camera_id
        vehicle.track_id = data.track_id
        vehicle.speed = data.speed
        vehicle.vehicle_type = data.vehicle_type
        vehicle.last_seen = datetime.utcnow()

        db.commit()
        db.refresh(vehicle)

        return vehicle

    vehicle = VehicleIdentification(

        camera_id=data.camera_id,
        track_id=data.track_id,
        plate_number=data.plate_number,
        vehicle_type=data.vehicle_type,
        speed=data.speed

    )

    db.add(vehicle)
    db.commit()
    db.refresh(vehicle)

    return vehicle

def get_vehicle_by_plate(
    db: Session,
    plate_number: str
):

    return (

        db.query(VehicleIdentification)

        .filter(
            VehicleIdentification.plate_number == plate_number
        )

        .first()

    )

def save_vehicle_history(db: Session, data):

    history = VehicleHistory(

        plate_number=data.plate_number,

        camera_id=data.camera_id,

        vehicle_type=data.vehicle_type,

        speed=data.speed

    )

    db.add(history)

    db.commit()

    db.refresh(history)

    return history


def get_vehicle_history(
    db: Session,
    plate_number: str
):

    return (

        db.query(VehicleHistory)

        .filter(
            VehicleHistory.plate_number == plate_number
        )

        .order_by(
            VehicleHistory.detected_at.asc()
        )

        .all()

    )