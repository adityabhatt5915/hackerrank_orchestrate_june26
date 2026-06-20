import json
import os
from PIL import Image
from google import genai

from config import Config
from providers.base import VisionProvider


class GeminiProvider(VisionProvider):

    def __init__(self):

        self.client = genai.Client(
            api_key=Config.GEMINI_API_KEY
        )

    def _default_response(self):

        return {
            "object_type": "unknown",
            "issue_type": "unknown",
            "object_part": "unknown",
            "severity": "unknown",
            "supporting_images": [],
            "risk_flags": [],
            "confidence": 0.0
        }

    def analyze_claim_images(
        self,
        image_paths,
        claim_context
    ):

        valid_images = []

        for path in image_paths:

            if os.path.exists(path):
                valid_images.append(path)

        if not valid_images:

            result = self._default_response()
            result["risk_flags"] = ["missing_image"]

            return result

        prompt = f"""
You are an insurance damage review system.

Claim Context:
{claim_context}

Analyze ALL images together.

Determine:

1. object_type
2. issue_type
3. object_part
4. severity
5. supporting_images
6. risk_flags
7. confidence

Allowed issue_type:

dent
scratch
crack
glass_shatter
broken_part
missing_part
torn_packaging
crushed_packaging
water_damage
stain
none
unknown

Allowed severity:

low
medium
high
unknown

Return ONLY valid JSON.

Example:

{{
    "object_type":"car",
    "issue_type":"dent",
    "object_part":"hood",
    "severity":"medium",
    "supporting_images":["img_1.jpg"],
    "risk_flags":["none"],
    "confidence":0.91
}}
"""

        contents = [prompt]

        for img_path in valid_images:

            image = Image.open(img_path)

            contents.append(image)

        try:

            response = self.client.models.generate_content(
                model=Config.GEMINI_MODEL,
                contents=contents
            )

            text = (
                response.text
                .replace("```json", "")
                .replace("```", "")
                .strip()
            )

            return json.loads(text)

        except Exception as e:

            result = self._default_response()

            result["risk_flags"] = [
                f"provider_error:{str(e)}"
            ]

            return result