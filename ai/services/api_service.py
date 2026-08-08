import requests

API_URL = "http://127.0.0.1:8000/traffic-data"


def send_traffic_data(data):

    try:

        requests.post(API_URL, json=data)

    except Exception as e:

        print("API Error:", e)