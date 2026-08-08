import threading

lock = threading.Lock()

latest_frame = None

latest_analytics = {
    "vehicle_count": 0,
    "car_count": 0,
    "bike_count": 0,
    "bus_count": 0,
    "truck_count": 0,
    "density": "",
    "average_speed": 0,
    "congestion": ""
}