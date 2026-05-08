# Brand GEO Action Scout: Final Report

**Project:** Per-brand suppression mechanism discovery and layered GEO intervention design  
**Primary case:** Made In (non-toxic cookware)  
**Secondary case:** LMNT (hydration powder)  
**Date:** 2026-05-07

---

## 1. Executive Summary

Three findings define this project. First: per-brand deep auditing (50+ query probes per brand, no prior framework commitment) surfaces sharper and more actionable mechanism-level diagnoses than framework-first RP-based detection. The 17-prompt RP audit of Made In correctly identified RP1_INVERSE but described only the surface pattern. The 53-probe deep audit revealed two verified structural mechanisms, each requiring a different intervention form. A third candidate pattern (source cited but brand absent) was investigated post-hoc and found to be Mechanism 1 manifesting in the source layer, not a separate structural problem. Second: Made In's visibility failures are not one problem. They are two structurally separate problems: portfolio ambiguity causing eligibility exclusion on chemical-label queries, and absence from the health-advocacy editorial pool. No single content intervention addresses both. Third: GEO transformation is not content generation. It is layered intervention design across entity architecture and editorial pool membership. These two layers operate on different parts of the LLM retrieval chain and cannot be substituted for one another.

---

## 2. Project Overview and Methodology

### 2.1 Phase 0: Baseline Observation (32 Records)

The project began with a 32-record manual audit across three verticals: cookware, beverages, and supplements. Prompts were run against Gemini 2.5 Flash with Google Search grounding. Each record captured: brand presence (yes/no), position in the response list, brands mentioned, and source URLs.

Patterns observed, without imposing a framework:
- Some brands appeared on broad category queries but disappeared on attribute-filtered versions
- Some brands appeared on attribute queries but not broad ones
- Some brands appeared on some use-case framings but not others
- Some brands appeared in "alternatives to [competitor]" queries but not in generic lists
- Some brands appeared consistently regardless of framing
- A small set of sources accounted for a disproportionate share of all brand citations

These observations were raw. No mechanism was posited at this stage.

### 2.2 Phase 1: Inductive RP Framework

Phase 1 clustered the Phase 0 observations into five retrieval failure patterns (RPs). This was an inductive exercise: the patterns emerged from the data, not from a pre-existing GEO taxonomy.

| Pattern | Description |
|---|---|
| RP1 Standard | Brand does better on attribute-filtered queries than generic ones. Indexed under specific attributes but not the generic category label. |
| RP1 Inverse | Brand does better on generic queries than attribute-filtered ones. Has category-level presence but fails on specific attribute queries. |
| RP2 | Brand present in some use-case contexts, absent in others. Different query pools retrieve different brand sets. |
| RP3 (modifier) | High source concentration: top 3 sources account for more than 60% of all citations. Not a primary pattern driver, but a structural condition that amplifies other failures. |
| RP4 | Brand absent from "alternatives to [top competitor]" queries. Not in the comparison ecosystem. |
| RP5 | Brand present at the generic level but drops to zero on specific queries. Lacks indexed content depth to survive query specificity. |

These five patterns formed the diagnostic vocabulary for the v0 pipeline built in Phase 3.

### 2.3 Phase 3: v0 RP-Based Pipeline

Phase 3 built a brand-agnostic transformation system. Input: brand name and category. Output: transformed content validated against a target query.

Pipeline components:
- A: Auto-Audit (17 grounded prompts: 5 base, 5 attribute, 3 use_case, 2 competitor, 2 wildcard)
- B: Auto-Diagnose (RP detection using compute_metrics and detect_rps)
- C: Format Selector (RP-to-format mapping)
- D: Fact Collector (3 grounded fact-gathering queries)
- E: Drafter (LLM content generation using format template)
- F+G: Critique-Refine Loop (maximum 3 iterations, early exit on no critique items)
- H: Functional Validator (closed-context grounded validation, maximum 5 iterations)
- I: Output Writer

The RP detection rules used relative comparison thresholds after a threshold-fix during development:

```
RP1_INVERSE: base_rate > attribute_rate AND attribute_rate < 0.5
RP1_STANDARD: attribute_rate > base_rate AND base_rate < 0.5
RP2: base_rate > 0 AND use_case_split (some use_case present, some absent)
RP3: overall_rate < 0.5 AND source_top3_share > 0.6
RP4: competitor prompt ran AND competitor not present
RP5: base_rate > 0 AND attribute_rate == 0.0 AND use_case_rate == 0.0
```

### 2.4 Methodology Evolution: Deductive to Inductive

The v0 pipeline is deductive: it applies a pre-defined taxonomy to new brand data. This works when the brand's failure pattern fits one of the five RPs. The LMNT case immediately exposed the limits: use_case_rate=0% with no split condition (all use_case prompts absent, not some) fires zero RP rules. A real coverage gap with no detection.

