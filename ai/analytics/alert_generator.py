class AlertGenerator:

    def generate_alerts(
        self,
        congestion,
        density,
        stopped_vehicles,
        speeds,
        active_ids,
        wrong_way_vehicles
    ):

        alerts = []

        if congestion == "High":
            alerts.append(
                "🚨 Heavy Congestion Detected"
            )

        if density == "High":
            alerts.append(
                "🚗 High Traffic Density"
            )

        if active_ids is None:
            active_ids = set()
        else:
            active_ids = set(map(int, active_ids))

        # Stopped vehicle
        for vehicle_id in stopped_vehicles:

            if vehicle_id in active_ids:

                alerts.append(
                    f"🚗 Vehicle {vehicle_id} Stopped"
                )

        # Overspeed
        for vehicle_id, speed in speeds.items():

            if vehicle_id in active_ids and speed > 60:

                alerts.append(
                    f"⚠️ Vehicle {vehicle_id} Overspeed "
                    f"({speed:.1f} km/h)"
                )

        # Wrong-way vehicle
        for vehicle_id in wrong_way_vehicles:

            if vehicle_id in active_ids:

                alerts.append(
                    f"🚫 Vehicle {vehicle_id} Moving Wrong Way"
                )

        return alerts