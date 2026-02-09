import os
from azure.ai.vision.imageanalysis import ImageAnalysisClient
from azure.ai.vision.imageanalysis.models import VisualFeatures
from azure.core.credentials import AzureKeyCredential
from dotenv import load_dotenv

load_dotenv()

class VisionEngine:
    def __init__(self):
        # Point 1: Handling Infrastructure via Environment Variables
        self.endpoint = os.getenv("AZURE_VISION_ENDPOINT")
        self.key = os.getenv("AZURE_VISION_KEY")
        self.client = ImageAnalysisClient(
            endpoint=self.endpoint, 
            credential=AzureKeyCredential(self.key)
        )

    def analyze(self, image_data):
        # Point 2: Extracting insights from complex API responses
        # Note: CAPTION and DENSE_CAPTIONS may not be available in all regions
        return self.client.analyze(
            image_data=image_data,
            visual_features=[
                VisualFeatures.TAGS, 
                VisualFeatures.OBJECTS
            ]
        )