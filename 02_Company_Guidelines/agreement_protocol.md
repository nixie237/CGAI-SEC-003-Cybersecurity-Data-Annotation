# INDEPENDENT ANNOTATION AND AGREEMENT PROTOCOL
Version: v1.0

## Purpose
Measure how consistently two annotators apply the taxonomy to the same records.

## Annotator Profiles
- ANNOTATOR-001: human annotator (you)
- AI-SIM-001: simulated annotator (AI-generated for training purposes only)

## Rules
1. Each annotator works independently on the same record set.
2. Neither annotator sees the other's work until both files are locked.
3. Simulated AI annotators must be labelled AI-SIM-XXX in annotator_id.
4. Do not describe AI-simulated agreement as human inter-annotator agreement.

## Metrics
- Raw agreement: proportion of identical labels
- Cohen's kappa (two annotators, categorical): chance-corrected agreement
- Fleiss' kappa (three or more annotators)
- Krippendorff's alpha (when missing labels exist)

## Limitations
- Cohen kappa assumes exactly two raters and no missing labels
- Fleiss kappa assumes balanced raters per item
- Alpha is more flexible but interpretation thresholds vary

## Files
- 07_Independent_Annotations\independent_annotations.csv
- 09_Inter_Annotator_Agreement\agreement_report.md
