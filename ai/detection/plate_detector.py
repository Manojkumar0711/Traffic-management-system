from ultralytics import YOLO


class PlateDetector:

    def __init__(self):
        self.model = YOLO("models/license_plate/best.pt")
        self.model.to("cuda")

    def detect(self, vehicle_crop):
        return self.model(
            vehicle_crop,
            device=0,
            verbose=False
        )