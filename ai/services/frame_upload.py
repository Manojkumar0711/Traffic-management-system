import cv2
import requests

BACKEND_URL = "http://127.0.0.1:8000/upload-frame"

def upload_frame(camera_id, frame):

    success, buffer = cv2.imencode(".jpg", frame)

    if not success:
        return

    files = {
        "file": ("frame.jpg", buffer.tobytes(), "image/jpeg")
    }

    try:
        requests.post(
            f"{BACKEND_URL}/{camera_id}",
            files=files,
            timeout=1
        )

    except Exception as e:
        print("Frame Upload Error:", e)