# PRESENTATION OUTLINE — CGAI-SEC-003 (20 slides)

Slide 1  — Title
  Cybersecurity Incident Classification and Threat Intelligence Data Annotation
  Synthetic Dataset Development and QA Study
  Author | 2026

Slide 2  — Company Simulation Overview
  CyberGuard AI (fictional) | Project CGAI-SEC-003 | 300 synthetic records

Slide 3  — Problem
  AI systems need structured, human-reviewed cybersecurity training data

Slide 4  — Objectives
  12-category threat taxonomy + severity + evidence spans + QA + agreement

Slide 5  — Dataset Design
  30 calibration + 90 + 90 + 90 production

Slide 6  — Annotation Taxonomy
  Table: T01–T12, SEV-1–4, intent, status, assets, actions

Slide 7  — Annotation Workflow
  Read -> classify -> quote evidence -> rate -> recommend -> rationale

Slide 8  — Label Studio Interface
  Screenshot of the config

Slide 9  — Sample Annotated Record
  One BATCH record fully annotated

Slide 10 — Multi-Annotator Methodology
  ANNOTATOR-001 (human) + AI-SIM-001 (simulated)

Slide 11 — Quality Assurance
  Field completeness, evidence match, invalid labels

Slide 12 — Agreement Analysis
  Raw agreement, Cohen kappa, Fleiss kappa, Krippendorff alpha

Slide 13 — Adjudication
  Sample disagreements and resolutions

Slide 14 — Dataset Findings: Threat Distribution
  Chart from analysis.py

Slide 15 — Dataset Findings: Severity & Intent
  Charts

Slide 16 — Challenges
  Ambiguous phishing vs. credential compromise, evidence span selection

Slide 17 — Lessons Learned
  Taxonomy discipline, evidence-first annotation, explicit uncertainty

Slide 18 — Limitations
  Synthetic-only, custom taxonomy, one human annotator

Slide 19 — Final Deliverables
  List of 20 deliverables

Slide 20 — Q&A / Thank you
