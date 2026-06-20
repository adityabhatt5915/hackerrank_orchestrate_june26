import pandas as pd


class Metrics:

    @staticmethod
    def accuracy(
        predictions,
        ground_truth,
        column
    ):

        total = len(ground_truth)

        if total == 0:
            return 0.0

        correct = (
            predictions[column]
            ==
            ground_truth[column]
        ).sum()

        return round(
            correct / total,
            4
        )

    @staticmethod
    def evaluate(
        predictions,
        ground_truth
    ):

        report = {}

        common_columns = [

            "claim_status",

            "issue_type",

            "object_part",

            "severity"
        ]

        for col in common_columns:

            if (
                col in predictions.columns
                and
                col in ground_truth.columns
            ):

                report[col] = (
                    Metrics.accuracy(
                        predictions,
                        ground_truth,
                        col
                    )
                )

        return report