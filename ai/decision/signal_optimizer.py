class SignalOptimizer:

    def optimize(
        self,
        vehicle_count,
        density,
        congestion
    ):

        signals = {

            "North":30,
            "South":30,
            "East":30,
            "West":30

        }

        # Heavy traffic
        if congestion == "High":

            signals["North"] = 70
            signals["South"] = 25
            signals["East"] = 20
            signals["West"] = 20

        # Medium traffic
        elif congestion == "Medium":

            signals["North"] = 50
            signals["South"] = 30
            signals["East"] = 30
            signals["West"] = 25

        # Low traffic
        else:

            signals["North"] = 30
            signals["South"] = 30
            signals["East"] = 30
            signals["West"] = 30

        return signals