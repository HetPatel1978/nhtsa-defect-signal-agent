# Component and Failure-Mode Matching — Version 1

## Purpose

Define how complaint components and failure modes will be compared with recall defects during historical evaluation.

## Matching Criteria

A complaint-based alert matches a recall only when:

1. The vehicle make, model, and model year match the documented recall scope.
2. The component classification matches, or the complaint narrative provides explicit evidence of the affected subsystem.
3. The extracted failure mode is compatible with the specific failure described by the recall.

Broad component agreement alone is insufficient.

## Component Rules

- Preserve original NHTSA component labels.
- Do not automatically equate ELECTRICAL SYSTEM with EXTERIOR LIGHTING.
- Do not treat UNKNOWN OR OTHER as a component match without specific narrative evidence.
- Do not infer component equivalence from complaint counts.
- Record all component normalization decisions.

## Failure-Mode Rules

- Require a specific, evidence-supported failure mechanism.
- Generic labels such as "electrical problem" or "engine issue" are insufficient for defect matching.
- Treat unsupported or ambiguous matches as unmatched.
- Do not use recall outcomes to change extracted complaint labels.

## Temporal Controls

- Historical alerts must use only complaints available before the simulated decision date.
- Recall descriptions may be used for evaluation matching but not for generating alerts.
- Deduplicate supporting complaints using ODINO.
- Apply these criteria consistently to every eligible campaign.

## Evaluation Integrity

These rules were specified after exploratory component-count inspection but before historical alert scoring.

Do not revise the rules based on detection performance. Record any future amendments separately.