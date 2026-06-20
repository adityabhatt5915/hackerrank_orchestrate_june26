# RULES.md

# Multi-Modal Damage Claim Verification System

## Project Goal

Build a multi-modal claim verification system that determines whether submitted image evidence supports, contradicts, or provides insufficient information for a damage claim.

The system uses:

* Claim Conversation
* Submitted Images
* User History
* Evidence Requirements

to generate a structured claim assessment.

---

# Core Principles

## 1. Images Are the Primary Source of Truth

The submitted images always have higher priority than:

* User conversation
* User history
* Previous claims

If visual evidence clearly contradicts the claim, the claim must not be marked as supported.

Example:

Claim:
"Front bumper scratch"

Image:
Visible dent

Result:
Contradicted

---

## 2. User History Is Only Risk Context

User history may:

* Add risk flags
* Trigger manual review
* Increase suspicion score

User history must NEVER override clear visual evidence.

Example:

User history:
Many prior rejected claims

Images:
Clearly show windshield shatter

Result:
Supported
Risk Flag:
user_history_risk

---

## 3. Evidence Requirements Must Be Checked

Each claim must be evaluated against evidence requirements.

The system must verify:

* Claimed object visible
* Claimed part visible
* Claimed damage visible

If visibility is insufficient:

Result:
not_enough_information

---

## 4. No Hardcoded Answers

The system must not:

* Hardcode claim IDs
* Hardcode image names
* Hardcode expected outputs
* Hardcode dataset-specific logic

All decisions must be generated dynamically.

---

# Supported Objects

The system currently supports:

* car
* laptop
* package

Unknown object types should be handled safely.

---

# Supported Damage Types

Allowed issue types:

* dent
* scratch
* crack
* glass_shatter
* broken_part
* missing_part
* torn_packaging
* crushed_packaging
* water_damage
* stain
* unknown

---

# Decision Rules

## Supported

A claim is supported when:

* Damage exists
* Damage type matches
* Object part matches
* Evidence quality is sufficient

Example:

Claim:
Dent on hood

Image:
Dent on hood

Result:
supported

---

## Contradicted

A claim is contradicted when:

* Damage type differs

or

* Claimed part differs

Example:

Claim:
Scratch on door

Image:
Dent on door

Result:
contradicted

---

## Not Enough Information

A claim lacks sufficient information when:

* Claimed object not visible
* Claimed part not visible
* Image quality too poor
* Damage cannot be verified

Example:

Claim:
Broken side mirror

Image:
Blurry vehicle photo

Result:
not_enough_information

---

# Risk Flag Rules

Possible risk flags:

* user_history_risk
* manual_review_required
* blurry_image
* image_blurry
* low_light_or_glare
* claim_unsupported_by_images
* missing_image

Risk flags do not directly change claim status.

---

# Severity Rules

Severity levels:

## Low

Minor cosmetic damage:

* light scratch
* small stain

## Medium

Moderate damage:

* visible dent
* cracked panel
* broken component

## High

Major damage:

* shattered glass
* severe structural damage
* crushed package

## Unknown

Damage severity cannot be determined.

---

# Agent Responsibilities

## ClaimAgent

Extract:

* object_type
* issue_type
* object_part

Input:

* user conversation

Output:

Structured claim

---

## VisionAgent

Analyze images.

Detect:

* object type
* issue type
* object part
* severity
* image quality

Output:

Visual evidence assessment

---

## RiskAgent

Analyze:

* claim history
* rejection history
* fraud indicators

Output:

Risk flags

---

## EvidenceAgent

Verify evidence requirements.

Output:

Evidence standards

---

## DecisionAgent

Combine:

* ClaimAgent output
* VisionAgent output
* RiskAgent output
* EvidenceAgent output

Generate final decision.

---

# Cost Optimization Rules

To minimize API cost:

1. Cache every Gemini response.
2. Reuse cached image analyses.
3. Avoid duplicate requests.
4. Batch image analysis when possible.
5. Skip already processed claims.
6. Save checkpoints after each claim.

---

# Provider Architecture

The system supports provider abstraction.

Current:

* Gemini

Future:

* Anthropic Claude

Provider selection is automatic through ProviderFactory.

Example:

GEMINI_API_KEY present:
→ GeminiProvider

ANTHROPIC_API_KEY present:
→ AnthropicProvider

No code changes required.

---

# Reliability Rules

The pipeline must never crash because of:

* Missing image
* Missing history
* Missing evidence
* Empty claim fields
* API failure

Safe defaults must always be returned.

---

# Evaluation Rules

Metrics:

* Pipeline Success Rate
* Claim Status Distribution
* Severity Distribution
* Risk Detection Statistics
* Reliability Metrics

The evaluation process must be reproducible.

---

# Logging Rules

All processing steps must be logged.

Required logs:

* Claim Parsing
* Risk Analysis
* Evidence Validation
* Vision Analysis
* Decision Generation
* CSV Export
* Errors

Output:

logs/log.txt

---

# Submission Requirements

Generated files:

* output.csv
* log.txt

Code package must exclude:

* dataset/
* virtualenv/
* node_modules/
* cache artifacts

Only source code should be submitted.

---

# Final System Objective

Given:

* Images
* Conversation
* User History
* Evidence Requirements

Produce:

* Supported
* Contradicted
* Not Enough Information

with explainable reasoning, supporting image IDs, severity assessment, and risk indicators while treating images as the primary source of truth.
