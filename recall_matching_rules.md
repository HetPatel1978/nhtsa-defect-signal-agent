# Recall Matching Rules — Version 1

## Purpose

Define how NHTSA recall campaigns will be matched to vehicle complaints before running the defect-detection backtest.

## 1. Vehicle Scope

Include Toyota and Honda passenger cars, SUVs, minivans, and pickup trucks.

Exclude motorcycles, equipment-only recalls, and vehicles sold under other makes such as Acura and Lexus.

Include Toyota vehicles recalled by regional Toyota distributors when the affected vehicle make is Toyota.

## 2. Historical Eligibility

- Recall report date: July 1, 2021, through December 31, 2024.
- Use the 18-month historical window defined in `evaluation_protocol.md`.
- Select up to 15 eligible campaigns in chronological order, breaking ties by campaign ID.
- Exclude campaigns only when they fail the documented scope or eligibility rules.
- Record each exclusion and its reason.
- Never select campaigns based on agent detection performance or complaint volume.

## 3. Vehicle Matching

A complaint matches an affected vehicle only when:

- Vehicle make matches.
- Vehicle model matches an explicitly affected model.
- Vehicle model year falls within the affected model-year range.

Treat separately named variants as distinct unless the recall explicitly covers them or a documented alias is verified.

Represent a recall affecting multiple models or years with separate vehicle-scope records linked to the same campaign ID.

## 4. Defect Matching

Vehicle matching alone does not establish defect matching.

A matching alert must also concern the recall's affected component family and compatible failure mode.

Document component mappings and failure-mode definitions before scoring any alert.

Do not use recall descriptions to generate historical alerts.

## 5. Temporal Restrictions

- Use only complaints available by the simulated alert date.
- The alert must precede the recall report date.
- Do not use post-recall information to make an earlier detection decision.
- Do not exclude recalls because the system fails to generate an alert.

## 6. Evaluation Integrity

- Freeze matching rules before backtesting.
- Keep recall information separate from the detection agent's inputs.
- Record uncertain matches.
- Report unmatched recalls as missed detections when they meet eligibility rules.
- Preserve this document and all later amendments in Git history.

This document clarifies matching and vehicle eligibility. It does not change the existing alert thresholds or judge criteria.

The previously specified pre-2020 development-data requirement remains unresolved and must be addressed before running the evaluation.