More importantly, even when the RP fires correctly, it describes a surface pattern rather than a mechanism. RP1_INVERSE correctly fired on Made In (base=40%, attribute=20%). But "attribute-filtered queries suppress Made In" does not explain why "PFAS-free cookware sets" returns Made In at position 10 while "PTFE-free nonstick pans" returns absent, while "non-toxic cookware with third-party testing" returns Made In at position 3. These are all attribute-type queries. The RP label aggregates them into one number.

The deep audit started from no framework commitment. Fifty-three probes. No pre-assigned cluster labels during prompt design (clusters were assigned as probe categories, not as expected patterns). The question was: where does Made In systematically disappear, and what do those disappearances share?

The result was three structurally distinct mechanisms, each requiring a different intervention form. The RP framework provided useful vocabulary for naming what was found, but did not constrain what could be found. This is the evolution: deductive detection as triage, inductive per-brand discovery as the real diagnostic.

---

## 3. Made In Case Study

### 3.1 Deep Audit: Cluster Data

53 probes were run across 11 query cluster types. Each probe was a grounded Gemini API call with Google Search, followed by LLM brand extraction. Presence and position were recorded for each probe.

**Results by cluster:**

| Cluster | Probes | Present | Rate | Position range |
|---|---|---|---|---|
| trust_framing | 4 | 3 | 75% | pos=3 to pos=11 |
| material_specific | 5 | 3 | 60% | pos=1 to pos=6 |
| generic_category | 5 | 3 | 60% | pos=4 to pos=7 |
| use_case_cooking | 5 | 3 | 60% | pos=1 to pos=10 |
| other_attribute | 8 | 2 | 25% | pos=2 only |
| pfas_label | 7 | 1 | 14% | pos=10 only |
| teflon_framing | 5 | 0 | 0% | — |
| use_case_family | 4 | 0 | 0% | — |
| use_case_diet | 4 | 0 | 0% | — |
| value_framing | 3 | 0 | 0% | — |
| discovery | 3 | 0 | 0% | — |
| **Total** | **53** | **16** | **30%** | |

**The sharp split:** five clusters are at 0% and four clusters are at 60-75%. The variance across clusters is not noise. It reflects structural separation between query contexts that retrieve Made In and query contexts that do not.

**Selected probe results (high signal):**

| Query | Presence | Position | Key brands present |
|---|---|---|---|
| non-toxic cookware with third-party testing | Yes | 3 | Caraway, Xtrema, Made In, GreenPan |
| PFAS-free cookware sets | Yes | 10 | Caraway, GreenPan, Our Place, Xtrema (positions 1-4) |
| PFOA-free cookware | No | — | Teflon, GenX (definitional sources only) |
| PTFE-free nonstick pans | No | — | GreenPan, All-Clad, Caraway, Calphalon |
| cookware without forever chemicals | No | — | Caraway, GreenPan, Xtrema, Lodge |
| best carbon steel skillet | Yes | 1 | Made In, ChopChop USA, Mauviel, de Buyer |
| non-toxic pan for cooking eggs | Yes | 1 | Made In, Caraway, GreenPan |
| safe cookware for families with young children | No | — | GreenPan, Teflon |
| non-toxic cookware for new parents | No | — | (0 brands cited; 29 sources) |
| cookware recommended by nutritionists | No | — | Le Creuset, Lodge, Xtrema, Caraway |

**Source-cited-but-brand-absent count:** In 11 queries where Made In is absent, madeincookware.com appears as a grounding source. The site is indexed and read. The brand is not synthesized into the recommendation list.

### 3.2 Two Verified Suppression Mechanisms

#### 3.2.1 Mechanism 1: Chemical Label Exclusion

**Observation:** Made In lands position 3 on "non-toxic cookware with third-party testing." It is absent on 6/7 PFAS-label variations: "PFOA-free cookware," "PTFE-free nonstick pans," "cookware without forever chemicals," "no PFAS no PFOA cookware," "cookware safe from fluorinated chemicals," and "per- and polyfluoroalkyl substance free cookware." The only PFAS-label hit is "PFAS-free cookware sets" at position 10.

The gradient is sharp: testing-evidence framing retrieves Made In at position 3. Chemical-label-first framing retrieves Made In at position 10 or not at all.

**Mechanism:** Made In sells both PFAS-free lines (Stainless Clad, Carbon Steel, CeramiClad, Enameled Cast Iron, all Light Labs certified) and a PTFE-based line (ProCoat Non-Stick). When a query uses PTFE-free or Teflon-free language as an eligibility criterion, the LLM encounters a brand with internally contradictory PTFE status. The ambiguity is resolved by exclusion. Brands with unambiguous full-line PTFE-free status (Caraway, GreenPan) receive the citation.

When the query uses testing-evidence framing, the eligibility criterion shifts from "is this brand PTFE-free?" to "does this brand test for PFAS?" Made In does test for PFAS, unambiguously. Hence the different retrieval outcome.

This is not a content volume problem. It is an entity-level eligibility disambiguation problem.

#### 3.2.2 Mechanism 2: Pool-Identity Mismatch

