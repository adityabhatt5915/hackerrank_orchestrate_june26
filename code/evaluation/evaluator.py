from pathlib import Path
import pandas as pd

from evaluation.metrics import Metrics


class Evaluator:

    def __init__(
        self,
        prediction_file,
        ground_truth_file
    ):

        self.predictions = pd.read_csv(
            prediction_file
        )

        self.ground_truth = pd.read_csv(
            ground_truth_file
        )

    def run(self):

        results = (
            Metrics.evaluate(
                self.predictions,
                self.ground_truth
            )
        )

        print(
            "\n===== Evaluation =====\n"
        )

        for k, v in results.items():

            print(
                f"{k}: {v}"
            )

        return results