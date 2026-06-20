class EvidenceAgent:

    def __init__(
        self,
        requirements_df
    ):

        self.df = requirements_df

    def get_requirement(
        self,
        claim_object,
        issue
    ):

        rows = self.df[

            (
                self.df[
                    "claim_object"
                ]
                ==
                claim_object
            )

            |

            (
                self.df[
                    "claim_object"
                ]
                ==
                "all"
            )

        ]

        for _, row in rows.iterrows():

            applies = str(
                row[
                    "applies_to"
                ]
            ).lower()

            if issue in applies:

                return {

                    "requirement_id":
                    row[
                        "requirement_id"
                    ],

                    "minimum_evidence":
                    row[
                        "minimum_image_evidence"
                    ]
                }

        return {

            "requirement_id":
            "unknown",

            "minimum_evidence":
            "unknown"
        }