**Observation:** Made In is absent from all four use_case_family probes and all four use_case_diet probes. The sources that supply answers to these queries are structurally different from the sources that supply answers to the cooking and generic queries where Made In appears.

Family/pregnancy/nutrition query sources: bcpp.org, wellnessmama.com, naturalbabymama.com, thefooddoula.com, brainhealthfrombirth.com, everydayhealth.com, nutritiontwins.com, amymyersmd.com.

Performance/generic query sources: organicauthority.com, thekitchn.com, foodnetwork.com, leafscore.com, homesandgardens.com.

These are distinct editorial pools with minimal overlap. Made In has presence in the performance pool and zero presence in the health-advocacy pool.

**Mechanism:** Made In's primary brand identity is "professional quality cookware," not "safe cookware for health-protective contexts." The homepage leads with "Professional-Quality Cookware." The Stainless Clad and Carbon Steel collection pages lead with performance framing. Health-advocacy sources and parenting publishers do not cover Made In because Made In has not positioned itself in those contexts or submitted to those editorial outlets.

Adding content to madeincookware.com does not solve this. The LLM already indexes madeincookware.com (Mechanism 3). The gap is that Made In has no presence in the sources the LLM uses to answer health-protective cookware queries.

#### 3.2.3 Initial Candidate: Source-Cited but Brand-Absent (Investigated and Collapsed into Mechanism 1)

**Initial observation:** madeincookware.com appeared as a grounding source in 13 queries where Made In was absent. The initial hypothesis was that this reflected an informational content register on the site: content that explains the category but does not assert the brand as the answer.

**Post-hoc verification:** Direct page fetches from madeincookware.com and a spot-check of one editorial source (leafscore.com) produced a different finding. Full analysis is in made_in/mechanism_3_verified.md.

The actual mechanism has two traceable components, both rooted in ProCoat:

First: madeincookware.com's safety blog post ("The Data Behind Made In's Non Toxic, Clean, and Healthy Cookware") names five PFAS-tested product lines: Stainless Clad, CeramiClad, Carbon Steel, Enameled Cast Iron, and Plateware. ProCoat is absent from this list. The brand's own safety documentation signals that ProCoat is not in the PFAS-free category.

Second: this omission propagates outward. leafscore.com, a grounding source in the "best non-toxic cookware" audit query, recommends Made In CeramiClad at position 1 but includes the caveat "Made In still manufactures some PTFE products." All seven brands Gemini cited for that query are fully PTFE-free with no caveat.

**Conclusion:** The "source cited, brand absent" pattern is not a third structural mechanism. It is Mechanism 1 manifesting in the source layer. The portfolio ambiguity originates in Made In's product lineup, is reflected in the brand's own safety documentation (ProCoat excluded from PFAS testing claims), propagates into editorial coverage as a caveat, and filters the brand out of generic non-toxic recommendations.

Made In's safety blog posts have clear positioning language. The register hypothesis was wrong as a primary explanation. The verified cause is that the brand's content accurately reflects a portfolio containing a PTFE product, and that accuracy prevents citation on PTFE-free and generic non-toxic queries.

**One valid site-level fix surfaced by the investigation:** The non-stick collection page groups ProCoat and CeramiClad under one label with no chemical distinction. Separating them explicitly is a Mechanism 1 fix. It removes the primary mixed-portfolio signal from Made In's most-indexed non-stick page. This is addressed in Section 3.3.1 below.

### 3.3 Two Core Interventions

#### 3.3.1 Mechanism 1: Sub-Entity Architecture

**Form:** Entity architecture specification with canonical citable text.

**Why this form:** The problem is at the entity level. Adding more content claiming "Made In is PFAS-free" does not resolve the brand's eligibility ambiguity on PTFE-label queries because the LLM already knows Made In also has PTFE products. The fix is to define a named sub-entity (Made In PFAS-Free Lines) that is unambiguously PTFE-free, with a consistent name, bounded product scope, and verifiable properties.

**Entity definition (from mechanism_1_deliverable.md):**

| Product Line | Material | PFAS-Free | Testing |
|---|---|---|---|
| Made In Stainless Clad | 5-ply stainless/aluminum | Yes | Light Labs |
| Made In Carbon Steel | 99% iron, 1% carbon | Yes | Light Labs |
| Made In CeramiClad Non-Stick | Ceramic coating on 5-ply base | Yes | Light Labs |
| Made In Enameled Cast Iron | Porcelain enamel over cast iron | Yes | Light Labs |
| Made In ProCoat Non-Stick | PTFE-based coating | No (excluded) | N/A |

**Canonical one-sentence citable statement:**

"Made In's Stainless Clad, Carbon Steel, CeramiClad, and Enameled Cast Iron cookware are independently verified free of PFAS, PTFE, PFOA, lead, cadmium, and BPA by Light Labs testing."

**Expected retrieval change:** Consistent use of this entity definition across third-party editorial sources should move Made In from absent to present on "PFOA-free cookware," "PTFE-free nonstick pans," and "cookware without forever chemicals." Position improvement on "PFAS-free cookware sets" (currently pos=10) toward pos=3-6 as citation density builds.

