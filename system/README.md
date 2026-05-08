# GEO Transformation System (v0)

Brand-agnostic pipeline: audit → diagnose → transform → validate.

## Usage

```bash
python pipeline.py --brand "Made In" --category "non-toxic cookware" --output-dir ../made_in
python pipeline.py --brand "LMNT" --category "hydration powder" --output-dir ../secondary_brand
```

Requires: GEMINI_API_KEY environment variable. Python package: google-genai.

## Pipeline Components (A through I)

| Component | Description |
|---|---|
| A: Auto-Audit | 17 grounded prompts (5 base, 5 attribute, 3 use_case, 2 competitor, 2 wildcard) |
| B: Auto-Diagnose | RP detection via compute_metrics + detect_rps from rp_detection.py |
| C: Format Selector | Maps primary RP to content format |
| D: Fact Collector | 3 grounded fact queries, detects mixed_portfolio_flag |
| E: Drafter | LLM content generation using format-specific template |
| F+G: Critique-Refine | Max 3 iterations, early exit on no critique items |
| H: Functional Validator | Closed-context grounded validation, max 5 iterations |
| I: Output Writer | Writes all output files to --output-dir |

## Output Files

| File | Contents |
|---|---|
| audit_data.json | Raw audit results (17 prompts, presence, position, brands, sources) |
| diagnosis.md | Detected RPs, metrics summary |
| facts.md | Collected brand facts with source attribution |
| transformed_content.md | Final transformed content |
| functional_validation.md | Validation result and iteration log |
| final_report.md | Full pipeline run report |

## RP Detection Rules (current thresholds)

| RP | Detection condition | Priority |
|---|---|---|
| RP1_INVERSE | base_rate > attribute_rate AND attribute_rate < 0.5 | 1 |
| RP1_STANDARD | attribute_rate > base_rate AND base_rate < 0.5 | 2 |
| RP2 | base_rate > 0 AND use_case_split (some present, some absent) | 3 |
| RP4 | competitor prompt ran AND competitor not present | 4 |
| RP5 | base_rate > 0 AND attribute_rate == 0.0 AND use_case_rate == 0.0 | 5 |
| RP3 | overall_rate < 0.5 AND source_top3_share > 0.6 | modifier only |

Note: RP2 fires only on split (some present, some absent in use_case). Total use_case absence (rate=0%) does not fire RP2. This is a known coverage gap. See phase3/phase3_debrief.md.

## RP-to-Format Mapping

| Primary RP | Content format |
|---|---|
| RP1_INVERSE | editorial_listicle_entry |
| RP1_STANDARD | category_positioning_article |
| RP2 | use_case_qa |
| RP4 | comparison_brief |
| RP5 | authority_depth_piece |
| None (fallback) | category_positioning_article |

## Known Limitations

This is a v0 system. Three documented limitations:

1. Functional validation is closed-context: transformed content is injected into the validation prompt. This tests content quality, not real-world deployment effectiveness. Both Made In and LMNT passed at position 1, iteration 1. This is expected given the closed-context design.

2. RP detection coverage gap: total use_case absence without split condition (LMNT case) fires no RP. The RP2 rule needs extension: `if base_rate > 0 and use_case_rate == 0.0` should also fire RP2.

3. RP labels describe patterns, not mechanisms. RP1_INVERSE correctly fired on Made In, but did not reveal that the mechanism was portfolio-ambiguity eligibility exclusion specifically on PFAS-label queries. Mechanism discovery requires a deeper per-brand audit (see phase3/made_in/deep_audit_runner.py).
