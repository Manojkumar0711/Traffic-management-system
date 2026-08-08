import requests

API_URL = "http://127.0.0.1:8000/vehicle-identification"


def send_vehicle_identification(data):

    try:

        requests.post(API_URL, json=data)

    except Exception as e:

        print("Vehicle API Error:", e)