class VehicleCounter:

    def __init__(self):

        self.line_y = 300

        self.counted_ids = set()

        self.vehicle_count = 0

        self.vehicle_classes = [2, 3, 5, 7]

    def update(self, boxes, ids, classes):

        for box, track_id, cls in zip(boxes, ids, classes):

            cls = int(cls)

            if cls not in self.vehicle_classes:
                continue

            x1, y1, x2, y2 = box

            center_y = int((y1 + y2) / 2)

            if center_y > self.line_y and track_id not in self.counted_ids:

                self.counted_ids.add(track_id)

                self.vehicle_count += 1

        return self.vehicle_count
    
    def get_line_y(self):
        return self.line_y