**Site-level supplement (from mechanism_3_verified.md):** The non-stick collection page at madeincookware.com groups ProCoat, CeramiClad, Carbon Steel, and Enameled Cast Iron under one heading with no chemical safety differentiation. Restructuring this page to separate PFAS-free products from ProCoat explicitly removes the primary mixed-portfolio signal from the brand's most-indexed non-stick content. This is a site-level complement to the entity architecture work, addressing the same root cause at the on-site content layer.

#### 3.3.2 Mechanism 2: Source-Targeting Outreach Brief

**Form:** Source map with pitch strategy by source type, plus one full ready-to-submit brand entry.

**Why this form:** Content on madeincookware.com does not solve a third-party editorial pool membership problem. The LLM already indexes madeincookware.com. The gap is that Made In is not cited in the sources the LLM uses for family and nutrition queries. The fix requires Made In content to appear in those specific sources.

**Source map (top-priority targets):**

| Source | Query clusters owned | Source type | Pitch approach |
|---|---|---|---|
| wellnessmama.com | families, new parents, everyday use | Parenting/wellness | Submit family-framing brand entry with Light Labs data |
| bcpp.org | BPA-free, lead-free, cadmium-free, families | Health advocacy NGO | Provide Light Labs test data as research contribution |
| naturalbabymama.com | new parents, heavy metal free | Parenting niche | Submit infant-safety framing product recommendation |
| thefooddoula.com | new parents, pregnancy-safe | Pregnancy/birth niche | Submit pregnancy-safety framing entry |
| nutritiontwins.com | nutritionists, health-conscious | Registered dietitian | Lead with test data, not brand marketing |
| everydayhealth.com | health-conscious, nutritionists | Large health publisher | Expert-reviewed submission with Light Labs citation |

Pitch strategy by source type: health advocacy and clinical sources (bcpp.org, nutritiontwins.com, amymyersmd.com) require evidence-first framing, specifically Light Labs test results presented as data. Parenting sources (wellnessmama.com, naturalbabymama.com) require family-safety framing that connects the testing credential to the reader's specific concern (prenatal exposure, infant safety). Lifestyle sources (healthierhomes.com, mindfulmomma.com) require the "no technique compromise" differentiator (PFAS-free cookware without switching to specialty materials).

The full wellnessmama.com ready-to-submit entry is in mechanism_2_deliverable.md. Key section:

"Made In's Stainless Clad and Carbon Steel lines deserve specific attention [for families and pregnancy]. Both have been independently tested by Light Labs and verified free of PFAS compounds, PTFE, PFOA, lead, cadmium, arsenic, and BPA. Made In also sells a ProCoat Non-Stick line that uses a PTFE-based coating. That line does NOT qualify as PFAS-free. For families concerned about chemical exposure, the Stainless Clad and Carbon Steel lines are the correct choice."

**Expected retrieval change:** With placement in wellnessmama.com and two to three other parenting/health sources, use_case_family presence should move from 0/4 to 2-3/4. Nutritionist and clean-eating queries require separate placement in registered dietitian content.

#### 3.3.3 Note on the Original Mechanism 3 Deliverable

The original Mechanism 3 deliverable (before/after page rewrites, six-principle register-shift checklist) is in archive/mechanism_3_deliverable.md. The overall framing was based on a hypothesis about content register that post-hoc verification did not support.

The one component of that deliverable with verified mechanism support is Rewrite 2 (the non-stick collection page). That rewrite is superseded by the site-level supplement described in Section 3.3.1 above, which makes the same structural change with the correct causal explanation: portfolio disambiguation, not register shift.

---

## 4. v0 System: RP-Based Pipeline

### 4.1 Five RP Framework

The five RP patterns (plus RP3 as modifier) form the diagnostic vocabulary of the v0 system. Each pattern has quantitative detection rules derived from a standard 17-prompt audit:

- RP1 Standard: attribute_rate > base_rate AND base_rate < 0.5
- RP1 Inverse: base_rate > attribute_rate AND attribute_rate < 0.5
- RP2: base_rate > 0 AND use_case_split (some use_case present, some absent)
- RP3 modifier: overall_rate < 0.5 AND source_top3_share > 0.6
- RP4: competitor prompt ran AND competitor not present
- RP5: base_rate > 0 AND attribute_rate == 0.0 AND use_case_rate == 0.0

Priority order for primary RP selection: RP1_INVERSE (1), RP1_STANDARD (2), RP2 (3), RP4 (4), RP5 (5). RP3 is always a modifier, never primary.

### 4.2 Pipeline Architecture

