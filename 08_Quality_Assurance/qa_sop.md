# QUALITY ASSURANCE SOP — CGAI-SEC-003
Version: v1.0

## QA Checks Per Batch
1. Field completeness
2. Valid label values per schema.csv
3. Evidence span is exact substring of incident_description
4. No record has T12 combined with any other T-code
5. Rationale present and <=60 words
6. Multi-value fields use semicolon without spaces
7. Severity label consistent with text evidence (spot-check 20%)

## Metrics Reported
- Records received
- Records annotated
- Records reviewed
- Errors identified
- Errors corrected
- Unresolved records
- Field completeness %
- Evidence span match %
- Agreement with reference key (protected)

## Acceptance Criteria
- Field completeness = 100%
- Evidence span match >= 95%
- Zero invalid labels
- Zero T12 combined with other categories

## Reporting
Produce 08_Quality_Assurance\qa_report.md after each batch.
