from pathlib import Path

from evaluation.evaluator import (
    Evaluator
)

BASE_DIR = (
    Path(__file__)
    .resolve()
    .parent
)

prediction_file = (
    BASE_DIR
    / "output.csv"
)

ground_truth_file = (
    BASE_DIR.parent
    / "dataset"
    / "sample_claims.csv"
)

evaluator = Evaluator(
    prediction_file,
    ground_truth_file
)

evaluator.run()