class PlateManager:

    def __init__(self):

        self.plates = {}

    def has_plate(self, track_id):

        return track_id in self.plates

    def get_plate(self, track_id):

        return self.plates.get(track_id)

    def save_plate(self, track_id, plate):

        if track_id not in self.plates:

            self.plates[track_id] = plate

    def remove_missing(self, active_ids):

        active_ids = set(active_ids)

        remove = []

        for track_id in self.plates:

            if track_id not in active_ids:

                remove.append(track_id)

        for track_id in remove:

            del self.plates[track_id]