import requests

HISTORY_API_URL = "http://127.0.0.1:8000/vehicle-history"


def send_vehicle_history(data):

    try:

        response = requests.post(

            HISTORY_API_URL,

            json=data,

            timeout=2

        )

        if response.status_code == 200:

            print(
                "History Saved:",
                data["plate_number"]
            )

        else:

            print(
                response.text
            )

    except Exception as e:

        print(e)