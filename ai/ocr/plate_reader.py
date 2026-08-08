import cv2
import easyocr
import re


class PlateReader:

    def __init__(self):

        print("Loading EasyOCR...")

        self.reader = easyocr.Reader(
            ['en'],
            gpu=True
        )

        print("EasyOCR Loaded")

    def preprocess(self, image):

        image = cv2.resize(
            image,
            None,
            fx=3,
            fy=3,
            interpolation=cv2.INTER_CUBIC
        )

        gray = cv2.cvtColor(
            image,
            cv2.COLOR_BGR2GRAY
        )

        gray = cv2.bilateralFilter(
            gray,
            9,
            75,
            75
        )

        gray = cv2.equalizeHist(gray)

        thresh = cv2.adaptiveThreshold(
            gray,
            255,
            cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
            cv2.THRESH_BINARY,
            31,
            10
        )

        return thresh

    def clean_text(self, text):

        text = text.upper()

        text = re.sub(
            r'[^A-Z0-9]',
            '',
            text
        )

        return text


    def is_valid_plate(self, plate):

        if len(plate) < 8:

            return False

        if len(plate) > 12:

            return False

        pattern = r"^[A-Z]{2}[0-9]{1,2}[A-Z]{1,3}[0-9]{4}$"

        if re.match(pattern, plate):

            return True

        return False

    def read(self, image):

        processed_images = [

            self.preprocess(image),

            cv2.cvtColor(image, cv2.COLOR_BGR2GRAY),

            cv2.GaussianBlur(
                cv2.cvtColor(image, cv2.COLOR_BGR2GRAY),
                (3, 3),
                0
            )

        ]

        best_plate = None

        best_confidence = 0

        for img in processed_images:

            results = self.reader.readtext(

                img,

                detail=1,

                paragraph=False,

                allowlist="ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789",

                width_ths=0.7,

                height_ths=0.7

            )

            if len(results) == 0:

                continue

            results.sort(

                key=lambda x: x[2],

                reverse=True

            )

            confidence = results[0][2]

            plate = self.clean_text(results[0][1])

            if (

                confidence > best_confidence

                and self.is_valid_plate(plate)

            ):

                best_confidence = confidence

                best_plate = plate

        return best_plate