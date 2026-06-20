import re


class ClaimAgent:

    ISSUE_MAP = {

        "scratch": "scratch",
        "scratched": "scratch",

        "dent": "dent",
        "dented": "dent",

        "crack": "crack",
        "cracked": "crack",

        "shatter": "glass_shatter",
        "shattered": "glass_shatter",

        "broken": "broken_part",

        "missing": "missing_part",

        "tear": "torn_packaging",
        "torn": "torn_packaging",

        "crushed": "crushed_packaging",

        "water": "water_damage",

        "stain": "stain"
    }

    PART_MAP = {

        # car

        "hood": "hood",

        "door": "door",

        "windshield": "windshield",

        "bumper": "front_bumper",

        "mirror": "side_mirror",

        "headlight": "headlight",

        "taillight": "taillight",

        # laptop

        "screen": "screen",

        "keyboard": "keyboard",

        "trackpad": "trackpad",

        "hinge": "hinge",

        "port": "port",

        "corner": "corner",

        # package

        "box": "box",

        "seal": "seal",

        "label": "label",

        "package": "box"
    }

    def extract_issue(self, text):

        text = text.lower()

        for word, issue in self.ISSUE_MAP.items():

            if word in text:

                return issue

        return "unknown"

    def extract_part(self, text):

        text = text.lower()

        for word, part in self.PART_MAP.items():

            if word in text:

                return part

        return "unknown"

    def parse_claim(
        self,
        claim_text,
        claim_object
    ):

        return {

            "object_type":
            claim_object,

            "issue_type":
            self.extract_issue(
                claim_text
            ),

            "object_part":
            self.extract_part(
                claim_text
            )
        }