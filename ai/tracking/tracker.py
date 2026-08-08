class Tracker:

    def __init__(self):
        pass

    def extract_tracks(self, results):

        if results[0].boxes.id is None:
            return [], [], []

        boxes = results[0].boxes.xyxy.cpu().numpy()
        ids = results[0].boxes.id.cpu().numpy()
        classes = results[0].boxes.cls.cpu().numpy()

        return boxes, ids, classes