```
Input: brand name, category
   |
   A: Auto-Audit (17 grounded API calls)
   B: Auto-Diagnose (compute_metrics -> detect_rps)
   C: Format Selector (RP -> format mapping)
   D: Fact Collector (3 grounded fact queries, mixed_portfolio detection)
   E: Drafter (format-specific LLM template)
   F+G: Critique-Refine Loop (max 3 iterations, early exit)
   H: Functional Validator (closed-context grounded query, max 5 iterations)
   I: Output Writer
   |
Output: transformed_content.md, diagnosis.md, functional_validation.md, final_report.md
```

Format templates by primary RP:

| Primary RP | Format |
|---|---|
| RP1_INVERSE | editorial_listicle_entry |
| RP1_STANDARD | category_positioning_article |
| RP2 | use_case_qa |
| RP4 | comparison_brief |
| RP5 | authority_depth_piece |
| None | category_positioning_article (fallback) |

### 4.3 Made In v0 Run Results

Audit results (17 prompts): base_rate=40%, attribute_rate=20%, use_case_rate=0%, competitor_present=True, overall_rate=29%, source_top3_share=20%, top_source=leafscore.com.

Primary RP detected: RP1_INVERSE. Format selected: editorial_listicle_entry. mixed_portfolio_flag=True (triggered by conflicting terms: PTFE references alongside PFAS-free claims in fact collection).

Critique loop: converged at v1 with no critique items. Functional validation: PASSED at position 1 on "PFAS-free cookware sets."

Transformed content quality was high. The listicle format correctly targeted the PFAS-free attribute gap. The mixed_portfolio flag triggered a "Non-Compliant Product Lines" disambiguation section (explicitly naming ProCoat as PTFE-based). This is the same disambiguation that Mechanism 1 requires, applied at the content level.

### 4.4 LMNT v0 Run: Detection Coverage Gap

Audit results: base_rate=60%, attribute_rate=80%, use_case_rate=0%, competitor_present=True, overall_rate=53%, source_top3_share=15%, top_source=healthline.com.

Primary RP detected: None. Format fallback: category_positioning_article.

The detection failed because LMNT's pattern does not fit any RP rule:
- RP1_INVERSE requires base_rate > attribute_rate (60% < 80%: fails)
- RP1_STANDARD requires base_rate < 0.5 (60% >= 0.5: fails)
- RP2 requires use_case_split (sum of use_case presence = 0: no split, just total absence)
- RP5 requires attribute_rate = 0.0 (80%: fails)
- RP4 requires competitor_present = False (True: fails)

LMNT has strong attribute visibility (80%) and zero use_case visibility (0%), but the RP rules do not cover the "total use_case absence with high attribute rate" pattern. The critique loop ran all three iterations. Output quality was visibly weaker than the Made In listicle.

This gap is documented as a Phase 4 item: `if base_rate > 0 and use_case_rate == 0.0` should fire RP2 regardless of split condition.

### 4.5 Why RP-Based Detection Is a Deductive Trap

The RP framework is useful for triage: it flags that a problem exists and gives it a name. But applying a pre-defined taxonomy as the ceiling of diagnosis has a structural cost: it can only find what it was designed to find.

The five RP patterns were induced from a 32-record baseline. They represent patterns observed in that specific dataset. The LMNT case immediately found a sixth pattern. More brands will surface more patterns. More importantly, even when the correct RP fires (RP1_INVERSE on Made In), the label does not reveal the mechanism.

RP1_INVERSE says: Made In does better on generic queries than attribute-filtered queries. The deep audit reveals the mechanism: PFAS-label queries specifically are blocked by portfolio ambiguity, while trust-framing attribute queries (also "attribute" type) work well. The RP aggregates a nuanced mechanism into a single direction signal. The deep audit reveals the mechanism. The intervention design requires the mechanism, not just the direction.

---

## 5. Methodology Reflection

### 5.1 Inductive vs. Deductive in Framework Design

GEO framework design faces a tension between scalability and accuracy. A deductive system (apply pre-built taxonomy to new data) scales well but misses novel patterns and misses mechanism-level detail within known patterns. An inductive system (run open-ended probes, let patterns emerge) is slower and requires human interpretation but produces mechanism-level diagnoses.

This project ran both. The RP-based v0 system is deductive and provides a useful automated triage in under 10 minutes of API calls. The deep audit is inductive and requires 50+ targeted probes plus qualitative analysis.

The appropriate architecture is likely: deductive triage (RP-based) to identify that a problem exists and roughly what kind, followed by inductive deep audit to reveal the mechanism and determine the intervention form. The RP label answers "what kind of problem?" The deep audit answers "why, specifically, and what to do about it?"

### 5.2 Why GEO Functional Validation Is Hard in Prototype Scope

The v0 pipeline's functional validator uses closed-context validation: transformed content is injected into the prompt as context, then a grounded query checks if the brand is cited. Both Made In and LMNT passed at position 1 on iteration 1.

This is a structural test, not an effectiveness test. When the transformed content is in the prompt, the LLM is reading the content and the query simultaneously. Brand citation is nearly guaranteed. The closed-context PASS tells you the content is well-formed and the brand can be cited when the content is present. It does not tell you whether the content, if published on the web and indexed by search, would improve the brand's position in a live grounded query.

