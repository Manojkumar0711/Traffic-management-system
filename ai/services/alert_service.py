import requests


ALERT_API_URL = "http://127.0.0.1:8000/alerts"


def send_alert(alert_data):

    try:

        response = requests.post(
            ALERT_API_URL,
            json=alert_data,
            timeout=2
        )

        if response.status_code == 200:
            print("Alert saved:", alert_data["message"])

        else:
            print(
                "Alert API Error:",
                response.status_code,
                response.text
            )

    except Exception as e:

        print("Alert Send Error:", e)