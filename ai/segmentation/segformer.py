from transformers import SegformerImageProcessor, SegformerForSemanticSegmentation
import torch
import cv2
import numpy as np


class SegFormer:

    def __init__(self):

        print("Loading SegFormer Model...")

        self.processor = SegformerImageProcessor.from_pretrained(
            "nvidia/segformer-b0-finetuned-ade-512-512"
        )

        self.model = SegformerForSemanticSegmentation.from_pretrained(
            "nvidia/segformer-b0-finetuned-ade-512-512"
        )

        self.model.eval()

        print("SegFormer Loaded Successfully!")

    def segment(self, frame):

        # Convert BGR → RGB
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        inputs = self.processor(
            images=rgb,
            return_tensors="pt"
        )

        with torch.no_grad():

            outputs = self.model(**inputs)

        logits = outputs.logits

        segmentation = torch.nn.functional.interpolate(
            logits,
            size=rgb.shape[:2],
            mode="bilinear",
            align_corners=False
        )

        segmentation = segmentation.argmax(dim=1)[0]

        return segmentation.numpy()