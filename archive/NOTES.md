# Archive

This folder contains intermediate work, deprecated deliverables, and v0 pipeline run artifacts. Nothing here is part of the project's main findings.

## Contents

**mechanism_3_deliverable.md**
The original Mechanism 3 deliverable (before/after page rewrites, six-principle register-shift checklist). Superseded by made_in/mechanism_3_verified.md, which found the register hypothesis was incorrect. The non-stick collection page rewrite (Rewrite 2 in this file) is the one component with verified mechanism support; its corrected framing is in made_in/deliverables/mechanism_1_deliverable.md.

**pipeline_artifacts/**
Output files from the v0 pipeline run on Made In: diagnosis.md, facts.md, transformed_content.md, functional_validation.md, iteration_log.md, and their raw JSON counterparts. These are what the automated pipeline produced. The deep audit work (made_in/deep_audit.json, made_in/pattern_analysis.md) supersedes these as the primary Made In analysis.

**secondary_brand/**
v0 pipeline run on LMNT (hydration powder). The LMNT run surfaced a detection coverage gap (total use_case absence without split condition fires no RP rule). The run produced content but with fallback format. Documented in FINAL_REPORT.md Section 4.4.

**phase0/**
32-record cross-vertical baseline audit from the project's first phase. Three verticals: cookware, beverages, supplements. Raw triage data and analysis. Provided the inductive basis for the 5 RP framework.

**phase1/**
Inductive RP framework development. Includes phase1_inductive_patterns.md (the five-pattern taxonomy), reconciliation notes, and brand selection criteria. The RP framework is summarized in FINAL_REPORT.md Section 2.2 and operationalized in system/rp_detection.py.

**phase2/**
Pre-Made In brand probing and pattern analysis. Vulnerability heatmap, cross-anchor probes, source probes. This was the intermediate exploratory phase before the Made In case study was formalized.

**brand_selection/**
Made In selection rationale and probe results used to evaluate candidate brands for the primary case study.

**run_*.py**
Utility scripts used during development: run_phase0.py, run_phase2.py, run_brand_probes.py.
