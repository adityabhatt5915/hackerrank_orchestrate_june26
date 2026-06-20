import pandas as pd


def calculate_pipeline_metrics(csv_path):

    df = pd.read_csv(csv_path)

    total = len(df)

    if total == 0:
        print("No rows found.")
        return

    # ----------------------------------
    # Evidence
    # ----------------------------------

    evidence_success = (
        df["evidence_standard_met"]
        .notna()
        .sum()
    )

    # ----------------------------------
    # Issue Type
    # ----------------------------------

    issue_success = (
        df["issue_type"]
        .fillna("")
        .ne("")
        .sum()
    )

    # ----------------------------------
    # Object Part
    # ----------------------------------

    object_success = (
        df["object_part"]
        .fillna("")
        .ne("")
        .sum()
    )

    # ----------------------------------
    # Claim Status
    # ----------------------------------

    status_success = (
        df["claim_status"]
        .fillna("")
        .ne("")
        .sum()
    )

    # ----------------------------------
    # Supporting Images
    # ----------------------------------

    support_success = (
        df["supporting_image_ids"]
        .fillna("")
        .ne("")
        .sum()
    )

    # ----------------------------------
    # Severity
    # ----------------------------------

    severity_success = (
        df["severity"]
        .fillna("")
        .ne("")
        .sum()
    )

    # ----------------------------------
    # Pipeline Success
    # ----------------------------------

    successful_rows = 0

    for _, row in df.iterrows():

        required_fields = [

            row["issue_type"],
            row["object_part"],
            row["claim_status"],
            row["severity"]

        ]

        if all(
            str(x).strip() != ""
            for x in required_fields
        ):
            successful_rows += 1

    pipeline_rate = (
        successful_rows / total
    ) * 100

    # ----------------------------------
    # Print
    # ----------------------------------

    print("\n")
    print("Summary Statistics")
    print(
        "(Pipeline Validation)"
    )
    print(
        "─────────────────────────────────────────────"
    )
    print(
        f"{'Field':25} | {'Success Rate'}"
    )
    print(
        "─────────────────────────────────────────────"
    )

    print(
        f"{'evidence_standard_met':25} | "
        f"{(evidence_success/total)*100:6.2f}%"
    )

    print(
        f"{'issue_type':25} | "
        f"{(issue_success/total)*100:6.2f}%"
    )

    print(
        f"{'object_part':25} | "
        f"{(object_success/total)*100:6.2f}%"
    )

    print(
        f"{'claim_status':25} | "
        f"{(status_success/total)*100:6.2f}%"
    )

    print(
        f"{'supporting_image_ids':25} | "
        f"{(support_success/total)*100:6.2f}%"
    )

    print(
        f"{'severity':25} | "
        f"{(severity_success/total)*100:6.2f}%"
    )

    print(
        "─────────────────────────────────────────────"
    )

    print(
        f"{'Pipeline Success Rate':25} | "
        f"{pipeline_rate:6.2f}%"
    )

    print(
        "─────────────────────────────────────────────"
    )

    print(
        f"\nProcessed Claims: "
        f"{total}"
    )


from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
PROJECT_DIR = BASE_DIR.parent

output_file = PROJECT_DIR / "output.csv"

calculate_pipeline_metrics(output_file)