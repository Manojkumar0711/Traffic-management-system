import cv2
from concurrent.futures import ThreadPoolExecutor
import time
import asyncio
import threading
from datetime import datetime
from ocr.plate_manager import PlateManager
from ocr.plate_reader import PlateReader
from vehicle.vehicle_manager import VehicleManager
from streaming.websocket_client import WebSocketClient
from services.alert_service import send_alert
from analytics.alert_generator import AlertGenerator
from analytics.wrong_way import WrongWayDetector
from analytics.stopped_vehicle import StoppedVehicleDetector
from analytics.congestion import CongestionAnalyzer
from analytics.counting import VehicleCounter
from analytics.classwise import ClasswiseCounter
from analytics.density import DensityAnalyzer
from analytics.speed import SpeedEstimator
from decision.signal_optimizer import SignalOptimizer
from services.frame_upload import upload_frame
from detection.plate_detector import PlateDetector
from ocr.plate_manager import PlateManager
from detection.detector import VehicleDetector


from tracking.tracker import Tracker
from api.vehicle_identification_client import send_vehicle_identification
from api.vehicle_history_client import (
    send_vehicle_history
)
from visualization.visualizer import TrafficVisualizer

executor = ThreadPoolExecutor(max_workers=8)    
def process_camera(

    camera_id,

    video_path

):

    # --------------------------------
    # Initialize AI Modules
    # --------------------------------

    detector = VehicleDetector()
    tracker = Tracker()

    plate_detector = PlateDetector()
    plate_manager = PlateManager()
    vehicle_manager = VehicleManager()
    plate_reader = PlateReader()

    counter = VehicleCounter()
    class_counter = ClasswiseCounter()

    density_analyzer = DensityAnalyzer()
    speed_estimator = SpeedEstimator()

    congestion_analyzer = CongestionAnalyzer()

    stopped_detector = StoppedVehicleDetector()

    signal_optimizer = SignalOptimizer()

    wrong_way_detector = WrongWayDetector()

    alert_generator = AlertGenerator()

    visualizer = TrafficVisualizer()

    # --------------------------------
    # WebSocket Client
    # --------------------------------

    ws_client = WebSocketClient()

    # --------------------------------
    # Open Video
    # --------------------------------

    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():

        print("❌ Unable to open video")

        return

    last_api_time = time.time()

    last_frame_upload = time.time()

    


    previous_alerts = set()
    # --------------------------------
    # Main Processing Loop
    # --------------------------------

    while True:

        ret, frame = cap.read()

        

        if not ret:

            print("Video Finished")

            break

        
        frame = cv2.resize(frame, (1280, 720))


        

        # --------------------------------
        # Detection
        # --------------------------------

        results = detector.detect(frame)
        

        # --------------------------------
        # Tracking
        # --------------------------------

        boxes, ids, classes = tracker.extract_tracks(
            results
        )

        # --------------------------------
        # Vehicle Counting
        # --------------------------------

        vehicle_count = counter.update(
            boxes,
            ids,
            classes
        )

        # --------------------------------
        # Class-wise Counting
        # --------------------------------

        class_counts = class_counter.update(
            classes
        )

        # --------------------------------
        # Density Analysis
        # --------------------------------

        density = density_analyzer.update(
            classes
        )

        # --------------------------------
        # Speed Estimation
        # --------------------------------

        speeds = speed_estimator.update(
            boxes,
            ids
        )

        average_speed = (
            speed_estimator.get_average_speed()
        )

        # --------------------------------
        # Congestion Analysis
        # --------------------------------

        congestion = congestion_analyzer.update(
            vehicle_count,
            density,
            average_speed
        )

        signal_timings = signal_optimizer.optimize(

            vehicle_count,

            density,

            congestion

        )




        # --------------------------------
        # Stopped Vehicle Detection
        # --------------------------------

        stopped_vehicles = stopped_detector.update(
            boxes,
            ids
        )

        # --------------------------------
        # Wrong-Way Detection
        # --------------------------------

        wrong_way_vehicles = wrong_way_detector.update(
            boxes,
            ids
        )

        # --------------------------------
        # Generate Alerts
        # --------------------------------

        alerts = alert_generator.generate_alerts(
            congestion,
            density,
            stopped_vehicles,
            speeds,
            ids,
            wrong_way_vehicles
        )

        current_alerts = set(alerts)

        new_alerts = current_alerts - previous_alerts


        for alert_message in new_alerts:

            alert_type = "GENERAL"
            vehicle_id = None
            speed = None


            if "Overspeed" in alert_message:

                alert_type = "OVERSPEED"


            elif "Stopped" in alert_message:

                alert_type = "STOPPED"


            elif "Wrong Way" in alert_message:

                alert_type = "WRONG_WAY"


            elif "Congestion" in alert_message:

                alert_type = "CONGESTION"


            elif "Density" in alert_message:

                alert_type = "HIGH_DENSITY"


            alert_data = {

                "camera_id": camera_id,

                "alert_type": alert_type,

                "message": alert_message,

                "vehicle_id": vehicle_id,

                "speed": speed

                
            }


            executor.submit(    
                send_alert,
                alert_data
            )


        previous_alerts = current_alerts

        # --------------------------------
        # Draw YOLO Detections
        # --------------------------------

        # YOLO detections
        annotated_frame = results[0].plot()


    
        # --------------------------------
        # Counting Line
        # --------------------------------

        cv2.line(
            annotated_frame,
            (0, counter.get_line_y()),
            (
                annotated_frame.shape[1],
                counter.get_line_y()
            ),
            (0, 255, 0),
            2
        )

        # --------------------------------
        # Vehicle Count
        # --------------------------------

        cv2.putText(
            annotated_frame,
            f"Vehicle Count : {vehicle_count}",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 0),
            2
        )

        # --------------------------------
        # Class-wise Counts
        # --------------------------------

        y = 80

        for vehicle, count in class_counts.items():

            cv2.putText(
                annotated_frame,
                f"{vehicle}: {count}",
                (20, y),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (255, 255, 0),
                2
            )

            y += 30

        # --------------------------------
        # Density
        # --------------------------------

        cv2.putText(
            annotated_frame,
            f"Density : {density}",
            (20, y + 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 0, 255),
            2
        )

        # --------------------------------
        # Average Speed
        # --------------------------------

        cv2.putText(
            annotated_frame,
            f"Average Speed : {average_speed:.1f} km/h",
            (20, y + 50),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (255, 0, 255),
            2
        )

        # --------------------------------
        # Congestion
        # --------------------------------

        cv2.putText(
            annotated_frame,
            f"Congestion : {congestion}",
            (20, y + 90),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 165, 255),
            2
        )

        # --------------------------------
        # Vehicle-specific Information
        # --------------------------------

        if ids is not None:

            for box, track_id, cls in zip(
                boxes,
                ids,
                classes
            ):

                track_id = int(track_id)

                x1, y1, x2, y2 = map(
                    int,
                    box
                )

                # -----------------------------
                # Crop Vehicle
                # -----------------------------
                vehicle_crop = frame[y1:y2, x1:x2]

                # If we already know this vehicle's plate,
                # don't run plate detection again.
                if plate_manager.has_plate(track_id):

                    plate_text = plate_manager.get_plate(track_id)

                    cv2.putText(
                        annotated_frame,
                        plate_text,
                        (x1, y1 - 35),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.7,
                        (0, 255, 255),
                        2
                    )

                elif not plate_manager.has_plate(track_id) and vehicle_crop.size != 0:
                    plate_results = plate_detector.detect(vehicle_crop)
                    
                    for result in plate_results:
                    
                        for plate_box in result.boxes:
                    
                            px1, py1, px2, py2 = map(
                                int,
                                plate_box.xyxy[0]
                            )
                    
                            # Convert plate coordinates back to original frame
                            px1 += x1
                            py1 += y1
                            px2 += x1
                            py2 += y1
                    
                            cv2.rectangle(
                                annotated_frame,
                                (px1, py1),
                                (px2, py2),
                                (255, 0, 255),
                                2
                            )
                    
                            # Crop the detected plate
                            plate_crop = frame[py1:py2, px1:px2]
                    
                            if plate_crop.size != 0:
                    
                                plate_text = plate_reader.read(plate_crop)

                                if plate_text:

                                    cv2.imwrite(

                                        f"output/plates/{plate_text}.jpg",

                                        plate_crop

                                    )
                    
                                if (
                                    plate_text is not None
                                    and not plate_manager.has_plate(track_id)
                                ):

                                        # Save plate for this track
                                        plate_manager.save_plate(
                                            track_id,
                                            plate_text
                                        )

                                        speed = speeds.get(track_id, 0)

                                        vehicle_class = results[0].names[int(cls)]

                                        vehicle_data = {

                                            "camera_id": camera_id,

                                            "track_id": track_id,

                                            "plate_number": plate_text,

                                            "vehicle_type": vehicle_class,

                                            "speed": float(speed)

                                        }

                                        # Update only if camera changed or enough time has passed
                                        if vehicle_manager.should_update(

                                            plate_number=plate_text,

                                            camera_id=camera_id,

                                            speed=float(speed),

                                            vehicle_type=vehicle_class

                                        ):

                                            executor.submit(
                                                send_vehicle_identification,
                                                vehicle_data
                                            )

                                            history_data = {

                                                "plate_number": plate_text,

                                                "camera_id": camera_id,

                                                "vehicle_type": vehicle_class,

                                                "speed": float(speed)

                                            }

                                            executor.submit(
                                                send_vehicle_history,
                                                history_data
                                            )

                                        # Draw plate text
                                        cv2.putText(

                                            annotated_frame,

                                            plate_text,

                                            (x1, y1 - 35),

                                            cv2.FONT_HERSHEY_SIMPLEX,

                                            0.7,

                                            (0, 255, 255),

                                            2

                                        )

                                        cv2.putText(

                                            annotated_frame,

                                            plate_text,

                                            (px1, py1 - 10),

                                            cv2.FONT_HERSHEY_SIMPLEX,

                                            0.6,

                                            (0, 255, 0),

                                            2

                                        )

                       

                            

                # --------------------------------
                # Speed Label
                # --------------------------------

                if track_id in speeds:

                    cv2.putText(
                        annotated_frame,
                        f"{speeds[track_id]:.1f} km/h",
                        (x1, y1 - 10),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.5,
                        (0, 255, 255),
                        2
                    )

                # --------------------------------
                # Stopped Vehicle
                # --------------------------------

                # if track_id in stopped_vehicles:

                #     cv2.putText(
                #         annotated_frame,
                #         "STOPPED",
                #         (x1, y2 + 20),
                #         cv2.FONT_HERSHEY_SIMPLEX,
                #         0.7,
                #         (0, 0, 255),
                #         2
                #     )

                # # --------------------------------
                # # Wrong-Way Vehicle
                # # --------------------------------

                # if track_id in wrong_way_vehicles:

                #     cv2.putText(
                #         annotated_frame,
                #         "WRONG WAY",
                #         (x1, y2 + 45),
                #         cv2.FONT_HERSHEY_SIMPLEX,
                #         0.7,
                #         (0, 0, 255),
                #         2
                #     )

        # --------------------------------
        # Current Time
        # --------------------------------

        current_time = time.time()

        

        # --------------------------------
        # Upload Video - 15 FPS
        # --------------------------------

        if current_time - last_frame_upload >= 1 /15:

            executor.submit(
                upload_frame,
                camera_id,
                annotated_frame.copy()
            )

          

            traffic_data = {

                "camera_id": camera_id,

                "vehicle_count": vehicle_count,

                "car_count": class_counts.get(
                    "Car",
                    0
                ),

                "bike_count": class_counts.get(
                    "Bike",
                    0
                ),

                "bus_count": class_counts.get(
                    "Bus",
                    0
                ),

                "truck_count": class_counts.get(
                    "Truck",
                    0
                ),

                "density": density,

                "average_speed": average_speed,

                "congestion": congestion,

                "signal_timings": signal_timings,

                "alerts": alerts

                
            }

            ws_client.send(traffic_data)

            last_frame_upload = current_time

    # --------------------------------
    # Cleanup
    # --------------------------------

    cap.release()

   # cv2.destroyAllWindows()

CAMERAS = [

        ("Camera 1", "../videos/traffic7.mp4"),

        ("Camera 2", "../videos/traffic7.mp4"),

        ("Camera 3", "../videos/traffic7.mp4"),

        ("Camera 4", "../videos/traffic7.mp4")

]


if __name__ == "__main__":

    threads = []

    for camera_id, video_path in CAMERAS:

        thread = threading.Thread(

            target=process_camera,

            args=(camera_id, video_path),

            daemon=True

        )

        thread.start()

        threads.append(thread)

    for thread in threads:

        thread.join()