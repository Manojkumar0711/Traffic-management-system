from ultralytics import YOLO


class VehicleDetector:

    def __init__(self):
        self.model = YOLO("models/yolov8n.pt")
        self.model.to("cuda")


    def detect(self, frame):
        return self.model.track(
            frame,
            persist=True,
            tracker="bytetrack.yaml",
            device=0,
            verbose=False
        )