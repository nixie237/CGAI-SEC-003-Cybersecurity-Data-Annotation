# ANNOTATOR ONBOARDING MANUAL — CGAI-SEC-003
Version: v1.0  |  Issued: 2026-12-11  |  Owner: CyberGuard AI Project Manager

## 1. Welcome
You are engaged as ANNOTATOR-001 on Project CGAI-SEC-003. This project produces 300 synthetic cybersecurity incident records annotated across a fixed taxonomy. All records are fictional. All organisations are fictional. No real victim data is present.

## 2. Scope of Work
- 30 calibration records (CAL-001 through CAL-030)
- 270 production records (BATCHA-001 to BATCHA-090, BATCHB-001 to BATCHB-090, BATCHC-001 to BATCHC-090)

## 3. Your Responsibilities
1. Annotate every record using the 16-field schema in 04_Original_Datasets\schema.csv
2. Populate every required field
3. Quote evidence spans verbatim from the incident_description
4. Write a 1–3 sentence rationale per record (<=60 words)
5. Submit batch files in CSV format
6. Do not open answer keys until a batch is complete

## 4. Quality Thresholds
- Field completeness: 100%
- Evidence span exact substring match: >=95%
- Rationale present: 100%
- T12 mutual exclusion respected: 100%

## 5. Tooling
- Primary tool: Label Studio (free) with 05_Label_Studio\label_config.xml
- Fallback: spreadsheet editing directly in the schema CSV
- Analysis: Python 3.10+ with pandas, numpy, matplotlib, scikit-learn

## 6. Data Handling
- Do not paste records into public forums or unapproved AI tools
- Store files only in the project folder
- Do not introduce real personal data

## 7. Workflow
Calibration -> Batch A -> Batch B -> Batch C -> QA -> Agreement analysis -> Final report

## 8. Submission
Name your output files:
- 06_Completed_Annotations\calibration_annotations.csv
- 06_Completed_Annotations\batch_A_annotations.csv
- 06_Completed_Annotations\batch_B_annotations.csv
- 06_Completed_Annotations\batch_C_annotations.csv

## 9. Contact
Escalate to the Project Manager for any guideline ambiguity; do not silently choose a rule.
