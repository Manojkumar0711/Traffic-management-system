from fastapi import UploadFile, File
import numpy as np
import cv2
from app.frame_buffer import set_frame
from app.schemas.alert_schema import AlertCreate, AlertResponse
from app.video_stream import video_stream
from app.websocket_routes import router as websocket_router
from fastapi.responses import FileResponse
import os
from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware
from app.database.database import Base, engine, get_db
from app.models.traffic_data import TrafficData
from app.schemas.traffic_schema import TrafficDataCreate
from app.crud import (
    create_traffic_data,
    get_latest_traffic_data,
    create_alert,
    get_alerts,
    clear_alerts,
    
)
from app.models.alert import Alert
from app.schemas.vehicle_identification_schema import (
    VehicleIdentificationCreate,
    VehicleIdentificationResponse
)

from app.crud import (
    save_vehicle_identification,
    get_vehicle_by_plate
)

from app.schemas.vehicle_history_schema import (
    VehicleHistoryCreate,
    VehicleHistoryResponse
)

from app.crud import (
    save_vehicle_history,
    get_vehicle_history
)

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Traffic Intelligence System")

app.include_router(websocket_router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "Backend Running"}


@app.post("/traffic-data")
def add_traffic_data(
    data: TrafficDataCreate,
    db: Session = Depends(get_db)
):

    return create_traffic_data(db, data)

@app.get("/traffic-data/latest/{camera_id}")
def latest_traffic_data(

    camera_id: str,

    db: Session = Depends(get_db)

):

    data = get_latest_traffic_data(

        db,

        camera_id

    )

    if data is None:

        return {

            "message": "No traffic data found"

        }

    return data



@app.post("/alerts", response_model=AlertResponse)
def add_alert(
    data: AlertCreate,
    db: Session = Depends(get_db)
):

    return create_alert(db, data)

@app.get("/alerts/{camera_id}", response_model=list[AlertResponse])
def alert_history(

    camera_id: str,

    db: Session = Depends(get_db)

):

    return get_alerts(db, camera_id)

@app.get("/video-feed/{camera_id}")
def video_feed(camera_id: str):

    print("Requested camera:", camera_id)

    return video_stream(camera_id)


@app.post("/upload-frame/{camera_id}")
async def upload_frame(

    camera_id: str,

    file: UploadFile = File(...)

):

    print(f"Frame received from {camera_id}")

    image_bytes = await file.read()

    np_array = np.frombuffer(image_bytes, np.uint8)

    frame = cv2.imdecode(np_array, cv2.IMREAD_COLOR)

    if frame is None:

        print("Invalid frame")

        return {"status": "Invalid Frame"}

    print(frame.shape)

    set_frame(camera_id, frame)

    return {"status": "Frame Updated"}

@app.delete("/alerts")
def delete_alerts(
    db: Session = Depends(get_db)
):

    clear_alerts(db)

    return {
        "message": "Alert history cleared"
    }


@app.post(
    "/vehicle-identification",
    response_model=VehicleIdentificationResponse
)
def add_vehicle_identification(
    data: VehicleIdentificationCreate,
    db: Session = Depends(get_db)
):

    return save_vehicle_identification(
        db,
        data
    )


@app.get(
    "/vehicle-identification/{plate_number}",
    response_model=VehicleIdentificationResponse
)
def search_vehicle(
    plate_number: str,
    db: Session = Depends(get_db)
):

    vehicle = get_vehicle_by_plate(
        db,
        plate_number
    )

    if vehicle is None:

        return {

            "message": "Vehicle Not Found"

        }

    return vehicle


@app.post(
    "/vehicle-history",
    response_model=VehicleHistoryResponse
)
def add_vehicle_history(
    data: VehicleHistoryCreate,
    db: Session = Depends(get_db)
):

    return save_vehicle_history(
        db,
        data
    )


@app.get(
    "/vehicle-history/{plate_number}",
    response_model=list[VehicleHistoryResponse]
)
def vehicle_history(
    plate_number: str,
    db: Session = Depends(get_db)
):

    return get_vehicle_history(
        db,
        plate_number
    )