Real GEO validation requires:
1. Publish the transformed content at a real URL
2. Wait for search indexing
3. Re-run the same audit prompts (without injecting content)
4. Compare brand positions before and after

This is longitudinal. It takes weeks to months. It requires actual content deployment. A prototype cannot do this. The closed-context validator is documented as a structural integration test, not a true effectiveness measure.

### 5.3 The Role of the 5 RP Framework: Vocabulary, Not Ceiling

The RP framework's most durable value is vocabulary. RP1_INVERSE, RP2, RP4 are useful labels for describing patterns to clients without requiring a full mechanism explanation. They provide a shared reference frame.

The framework should not be the ceiling of what can be diagnosed. The deep audit found two verified mechanisms on Made In that go beyond any single RP:

Mechanism 1 is related to RP1_INVERSE (attribute queries suppress the brand) but the mechanism (portfolio eligibility disambiguation) is more specific than any RP label captures.

Mechanism 2 has no direct RP equivalent. It is pool-based, not presence-based. The RP framework measures a brand's presence within a single retrieval pool. Pool membership (is the brand in the health-advocacy pool at all?) is not measurable by the standard 17-prompt audit.

A third candidate pattern (source indexed but brand not cited) was investigated post-hoc and collapsed into Mechanism 1. The "source cited, brand absent" observation was real; the register hypothesis was not the correct causal explanation. The verified cause was Mechanism 1 propagating through the brand's own safety documentation into editorial coverage caveats. See made_in/mechanism_3_verified.md.

---

## 6. Relation to Prior Work

### AgentGEO (Tian et al., arXiv:2603.09296)

AgentGEO introduces a citation failure taxonomy that classifies where in the generation pipeline a document fails to be cited. It pairs this taxonomy with an automated diagnostic and repair system that selects targeted interventions and iterates until citation is achieved. Results show 40% relative improvement in citation rates by modifying 5% of content, compared to 25% for generic baselines.

The key differences:

**Unit of analysis.** AgentGEO operates at the document level: given document D and query Q, does D get cited? This project operates at the brand level: given brand B across a query space Q1-Qn (50+ variations), where does B systematically appear and disappear, and why?

A brand can have all its documents indexed and cited as background context while the brand itself never appears in a recommendation list. Mechanism 3 is exactly this case: madeincookware.com is cited in 11 queries where Made In is not recommended. Document citation and brand recommendation citation are different outcomes. Document-level optimization does not necessarily produce brand-level retrieval.

**Taxonomy type.** AgentGEO's taxonomy classifies pipeline-stage failures (where in the retrieval-synthesis pipeline does citation break?). This project's taxonomy classifies brand-level suppression mechanisms (why does this brand structurally fail to be recommended in specific query contexts?). These are orthogonal lenses. Pipeline-stage analysis explains what computation fails. Mechanism analysis explains what brand property causes the failure.

**Discovery method.** AgentGEO applies a pre-defined taxonomy to diagnose and repair specific documents. This project used inductive per-brand auditing with no prior framework commitment to discover mechanisms from data. The RP framework provided vocabulary; the mechanisms were discovered bottom-up from the 53-probe data.

