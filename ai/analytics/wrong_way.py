class WrongWayDetector:

    def __init__(self):

        self.previous_positions = {}

        # Expected traffic direction
        # "DOWN", "UP", "LEFT", "RIGHT"
        self.expected_direction = "DOWN"

        self.movement_threshold = 10


    def update(self, boxes, ids):

        wrong_way_vehicles = []

        if ids is None:
            return wrong_way_vehicles

        active_ids = set(map(int, ids))

        for box, track_id in zip(boxes, ids):

            track_id = int(track_id)

            x1, y1, x2, y2 = map(int, box)

            center_x = (x1 + x2) // 2
            center_y = (y1 + y2) // 2

            current_position = (center_x, center_y)

            if track_id in self.previous_positions:

                previous_x, previous_y = self.previous_positions[track_id]

                dx = center_x - previous_x
                dy = center_y - previous_y

                if self.expected_direction == "DOWN":

                    if dy < -self.movement_threshold:
                        wrong_way_vehicles.append(track_id)

                elif self.expected_direction == "UP":

                    if dy > self.movement_threshold:
                        wrong_way_vehicles.append(track_id)

                elif self.expected_direction == "RIGHT":

                    if dx < -self.movement_threshold:
                        wrong_way_vehicles.append(track_id)

                elif self.expected_direction == "LEFT":

                    if dx > self.movement_threshold:
                        wrong_way_vehicles.append(track_id)

            self.previous_positions[track_id] = current_position

        # Remove vehicles that left the frame
        self.previous_positions = {
            track_id: position
            for track_id, position in self.previous_positions.items()
            if track_id in active_ids
        }

        return wrong_way_vehicles