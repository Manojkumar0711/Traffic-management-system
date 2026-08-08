from services.api_service import send_traffic_data

traffic_data = {
    "vehicle_count": 15,
    "car_count": 9,
    "bike_count": 3,
    "bus_count": 2,
    "truck_count": 1,
    "density": "Low",
    "congestion": "No",
    "average_speed": 35.2
}

send_traffic_data(traffic_data)