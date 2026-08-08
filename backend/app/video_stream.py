import cv2
import time
from fastapi.responses import StreamingResponse

from app.frame_buffer import get_frame


def generate_frames(camera_id):

    while True:

        frame = get_frame(camera_id)

        if frame is None:
            print("No frame")
            time.sleep(0.03)
            continue
        print("Streaming frame")

        success, buffer = cv2.imencode(".jpg", frame)

        if not success:
            continue

        yield (
            b"--frame\r\n"
            b"Content-Type: image/jpeg\r\n\r\n"
            + buffer.tobytes()
            + b"\r\n"
        )

        time.sleep(0.01)


def video_stream(camera_id: str):

    return StreamingResponse(
        generate_frames(camera_id),
        media_type="multipart/x-mixed-replace; boundary=frame"
    )