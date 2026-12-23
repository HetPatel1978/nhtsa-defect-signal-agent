# NHTSA Complaint Extraction Rules — Version 1

## Purpose

Define how the AI agent must extract structured information from NHTSA consumer complaint narratives.

These rules apply to both prompt variants and must not change after we inspect evaluation results.

## 1. Input

The agent receives one complaint-component record at a time.

Input fields:
- Complaint narrative
- Reported component
- Vehicle make, model, and model year

Do not provide recall campaign IDs, recall descriptions, or future recall outcomes.

## 2. Component Extraction

- Identify the component supported by the narrative.
- Use the source component as context, not proof.
- Do not invent component failures.
- Return `null` if the narrative does not identify an affected component.

## 3. Failure Mode Extraction

- Describe the observed failure using a short, specific phrase.
- Prefer observed behavior over assumed causes.
- Do not invent technical explanations.
- Return `null` if the failure cannot be identified.

Example:

Narrative: "The engine stopped while driving."

Correct: "Engine stalled while driving."

Incorrect: "Fuel pump failure caused engine shutdown."

The incorrect answer assumes a cause that the narrative does not establish.

## 4. Severity Classification

Apply the highest severity category supported by an explicitly reported event.

**CRITICAL**
- Reported death or serious injury.
- Reported vehicle fire involving occupants.

**HIGH**
- Reported crash without an explicitly critical outcome.
- Loss of braking or steering control while driving.
- Unexpected engine or propulsion shutdown in traffic.
- Vehicle fire without a reported critical outcome.
- Other explicitly described failures involving immediate danger to vehicle control or occupants.

**MODERATE**
- Functional malfunction with a plausible safety effect but no reported immediate danger or critical outcome.
- Examples include intermittent exterior lighting or a controllable vehicle malfunction.

**LOW**
- Minor malfunction with no reported safety impact.
- Examples include cosmetic defects and non-safety convenience failures.

**UNKNOWN**
- The narrative lacks enough information to classify severity.

Do not increase severity based only on hypothetical consequences or the existence of a later recall.

## 5. Crash and Injury Indicators

For both `crash_reported` and `injury_reported`:

- `true`: The narrative explicitly reports that the event occurred.
- `false`: The narrative explicitly states that it did not occur.
- `null`: The narrative does not establish whether it occurred.

Do not interpret missing information as `false`.

Validate these fields separately against structured NHTSA crash and injury data. Do not silently overwrite disagreements.

## 6. Evidence Quote

- Copy a short, exact passage from the narrative.
- The quote must directly support the extracted failure.
- The quote must be a contiguous substring of the original narrative.
- Do not paraphrase inside quotation fields.
- Return `null` if no supporting passage exists.
- Limit evidence quotes to 300 characters.

## 7. Output Requirements

Return a single JSON object that follows `agent_output_schema.json`.

Required fields:
- `component`
- `failure_mode`
- `severity`
- `crash_reported`
- `injury_reported`
- `evidence_quote`

Extract the primary supported failure for the current complaint-component record.

If several distinct failures occur, select the one most clearly supported by the source component and evidence. Do not combine unrelated failures into one invented explanation.

Do not add fields or explanatory text outside the JSON object.

## 8. Evaluation Integrity

- Apply identical extraction criteria to both prompt variants.
- Evaluate unsupported claims as extraction errors.
- Do not use recall descriptions during extraction.
- Do not change classifications after inspecting model performance.
- Record subsequent amendments in Git history.

The rules are fixed before the first LLM extraction experiment.