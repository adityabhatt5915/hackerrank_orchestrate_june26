import json
import base64
from pathlib import Path

from anthropic import Anthropic

from config import Config


class AnthropicProvider:

    def __init__(self):

        self.client = Anthropic(
            api_key=Config.ANTHROPIC_API_KEY
        )

    def _encode_image(
        self,
        image_path
    ):

        with open(
            image_path,
            "rb"
        ) as f:

            return base64.b64encode(
                f.read()
            ).decode(
                "utf-8"
            )

    def analyze_claim_images(
        self,
        image_paths,
        claim
    ):

        valid_images = []

        for path in image_paths:

            if (
                path
                and
                Path(path).exists()
            ):

                valid_images.append(path)

        if not valid_images:

            return {

                "object_type":
                "unknown",

                "issue_type":
                "unknown",

                "object_part":
                "unknown",

                "severity":
                "unknown",

                "supporting_images":
                [],

                "risk_flags":
                ["missing_image"],

                "confidence":
                0.0
            }

        content = []

        for path in valid_images:

            image_data = self._encode_image(
                path
            )

            content.append({

                "type": "image",

                "source": {

                    "type":
                    "base64",

                    "media_type":
                    "image/jpeg",

                    "data":
                    image_data
                }
            })

        prompt = f"""
You are an insurance damage reviewer.

Claim:

{json.dumps(claim, indent=2)}

Analyze all submitted images.

Return ONLY valid JSON.

Schema:

{{
    "object_type":"",
    "issue_type":"",
    "object_part":"",
    "severity":"",
    "supporting_images":[],
    "risk_flags":[],
    "confidence":0.0
}}

Allowed object_type:
car,laptop,package,unknown

Allowed issue_type:
dent,
scratch,
crack,
glass_shatter,
broken_part,
missing_part,
torn_packaging,
crushed_packaging,
water_damage,
stain,
none,
unknown

Allowed severity:
low,
medium,
high,
unknown

Allowed risk_flags:
blurry_image,
low_light_or_glare,
claim_unsupported_by_images,
none

Return JSON only.
"""

        content.append({

            "type": "text",

            "text": prompt
        })

        try:

            response = (
                self.client.messages.create(

                    model=
                    Config.CLAUDE_MODEL,

                    max_tokens=1000,

                    messages=[
                        {
                            "role":
                            "user",

                            "content":
                            content
                        }
                    ]
                )
            )

            result_text = (
                response.content[0]
                .text
                .strip()
            )

            if (
                "```json"
                in result_text
            ):

                result_text = (
                    result_text
                    .replace(
                        "```json",
                        ""
                    )
                    .replace(
                        "```",
                        ""
                    )
                    .strip()
                )

            result = json.loads(
                result_text
            )

            if (
                "supporting_images"
                in result
            ):

                image_ids = []

                for img in result[
                    "supporting_images"
                ]:

                    image_ids.append(
                        Path(img).stem
                    )

                result[
                    "supporting_images"
                ] = image_ids

            return result

        except Exception as e:

            print(
                f"[Anthropic Error] {e}"
            )

            return {

                "object_type":
                "unknown",

                "issue_type":
                "unknown",

                "object_part":
                "unknown",

                "severity":
                "unknown",

                "supporting_images":
                [],

                "risk_flags":
                [
                    "provider_error"
                ],

                "confidence":
                0.0
            }