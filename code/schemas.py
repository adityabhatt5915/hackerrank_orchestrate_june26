from pydantic import BaseModel
from typing import List


class ClaimExtraction(BaseModel):

    object_type: str
    issue_type: str
    object_part: str


class VisionFinding(BaseModel):

    object_type: str

    issue_type: str

    object_part: str

    severity: str

    supporting_images: list

    risk_flags: list

    confidence: float


class DecisionResult(BaseModel):

    evidence_standard_met: bool

    evidence_standard_met_reason: str

    risk_flags: List[str]

    issue_type: str

    object_part: str

    claim_status: str

    claim_status_justification: str

    supporting_image_ids: List[str]

    valid_image: bool

    severity: str

class OutputRow(BaseModel):

    claim_id: str

    claim_status: str

    claim_status_justification: str

    issue_type: str

    object_part: str

    severity: str

    supporting_image_ids: list

    risk_flags: list

    evidence_standard_met: bool

    evidence_standard_met_reason: str

    valid_image: bool