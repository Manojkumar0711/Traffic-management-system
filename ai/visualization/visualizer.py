import cv2

class TrafficVisualizer:


    def __init__(self):
        self.font = cv2.FONT_HERSHEY_SIMPLEX

    # -------------------------------------------------
    # Draw vehicle information
    # -------------------------------------------------

    def draw_box(
        self,
        frame,
        box,
        label,
        track_id,
        speed=None,
        plate=None,
        stopped=False,
        wrong_way=False
    ):

        x1, y1, x2, y2 = map(int, box)

        # Select box color based on vehicle status
        if wrong_way or stopped:
            box_color = (0, 0, 255)

        elif speed is not None and speed > 60:
            box_color = (0, 165, 255)

        else:
            box_color = (0, 220, 0)

        # -------------------------------------------------
        # Bounding Box
        # -------------------------------------------------

        cv2.rectangle(
            frame,
            (x1, y1),
            (x2, y2),
            box_color,
            2
        )

        # -------------------------------------------------
        # Vehicle Information
        # -------------------------------------------------

        top_text = f"ID {track_id} | {label}"

        if speed is not None:
            top_text += f" | {speed:.1f} km/h"

        (text_width, text_height), _ = cv2.getTextSize(
            top_text,
            self.font,
            0.55,
            2
        )

        # Background for label
        cv2.rectangle(
            frame,
            (x1, y1 - text_height - 12),
            (x1 + text_width + 10, y1),
            box_color,
            -1
        )

        # Label text
        cv2.putText(
            frame,
            top_text,
            (x1 + 5, y1 - 6),
            self.font,
            0.55,
            (255, 255, 255),
            2,
            cv2.LINE_AA
        )

        # -------------------------------------------------
        # License Plate
        # -------------------------------------------------

        if plate:

            plate_text = str(plate)

            (plate_width, plate_height), _ = cv2.getTextSize(
                plate_text,
                self.font,
                0.55,
                2
            )

            plate_y = y2 + plate_height + 10

            cv2.rectangle(
                frame,
                (x1, y2),
                (x1 + plate_width + 12, plate_y),
                (255, 180, 0),
                -1
            )

            cv2.putText(
                frame,
                plate_text,
                (x1 + 6, y2 + plate_height + 2),
                self.font,
                0.55,
                (0, 0, 0),
                2,
                cv2.LINE_AA
            )

        # -------------------------------------------------
        # STOPPED
        # -------------------------------------------------

        if stopped:

            self.draw_badge(
                frame,
                "STOPPED",
                x1,
                y2 + 55,
                (0, 0, 255)
            )

        # -------------------------------------------------
        # WRONG WAY
        # -------------------------------------------------

        if wrong_way:

            self.draw_badge(
                frame,
                "WRONG WAY",
                x1,
                y2 + 85,
                (0, 0, 255)
            )

    # -------------------------------------------------
    # Draw Alert Badge
    # -------------------------------------------------

    def draw_badge(
        self,
        frame,
        text,
        x,
        y,
        color
    ):

        (width, height), _ = cv2.getTextSize(
            text,
            self.font,
            0.55,
            2
        )

        cv2.rectangle(
            frame,
            (x, y - height - 6),
            (x + width + 10, y + 4),
            color,
            -1
        )

        cv2.putText(
            frame,
            text,
            (x + 5, y - 3),
            self.font,
            0.55,
            (255, 255, 255),
            2,
            cv2.LINE_AA
        )

    # -------------------------------------------------
    # Draw Traffic Dashboard
    # -------------------------------------------------

    def draw_dashboard(
        self,
        frame,
        camera_id,
        vehicle_count,
        density,
        average_speed,
        congestion
    ):

        # Create transparent overlay
        overlay = frame.copy()

        cv2.rectangle(
            overlay,
            (15, 15),
            (390, 165),
            (20, 20, 20),
            -1
        )

        # Blend overlay
        cv2.addWeighted(
            overlay,
            0.75,
            frame,
            0.25,
            0,
            frame
        )

        # Camera
        cv2.putText(
            frame,
            str(camera_id),
            (30, 42),
            self.font,
            0.75,
            (255, 255, 255),
            2,
            cv2.LINE_AA
        )

        # Vehicle count
        cv2.putText(
            frame,
            f"Vehicles    {vehicle_count}",
            (30, 72),
            self.font,
            0.6,
            (0, 220, 0),
            2,
            cv2.LINE_AA
        )

        # Density
        cv2.putText(
            frame,
            f"Density     {density}",
            (30, 100),
            self.font,
            0.6,
            (0, 200, 255),
            2,
            cv2.LINE_AA
        )

        # Average speed
        cv2.putText(
            frame,
            f"Avg Speed   {average_speed:.1f} km/h",
            (30, 128),
            self.font,
            0.6,
            (255, 180, 0),
            2,
            cv2.LINE_AA
        )

        # Congestion
        cv2.putText(
            frame,
            f"Congestion  {congestion}",
            (30, 156),
            self.font,
            0.55,
            (0, 165, 255),
            2,
            cv2.LINE_AA
        )

