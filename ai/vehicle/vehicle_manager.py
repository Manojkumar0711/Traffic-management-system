import time


class VehicleManager:

    def __init__(self):

        self.vehicles = {}

    def should_update(
        self,
        plate_number,
        camera_id,
        speed,
        vehicle_type,
        interval=2
    ):

        current_time = time.time()

        if plate_number not in self.vehicles:

            self.vehicles[plate_number] = {

                "camera_id": camera_id,

                "speed": speed,

                "vehicle_type": vehicle_type,

                "last_sent": current_time

            }

            return True

        vehicle = self.vehicles[plate_number]

        if current_time - vehicle["last_sent"] >= interval:

            vehicle["camera_id"] = camera_id
            vehicle["speed"] = speed
            vehicle["vehicle_type"] = vehicle_type
            vehicle["last_sent"] = current_time

            return True

        return False