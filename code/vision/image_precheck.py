from PIL import Image
import cv2
import numpy as np


class ImagePrecheck:

    def is_blurry(
        self,
        image_path
    ):

        img = cv2.imread(image_path)

        if img is None:
            return True

        gray = cv2.cvtColor(
            img,
            cv2.COLOR_BGR2GRAY
        )

        score = cv2.Laplacian(
            gray,
            cv2.CV_64F
        ).var()

        return score < 50

    def is_dark(
        self,
        image_path
    ):

        img = cv2.imread(image_path)

        if img is None:
            return True

        gray = cv2.cvtColor(
            img,
            cv2.COLOR_BGR2GRAY
        )

        brightness = np.mean(gray)

        return brightness < 40

    def check(
        self,
        image_path
    ):

        flags = []

        if self.is_blurry(image_path):
            flags.append(
                "blurry_image"
            )

        if self.is_dark(image_path):
            flags.append(
                "low_light_or_glare"
            )

        return flags