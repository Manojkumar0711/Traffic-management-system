import math
import time


class StoppedVehicleDetector:

    def __init__(self):

        self.previous_positions = {}

        self.stop_start_time = {}

        self.stopped_ids = set()

        self.pixel_threshold = 8      # pixels

        self.time_threshold = 25      # seconds

    def update(self, boxes, ids):

        stopped_vehicles = []

        if ids is None:
            return stopped_vehicles

        current_time = time.time()

        for box, track_id in zip(boxes, ids):

            track_id = int(track_id)

            x1, y1, x2, y2 = box

            center_x = (x1 + x2) / 2
            center_y = (y1 + y2) / 2

            current_position = (center_x, center_y)

            if track_id in self.previous_positions:

                prev_position = self.previous_positions[track_id]

                distance = math.sqrt(

                    (center_x - prev_position[0]) ** 2 +

                    (center_y - prev_position[1]) ** 2

                )

                if distance < self.pixel_threshold:

                    if track_id not in self.stop_start_time:

                        self.stop_start_time[track_id] = current_time

                    else:

                        stopped_time = current_time - self.stop_start_time[track_id]

                        if stopped_time >= self.time_threshold:

                            self.stopped_ids.add(track_id)

                            stopped_vehicles.append(track_id)

                else:

                    if track_id in self.stop_start_time:

                        del self.stop_start_time[track_id]

            self.previous_positions[track_id] = current_position

        return stopped_vehicles