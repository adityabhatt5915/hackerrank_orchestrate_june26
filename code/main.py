# main.py (Temporary Debug Version)


from pathlib import Path
import pandas as pd
import logging
import traceback

from agents.claim_agent import ClaimAgent
from agents.risk_agent import RiskAgent
from agents.evidence_agent import EvidenceAgent

from vision.vision_agent import VisionAgent
from decision.decision_agent import DecisionAgent


# =====================================================
# Paths
# =====================================================

BASE_DIR = Path(__file__).resolve().parent
PROJECT_DIR = BASE_DIR.parent
DATASET_DIR = PROJECT_DIR / "dataset"

LOG_DIR = PROJECT_DIR / "logs"
LOG_DIR.mkdir(exist_ok=True)

logging.basicConfig(
    filename=LOG_DIR / "log.txt",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

# =====================================================
# Helpers
# =====================================================

def get_user_history(history_df, user_id):

    rows = history_df[
        history_df["user_id"] == user_id
    ]

    if len(rows) == 0:
        return None

    return rows.iloc[0]


def build_image_paths(image_string):

    paths = []

    if pd.isna(image_string):
        return paths

    for p in str(image_string).split(";"):

        p = p.strip()

        if not p:
            continue

        full_path = DATASET_DIR / p

        paths.append(
            str(full_path)
        )

    return paths


# =====================================================
# Main
# =====================================================

def main():

    print("\nLoading datasets...")

    logging.info("Loading datasets")

    claims_df = pd.read_csv(
        DATASET_DIR / "claims.csv"
    )

    history_df = pd.read_csv(
        DATASET_DIR / "user_history.csv"
    )

    requirements_df = pd.read_csv(
        DATASET_DIR / "evidence_requirements.csv"
    )

    print(
        f"Loaded {len(claims_df)} claims"
    )

    logging.info(
        f"Loaded {len(claims_df)} claims"
    )

    # TEMPORARY DEBUG MODE
    

    claim_agent = ClaimAgent()

    risk_agent = RiskAgent()

    evidence_agent = EvidenceAgent(
        requirements_df
    )

    vision_agent = VisionAgent()

    decision_agent = DecisionAgent()

    results = []

    total = len(claims_df)

    for idx, row in claims_df.iterrows():

        print(
            f"\n===================="
        )

        print(
            f"Processing "
            f"{idx + 1}/{total}"
        )

        logging.info(
            f"Processing Claim {idx+1}"
        )

        try:

            # --------------------------------
            # Claim Agent
            # --------------------------------

            claim = claim_agent.parse_claim(
                row["user_claim"],
                row["claim_object"]
            )

            print("\nCLAIM:")
            print(claim)

            logging.info(
                f"Claim: {claim}"
            )

            # --------------------------------
            # Risk Agent
            # --------------------------------

            history = get_user_history(
                history_df,
                row["user_id"]
            )

            if history is not None:

                risk = risk_agent.analyze(
                    history
                )

            else:

                risk = {
                    "risk_flags": []
                }

            print("\nRISK:")
            print(risk)

            logging.info(
                f"Risk: {risk}"
            )

            # --------------------------------
            # Evidence Agent
            # --------------------------------

            evidence = (
                evidence_agent
                .get_requirement(
                    row["claim_object"],
                    claim.get(
                        "issue_type",
                        "unknown"
                    )
                )
            )

            print("\nEVIDENCE:")
            print(evidence)

            logging.info(
                f"Evidence: {evidence}"
            )

            # --------------------------------
            # Images
            # --------------------------------

            image_paths = (
                build_image_paths(
                    row["image_paths"]
                )
            )

            print(
                "\nIMAGE PATHS:"
            )

            for img in image_paths:

                print(img)

            logging.info(
                f"Images: {image_paths}"
            )

            # --------------------------------
            # Vision Agent
            # --------------------------------

            vision = (
                vision_agent.analyze(
                    image_paths,
                    claim
                )
            )

            print("\nVISION:")
            print(vision)

            logging.info(
                f"Vision: {vision}"
            )

            # --------------------------------
            # Decision Agent
            # --------------------------------

            decision = (
                decision_agent.decide(
                    claim,
                    vision,
                    evidence,
                    risk
                )
            )

            print("\nDECISION:")
            print(decision)

            logging.info(
                f"Decision: {decision}"
            )

            output_row = {

                "user_id":
                row["user_id"],

                "image_paths":
                row["image_paths"],

                "user_claim":
                row["user_claim"],

                "claim_object":
                row["claim_object"],

                "evidence_standard_met":
                decision.get(
                    "evidence_standard_met",
                    False
                ),

                "evidence_standard_met_reason":
                decision.get(
                    "evidence_standard_met_reason",
                    ""
                ),

                "risk_flags":
                str(
                    decision.get(
                        "risk_flags",
                        []
                    )
                ),

                "issue_type":
                decision.get(
                    "issue_type",
                    "unknown"
                ),

                "object_part":
                decision.get(
                    "object_part",
                    "unknown"
                ),

                "claim_status":
                decision.get(
                    "claim_status",
                    "unknown"
                ),

                "claim_status_justification":
                decision.get(
                    "claim_status_justification",
                    ""
                ),

                "supporting_image_ids":
                str(
                    decision.get(
                        "supporting_image_ids",
                        []
                    )
                ),

                "valid_image":
                decision.get(
                    "valid_image",
                    False
                ),

                "severity":
                decision.get(
                    "severity",
                    "unknown"
                )
            }

            results.append(
                output_row
            )

            # --------------------------------
            # Checkpoint Save
            # --------------------------------

            checkpoint = pd.DataFrame(
                results
            )

            checkpoint.to_csv(
                BASE_DIR /
                "output_checkpoint.csv",
                index=False
            )

        except Exception as e:

            print(
                "\nERROR:"
            )

            print(e)

            traceback.print_exc()

            logging.error(
                traceback.format_exc()
            )

    # =================================================
    # Final Save
    # =================================================

    output_df = pd.DataFrame(
        results
    )

    output_df.to_csv(
        BASE_DIR /
        "output.csv",
        index=False
    )

    print(
        "\nSaved output.csv"
    )

    logging.info(
        "Saved output.csv"
    )


if __name__ == "__main__":
    main()
