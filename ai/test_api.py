import requests

API_URL = "http://127.0.0.1:8000/traffic-data"

traffic_data = {
    "vehicle_count": 20,
    "car_count": 10,
    "bike_count": 5,
    "bus_count": 2,
    "truck_count": 3,
    "density": "Medium",
    "congestion": "No",
    "average_speed": 25.5
}

response = requests.post(API_URL, json=traffic_data)

print(response.status_code)
print(response.text)