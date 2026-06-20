from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent

OUTPUT_FILE = BASE_DIR / "output.csv"

required_columns = [

    "user_id",
    "image_paths",
    "user_claim",
    "claim_object",

    "evidence_standard_met",
    "evidence_standard_met_reason",

    "risk_flags",

    "issue_type",
    "object_part",

    "claim_status",
    "claim_status_justification",

    "supporting_image_ids",

    "valid_image",

    "severity"
]

print("Checking output.csv...")

if not OUTPUT_FILE.exists():

    raise FileNotFoundError(
        "output.csv not found"
    )

df = pd.read_csv(
    OUTPUT_FILE
)

missing = []

for col in required_columns:

    if col not in df.columns:

        missing.append(col)

if missing:

    print(
        "Missing columns:"
    )

    print(missing)

else:

    print(
        "Schema OK"
    )

print(
    f"Rows: {len(df)}"
)

print(
    "\nValidation Complete"
)