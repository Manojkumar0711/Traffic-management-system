class DensityAnalyzer:

    def __init__(self):

        self.vehicle_classes = [2, 3, 5, 7]

    def update(self, classes):

        vehicle_count = 0

        if classes is None:
            return "Low"

        for cls in classes:

            if int(cls) in self.vehicle_classes:
                vehicle_count += 1

        if vehicle_count <= 5:
            return "Low"

        elif vehicle_count <= 15:
            return "Medium"

        else:
            return "High"