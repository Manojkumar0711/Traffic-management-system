class CongestionAnalyzer:

    def update(self, vehicle_count, density, average_speed):

        if density == "High" and average_speed < 15:
            return "High"

        elif density == "Medium" and average_speed < 30:
            return "Moderate"

        elif vehicle_count > 30:
            return "High"

        elif vehicle_count > 15:
            return "Moderate"

        else:
            return "Low"