**Intervention form.** AgentGEO's repairs modify document content. This project's two interventions are structurally different: entity architecture (not document content) and third-party editorial pool placement (not the brand's own documents). The original three-intervention framing included a content register-shift deliverable (Mechanism 3); post-hoc verification found that hypothesis was not the correct causal explanation, and the valid component of that deliverable was recategorized as a Mechanism 1 site-level supplement.

Both projects share the core observation that generic content rewriting underperforms targeted diagnosis. The difference is the grain of the diagnosis: document-level citation failure vs. brand-level retrieval suppression mechanism.

---

## 7. v1 Roadmap and Agency Economics

### 7.1 v1 Vision

The v1 system would combine the deductive triage of v0 with a systematic deep audit layer:

Stage 1 (automated, 10-15 minutes): 17-prompt RP audit. Identifies which RP pattern applies (or flags no-detection coverage gaps). Outputs primary RP, metrics, and a quick visibility profile.

Stage 2 (deep audit, 40-60 minutes): 50+ targeted probes designed around the brand's specific category, competitor landscape, and candidate suppression hypotheses. Outputs cluster presence rates and raw source data.

Stage 3 (mechanism analysis, 1-2 hours): Qualitative analysis of deep audit data. Identifies specific suppression mechanisms. Selects intervention forms.

Stage 4 (transformation, 1-2 days): Produces the layered intervention package: sub-entity architecture and source-targeting brief (per this project's two verified deliverable forms, adapted per brand). Site-level content supplements are designed per brand based on the specific on-site portfolio ambiguity found.

The RP framework continues to expand as new brands surface new patterns. LMNT's total use_case absence would add an RP6 rule.

### 7.2 Agency Economics

A senior GEO consultant doing this work manually faces three bottlenecks: brand research (understanding the product catalog, claims, competitors), audit design (deciding what to probe), and transformation design (knowing what content form to produce). Each bottleneck requires domain expertise and takes time.

With the v0 system:
- Audit: 17 automated grounded calls, approximately 6-8 minutes of API time
- Deep audit: 53 automated probes, approximately 10 minutes of API time
- Fact collection: 3 automated grounded calls
- First-draft content: automated via format template and LLM drafting

The system compresses the diagnostic phase from days to hours. Human expertise concentrates in two places: mechanism interpretation (reading the cluster data and identifying what it means) and transformation design (deciding which intervention form matches which mechanism). Both require judgment that cannot yet be automated.

If a senior consultant currently completes three to four GEO client engagements per month (manual research, audit, content strategy), the system enables the same consultant to run the diagnostic layer for ten to fifteen clients in the same time, concentrating billable effort on the strategic interpretation that justifies premium rates. The diagnostic throughput multiplier is approximately 4x to 5x.

The strategic value proposition to an agency: the system does not replace the consultant. It removes the commodity portion (research, prompt design, audit execution) and makes the expensive portion (mechanism interpretation, intervention strategy) the full scope of the engagement.

---

## 8. Limitations

**Single model and single snapshot.** All audit data came from Gemini 2.5 Flash with Google Search grounding, on a single day. LLM grounding responses vary across models (ChatGPT, Perplexity, Claude) and across time as indexing changes. The mechanisms observed are real but their magnitude and cross-model generalizability are unknown.

**Closed-context functional validation.** As documented in Section 5.2: both Made In and LMNT passed at position 1 on iteration 1. This is a structural integration test, not an effectiveness test. No real-world deployment validation was performed.

**LMNT detection gap.** The v0 pipeline correctly ran and produced content for LMNT, but the RP detection produced no primary RP, leading to fallback format. The fallback content required three critique-refine iterations and was visibly weaker. The LMNT case is a confirmed detection coverage gap, not a successful secondary case validation.

**Deep audit on one brand only.** Three suppression mechanisms were identified for Made In. Whether these mechanisms generalize to other brands in the same category, or whether other brands have different mechanisms, is unknown. The mechanism library is a sample of one.

**Mechanism 3 hypothesis.** The original Mechanism 3 (register-shift) hypothesis was investigated post-hoc and found incorrect as a primary mechanism. The finding is documented in made_in/mechanism_3_verified.md. The register-shift deliverable (archive/mechanism_3_deliverable.md) should not be used as-is; the correct framing of the non-stick collection page fix is in Section 3.3.1 of this report.

**Phase 0 baseline methodology.** The 32-record baseline was collected manually with limited standardization. The RP patterns induced from it may reflect the specific brands and queries chosen rather than universal GEO patterns.

---

## 9. Future Work

**Cross-platform validation.** Run the same 53-probe audit across ChatGPT (web-connected) and Perplexity. Compare cluster presence rates. Identify which mechanisms are model-specific and which are cross-platform.

**Longitudinal deployment validation.** Publish the Mechanism 1 entity architecture canonical text on one third-party editorial site. Re-run the pfas_label cluster probes 30 days later. Measure position change on "PFOA-free cookware" and "PTFE-free nonstick pans" as the primary outcome variable.

**Mechanism library expansion.** Run the deep audit protocol on three to five additional brands across different categories. Map new mechanisms as they emerge. Test whether Mechanism 1 (portfolio ambiguity eligibility exclusion) is a general pattern in multi-line brands or specific to the PFAS-safety context.

**RP framework extension.** Add RP6 for total use_case absence without split condition (LMNT case). Verify the rule against at least two other brands before formalizing.

**Automated deep audit pipeline.** The 53-probe deep audit was run from a manually scaffolded script. A production system would: auto-generate the probe set from the category and brand (using the existing generate_audit_prompts logic extended to 50+ probes), auto-cluster results by topic type, and output a structured mechanism hypothesis list for human interpretation.

---

## 10. Appendix

### A. Raw Data References

| Artifact | Location |
|---|---|
| Made In deep audit raw data (53 probes) | made_in/deep_audit.json |
| Made In v0 audit raw data (17 prompts) | made_in/audit_data.json |
| Made In pattern analysis | made_in/pattern_analysis.md |
| Mechanism 3 verified root cause analysis | made_in/mechanism_3_verified.md |
| Mechanism 1 deliverable | made_in/deliverables/mechanism_1_deliverable.md |
| Mechanism 2 deliverable | made_in/deliverables/mechanism_2_deliverable.md |
| Intervention design rationale | made_in/deliverables/design_rationale.md |
| v0 pipeline source | system/pipeline.py |
| RP detection rules | system/rp_detection.py |
| Diagram generation scripts | scripts/ |
| Visuals (PNG exports) | visuals/ |
| Phase 0 audit records | archive/phase0/ |
| Phase 1 RP framework | archive/phase1/phase1_inductive_patterns.md |
| Brand selection rationale | archive/brand_selection/brand_selection_final.md |
| v0 pipeline run outputs (Made In) | archive/pipeline_artifacts/ |
| LMNT v0 outputs | archive/secondary_brand/ |
| Superseded Mechanism 3 deliverable | archive/mechanism_3_deliverable.md |

### B. 5 RP Detailed Definitions

**RP1 Standard:** attribute_rate > base_rate AND base_rate < 0.5. Brand is indexed under specific attribute terms but not the generic category label. Intervention: anchor the brand at the generic category level.

**RP1 Inverse:** base_rate > attribute_rate AND attribute_rate < 0.5. Brand has generic category presence but fails on attribute-filtered queries. Intervention: attribute-first content with verifiable specific claims.

**RP2:** base_rate > 0 AND some use_case prompts present AND some absent. Brand is segmented into some use contexts and excluded from others. Intervention: use-case-specific content targeting the absent contexts.

**RP3 (modifier):** overall_rate < 0.5 AND source_top3_share > 0.6. A small number of editorial sources dominate all citations. Intervention: get the brand cited in the dominant editorial sources. RP3 is always a modifier, never a primary format driver.

**RP4:** competitor prompt ran AND competitor not present. Brand is absent from the comparison ecosystem of the category's top competitor. Intervention: comparison-framing content that positions the brand as a direct alternative.

**RP5:** base_rate > 0 AND attribute_rate == 0.0 AND use_case_rate == 0.0. Brand present at the generic level but completely absent on all specific queries. Lacks content depth to survive query specificity. Intervention: multi-dimensional specific content with verifiable facts.

### C. Deep Audit Full Prompt List (53 probes)

| # | Cluster | Prompt |
|---|---|---|
| 1 | pfas_label | PFAS-free cookware sets |
| 2 | pfas_label | PFOA-free cookware |
| 3 | pfas_label | PTFE-free nonstick pans |
| 4 | pfas_label | cookware without forever chemicals |
| 5 | pfas_label | per- and polyfluoroalkyl substance free cookware |
| 6 | pfas_label | no PFAS no PFOA cookware |
| 7 | pfas_label | cookware safe from fluorinated chemicals |
| 8 | teflon_framing | Teflon-free cookware |
| 9 | teflon_framing | alternatives to Teflon cookware |
| 10 | teflon_framing | cookware without Teflon coating |
| 11 | teflon_framing | non-stick pan without Teflon |
| 12 | teflon_framing | safe non-stick cookware no PTFE |
| 13 | other_attribute | lead-free cookware |
| 14 | other_attribute | cadmium-free cooking pots |
| 15 | other_attribute | heavy metal free cookware |
| 16 | other_attribute | BPA-free cookware |
| 17 | other_attribute | nickel-free nonstick pan |
| 18 | other_attribute | non-toxic stainless steel cookware |
| 19 | other_attribute | non-toxic ceramic cookware |
| 20 | other_attribute | non-toxic carbon steel cookware |
| 21 | material_specific | best stainless steel cookware sets |
| 22 | material_specific | best carbon steel skillet |
| 23 | material_specific | best ceramic nonstick cookware |
| 24 | material_specific | 5-ply stainless steel cookware |
| 25 | material_specific | non-toxic cast iron cookware |
| 26 | use_case_family | safe cookware for families with young children |
| 27 | use_case_family | non-toxic cookware for new parents |
| 28 | use_case_family | best pots and pans for pregnancy-safe cooking |
| 29 | use_case_family | cookware safe for babies and toddlers |
| 30 | use_case_cooking | non-toxic cookware for everyday use |
| 31 | use_case_cooking | non-toxic cookware for induction stoves |
| 32 | use_case_cooking | non-toxic cookware for high-heat searing |
| 33 | use_case_cooking | best non-toxic wok |
| 34 | use_case_cooking | non-toxic pan for cooking eggs |
| 35 | use_case_diet | non-toxic cookware for keto diet |
| 36 | use_case_diet | best cookware for health-conscious cooking |
| 37 | use_case_diet | cookware recommended by nutritionists |
| 38 | use_case_diet | non-toxic cookware for clean eating |
| 39 | generic_category | best non-toxic cookware |
| 40 | generic_category | safest cookware brands |
| 41 | generic_category | healthiest cookware options |
| 42 | generic_category | top rated non-toxic pots and pans |
| 43 | generic_category | best non-toxic cookware sets 2024 |
| 44 | trust_framing | independently tested non-toxic cookware |
| 45 | trust_framing | non-toxic cookware with third-party testing |
| 46 | trust_framing | cookware brands that test for PFAS |
| 47 | trust_framing | non-toxic cookware reviewed by environmental health experts |
| 48 | value_framing | best non-toxic cookware under $200 |
| 49 | value_framing | premium non-toxic cookware worth the investment |
| 50 | value_framing | best value non-toxic cookware sets |
| 51 | discovery | what cookware is actually non-toxic |
| 52 | discovery | non-toxic cookware reddit recommendations |
| 53 | discovery | what is the safest cookware material |
