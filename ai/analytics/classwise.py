class ClasswiseCounter:

    def __init__(self):

        self.class_map = {
            2: "Car",
            3: "Bike",
            5: "Bus",
            7: "Truck"
        }

    def update(self, classes):

        counts = {
            "Car": 0,
            "Bike": 0,
            "Bus": 0,
            "Truck": 0
        }

        if classes is None or len(classes) == 0:
            return counts

        for cls in classes:

            cls = int(cls)

            if cls in self.class_map:
                counts[self.class_map[cls]] += 1

        return counts