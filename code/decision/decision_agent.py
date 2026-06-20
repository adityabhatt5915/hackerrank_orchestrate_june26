class DecisionAgent:

    def decide(
        self,
        claim,
        vision,
        evidence,
        risk
    ):

        # =====================================
        # Defensive Defaults
        # =====================================

        if claim is None:
            claim = {}

        if vision is None:
            vision = {}

        if evidence is None:
            evidence = {}

        if risk is None:
            risk = {
                "risk_flags": []
            }

        # =====================================
        # Extract Values
        # =====================================

        claim_issue = claim.get(
            "issue_type",
            "unknown"
        )

        claim_part = claim.get(
            "object_part",
            "unknown"
        )

        vision_issue = vision.get(
            "issue_type",
            "unknown"
        )

        vision_part = vision.get(
            "object_part",
            "unknown"
        )

        severity = vision.get(
            "severity",
            "unknown"
        )

        supporting_images = vision.get(
            "supporting_images",
            []
        )

        # =====================================
        # Merge Risk Flags
        # =====================================

        vision_flags = vision.get(
            "risk_flags",
            []
        )

        risk_flags = risk.get(
            "risk_flags",
            []
        )

        combined_risk_flags = list(
            set(
                vision_flags +
                risk_flags
            )
        )

        # =====================================
        # Evidence Check
        # =====================================

        evidence_met = (

            vision_issue != "unknown"

            and

            vision_issue != "none"
        )

        # =====================================
        # Decision Logic
        # =====================================

        if not evidence_met:

            claim_status = (
                "not_enough_information"
            )

            justification = (
                "Submitted images do not provide "
                "enough evidence to verify the claim."
            )

        else:

            # -----------------------------
            # Case 1:
            # Claim issue unknown
            # -----------------------------

            if claim_issue == "unknown":

                if (
                    claim_part == "unknown"
                    or
                    claim_part == vision_part
                ):

                    claim_status = (
                        "supported"
                    )

                    justification = (
                        f"Visible damage on "
                        f"{vision_part} is present "
                        f"in submitted images."
                    )

                else:

                    claim_status = (
                        "contradicted"
                    )

                    justification = (
                        f"Claim refers to "
                        f"{claim_part}, but images "
                        f"show damage on "
                        f"{vision_part}."
                    )

            # -----------------------------
            # Case 2:
            # Exact Match
            # -----------------------------

            elif (

                claim_issue == vision_issue

                and

                (
                    claim_part == vision_part

                    or

                    claim_part == "unknown"
                )
            ):

                claim_status = (
                    "supported"
                )

                justification = (
                    f"Visible {vision_issue} on "
                    f"{vision_part} matches "
                    f"the claim."
                )

            # -----------------------------
            # Case 3:
            # Mismatch
            # -----------------------------

            else:

                claim_status = (
                    "contradicted"
                )

                justification = (
                    f"Claim describes "
                    f"{claim_issue} on "
                    f"{claim_part}, but images "
                    f"show {vision_issue} on "
                    f"{vision_part}."
                )

        # =====================================
        # Output
        # =====================================

        return {

            "evidence_standard_met":
            evidence_met,

            "evidence_standard_met_reason":
            evidence.get(
                "minimum_evidence",
                "No evidence requirement found."
            ),

            "risk_flags":
            ";".join(
                combined_risk_flags
            )
            if combined_risk_flags
            else "none",

            "issue_type":
            vision_issue,

            "object_part":
            vision_part,

            "claim_status":
            claim_status,

            "claim_status_justification":
            justification,

            "supporting_image_ids":
            ";".join(
                supporting_images
            )
            if supporting_images
            else "none",

            "valid_image":
            evidence_met,

            "severity":
            severity
        }