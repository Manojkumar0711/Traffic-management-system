import math


class SpeedEstimator:

    def __init__(self):

        self.previous_positions = {}
        self.speeds = {}

        # Adjust this based on your camera calibration
        self.pixel_to_meter = 0.015

        self.fps = 30

    def update(self, boxes, ids):

        if ids is None:
            return self.speeds

        active_ids = set(map(int, ids))

        for box, track_id in zip(boxes, ids):

            track_id = int(track_id)

            x1, y1, x2, y2 = box

            center_x = (x1 + x2) / 2
            center_y = (y1 + y2) / 2

            if track_id in self.previous_positions:

                prev_x, prev_y = self.previous_positions[track_id]

                distance_pixels = math.sqrt(
                    (center_x - prev_x) ** 2 +
                    (center_y - prev_y) ** 2
                )

                distance_meters = distance_pixels * self.pixel_to_meter

                speed_mps = distance_meters * self.fps

                speed_kmph = speed_mps * 3.6

                # Ignore impossible spikes
                if speed_kmph > 120:
                    speed_kmph = 120

                # Smooth speed
                previous_speed = self.speeds.get(track_id, speed_kmph)

                speed_kmph = (
                    previous_speed * 0.7 +
                    speed_kmph * 0.3
                )

                self.speeds[track_id] = round(speed_kmph, 1)

            self.previous_positions[track_id] = (
                center_x,
                center_y
            )

        # Remove vehicles that disappeared
        for track_id in list(self.previous_positions.keys()):

            if track_id not in active_ids:

                self.previous_positions.pop(track_id, None)

                self.speeds.pop(track_id, None)

        return self.speeds

    def get_average_speed(self):

        if len(self.speeds) == 0:
            return 0

        return round(
            sum(self.speeds.values()) / len(self.speeds),
            1
        )