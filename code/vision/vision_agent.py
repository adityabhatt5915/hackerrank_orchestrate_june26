import os
from pathlib import Path

from cache.cache_manager import CacheManager
from providers.factory import ProviderFactory
from vision.image_precheck import ImagePrecheck


class VisionAgent:

    def __init__(self):

        self.provider = (
            ProviderFactory.get_provider()
        )

        self.cache = CacheManager()

        self.precheck = ImagePrecheck()

    def analyze(
        self,
        image_paths,
        claim_context
    ):

        # ----------------------------
        # Cache Key
        # ----------------------------
        cache_key = self.cache.create_key(
            str(sorted(image_paths))
            + str(claim_context)
        )

        cached = self.cache.get(
            cache_key
        )

        if cached:
            return cached

        # ----------------------------
        # Image Validation
        # ----------------------------
        valid_images = []

        precheck_flags = []

        for path in image_paths:

            if not os.path.exists(path):

                precheck_flags.append(
                    "missing_image"
                )

                continue

            flags = self.precheck.check(
                path
            )

            precheck_flags.extend(
                flags
            )

            valid_images.append(
                path
            )

        # ----------------------------
        # No Valid Images
        # ----------------------------
        if not valid_images:

            result = {
                "object_type": "unknown",
                "issue_type": "unknown",
                "object_part": "unknown",
                "severity": "unknown",
                "supporting_images": [],
                "risk_flags": list(
                    set(precheck_flags)
                ),
                "confidence": 0.0
            }

            self.cache.set(
                cache_key,
                result
            )

            return result

        # ----------------------------
        # Vision Model Call
        # ----------------------------
        result = (
            self.provider
            .analyze_claim_images(
                valid_images,
                claim_context
            )
        )

        # ----------------------------
        # Safety Fallback
        # ----------------------------
        if not isinstance(
            result,
            dict
        ):

            result = {
                "object_type": "unknown",
                "issue_type": "unknown",
                "object_part": "unknown",
                "severity": "unknown",
                "supporting_images": [],
                "risk_flags": [
                    "invalid_provider_response"
                ],
                "confidence": 0.0
            }

        # ----------------------------
        # Ensure Required Keys
        # ----------------------------
        result.setdefault(
            "object_type",
            "unknown"
        )

        result.setdefault(
            "issue_type",
            "unknown"
        )

        result.setdefault(
            "object_part",
            "unknown"
        )

        result.setdefault(
            "severity",
            "unknown"
        )

        result.setdefault(
            "supporting_images",
            []
        )

        result.setdefault(
            "risk_flags",
            []
        )

        result.setdefault(
            "confidence",
            0.0
        )

        # ----------------------------
        # Convert Supporting Images
        #
        # Example:
        # images/test/case_001/img_1.jpg
        #
        # becomes:
        # img_1
        # ----------------------------
        image_ids = []

        for img in result[
            "supporting_images"
        ]:

            try:

                image_ids.append(
                    Path(img).stem
                )

            except Exception:

                image_ids.append(
                    str(img)
                )

        result[
            "supporting_images"
        ] = image_ids

        # ----------------------------
        # Merge Risk Flags
        # ----------------------------
        result[
            "risk_flags"
        ] = list(
            set(
                result[
                    "risk_flags"
                ]
                +
                precheck_flags
            )
        )

        # ----------------------------
        # Cache Save
        # ----------------------------
        self.cache.set(
            cache_key,
            result
        )

        return result