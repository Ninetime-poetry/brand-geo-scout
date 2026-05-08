# Brand GEO Action Scout

A research prototype exploring per-brand suppression mechanisms in LLM-grounded search, and the intervention design required to address them.

Built as a technical interview prototype for GR0 digital marketing agency.

---

## Core Finding

A 53-probe deep audit of Made In (premium non-toxic cookware) revealed two verified suppression mechanisms. Each requires a structurally different intervention.

**Mechanism 1: Chemical label exclusion via portfolio ambiguity.**
Made In is absent on all 5 Teflon-framing queries and 6/7 PFAS-label variations, despite ranking position 3 on "non-toxic cookware with third-party testing." Root cause: Made In sells both PFAS-free lines (Stainless Clad, Carbon Steel, CeramiClad, Enameled Cast Iron) and a PTFE-based line (ProCoat). The brand's own safety documentation omits ProCoat from its PFAS testing claims, which propagates into third-party editorial coverage as a caveat ("Made In still manufactures some PTFE products"), which filters the brand from generic non-toxic recommendations. This is an entity-level disambiguation problem, not a content volume problem.

**Mechanism 2: Pool-identity mismatch.**
Made In is absent from all 8 family and diet use-case queries (0/4 family, 0/4 diet). The editorial sources that supply answers to these queries (bcpp.org, wellnessmama.com, naturalbabymama.com, nutritiontwins.com) do not have Made In content. Adding content to madeincookware.com does not solve a third-party editorial pool membership problem.

**A third candidate pattern was investigated and found to be Mechanism 1 in a different layer.**
13 queries showed madeincookware.com cited as a source with Made In absent from recommendations. The initial hypothesis (informational content register) was tested by direct page fetch and external editorial source check. The verified cause: the brand's safety documentation gap on ProCoat propagates into editorial caveats. See made_in/mechanism_3_verified.md for the full analysis.

---

## Two Interventions

| Mechanism | Intervention form | File |
|---|---|---|
| Chemical label exclusion | Sub-entity architecture + canonical citable text + non-stick collection page restructure | made_in/deliverables/mechanism_1_deliverable.md |
| Pool-identity mismatch | Source-targeting brief + ready-to-submit pitch entry | made_in/deliverables/mechanism_2_deliverable.md |

---

## Repo Structure

```
brand_geo_scout/
├── README.md                          This file
├── FINAL_REPORT.md                    Full analysis (10 sections)
│
├── made_in/                           Made In case study
│   ├── deep_audit.json               Raw data: 53 grounded probes
│   ├── audit_data.json               Raw data: 17-prompt v0 audit
│   ├── pattern_analysis.md           Cluster analysis, suppression mechanism discovery
│   ├── mechanism_3_verified.md       Root cause verification (collapses old Mechanism 3)
│   └── deliverables/
│       ├── mechanism_1_deliverable.md
│       ├── mechanism_2_deliverable.md
│       └── design_rationale.md       Intervention form selection and self-assessment
│
├── system/                            v0 brand-agnostic RP pipeline
│   ├── README.md                     Usage instructions
│   ├── pipeline.py                   Main A to I pipeline
│   ├── rp_detection.py               RP detection rules (standalone)
│   ├── format_mapping.md             RP-to-format mapping
│   └── critic_templates.md           Critique dimensions per RP
│
├── visuals/
│   ├── workflow_overview.png         Agentic pipeline diagram (1800x1200)
│   ├── cluster_split_chart.png       Made In cluster visibility chart (1400x1000)
│   └── pipeline_flow.png             High-level pipeline flow (1600x520)
│
├── scripts/
│   ├── deep_audit_runner.py          Script that ran the 53-probe Made In audit
│   ├── make_diagram.py               Generates workflow_overview.png
│   ├── make_cluster_chart.py         Generates cluster_split_chart.png
│   └── make_pipeline_flow.py         Generates pipeline_flow.png
│
└── archive/                          Superseded work and intermediate artifacts
    ├── NOTES.md                      What is here and why
    ├── mechanism_3_deliverable.md    Superseded register-shift deliverable
    ├── pipeline_artifacts/           v0 pipeline run outputs (Made In)
    ├── secondary_brand/              LMNT case (detection coverage gap example)
    ├── phase0/                       32-record cross-vertical baseline
    ├── phase1/                       Inductive RP framework development
    ├── phase2/                       Pre-case-study brand probing
    └── brand_selection/              Made In selection rationale
```

---

## Key Documents

| Document | What it contains |
|---|---|
| FINAL_REPORT.md | Full analysis: methodology, Made In case study, v0 system, AgentGEO comparison, roadmap, limitations |
| made_in/pattern_analysis.md | 53-probe cluster data, mechanism discovery, source-cited-but-brand-absent anomaly table |
| made_in/mechanism_3_verified.md | Verified root cause analysis: page fetches, control vs anomaly comparison, what the register hypothesis got wrong |
| made_in/deliverables/design_rationale.md | Intervention form selection logic, alternatives rejected, self-assessment |
| system/rp_detection.py | Quantitative RP detection rules (standalone, no API dependencies) |
| system/pipeline.py | Full brand-agnostic A to I transformation pipeline |

---

## Methodology

Two diagnostic layers:

**Layer 1 (deductive, automated):** 17-prompt RP-based audit applies a pre-defined 5-pattern taxonomy to new brand data. Runs in under 10 minutes. Identifies which RP pattern applies or flags coverage gaps.

**Layer 2 (inductive, targeted):** 53-probe deep audit with no prior framework commitment. Clusters probes by query type after results are collected. Lets patterns emerge from brand-specific data. Identifies suppression mechanisms at the level required for intervention design.

The RP framework provides vocabulary for naming patterns. The deep audit reveals mechanisms. Intervention design requires mechanisms, not just pattern names.

---

## v0 Pipeline: Run Any Brand

```bash
python system/pipeline.py \
  --brand "Your Brand" \
  --category "your category" \
  --output-dir output/your_brand
```

Requires: GEMINI_API_KEY environment variable. Python package: google-genai.

---

## Related Work

AgentGEO (Tian et al., arXiv:2603.09296) introduces a document-level citation failure taxonomy and automated repair system. This project operates at the brand level across a query space rather than at the document level for a single query. The distinction: a brand can have all its pages indexed and cited as background context while never appearing in a recommendation list. Mechanism 1 in this project confirms this: madeincookware.com is a grounding source in 21 instances across the 13 anomaly queries; Made In is cited in none of them. See FINAL_REPORT.md Section 6 for a detailed comparison.
