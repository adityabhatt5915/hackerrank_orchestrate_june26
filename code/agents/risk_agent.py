class RiskAgent:

    def analyze(
        self,
        history_row
    ):

        if history_row is None:

            return {
                "risk_flags": [],
                "history_summary": ""
            }

        flags = []

        past_claims = int(
            history_row.get(
                "past_claim_count",
                0
            )
        )

        rejected = int(
            history_row.get(
                "rejected_claim",
                0
            )
        )

        last_90 = int(
            history_row.get(
                "last_90_days_claim_count",
                0
            )
        )

        if past_claims >= 10:

            flags.append(
                "user_history_risk"
            )

        if rejected >= 3:

            flags.append(
                "manual_review_required"
            )

        if last_90 >= 5:

            flags.append(
                "user_history_risk"
            )

        history_flags = str(
            history_row.get(
                "history_flags",
                ""
            )
        )

        if (
            history_flags
            and
            history_flags.lower() != "nan"
        ):

            flags.append(
                "user_history_risk"
            )

        return {

            "risk_flags":
            list(set(flags)),

            "history_summary":
            history_row.get(
                "history_summary",
                ""
            )
        }