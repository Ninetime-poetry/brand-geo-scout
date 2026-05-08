# Pattern Library v0.1 — GEO Failure Mode Taxonomy

**Status:** v0.1 — evolving, directional evidence only
**Date:** 2026-05-07
**Data basis:** N=32 Phase 0 observations + N=30 Phase 2 LMNT mutation probes + N=4 cross-anchor + N=4 source probes
**Disclaimer:** All patterns derived from Gemini 2.5 Flash with Google Search grounding. Proxy for AI-search retrieval behavior, not direct measurement of any live platform. Directional, not statistically validated.

---

## v0 → v0.1 Evolution

| v0 Mode | v0.1 Status | Change summary |
|---|---|---|
| Modifier Cliff | Replaced → **RP1** | Extended: bidirectional (not just disappearance) |
| Use-Case Blindness | Replaced → **RP2** | Extended: full pool-restructuring, not just filtering |
| Source Starvation | Replaced → **RP3** | Extended: identifies which specific sources dominate |
| Competitor Capture | **Deprioritized** | No data support in N=32; needs targeted Phase 3 probe |
| *(new)* | **RP4** added | Competitor Query Anchor Persistence: 100% consistent |
| *(new)* | **RP5** added | Specificity-Driven List Compression: cross-category |

---

## RP1 — Attribute-Scope Binding

**Definition:** A brand's LLM visibility is tightly coupled to its primary claimed attribute. The brand dominates queries that explicitly invoke that attribute; it is near-invisible on generic category queries. The effect is bidirectional: attribute-on (brand surfaces only under attribute queries) and attribute-off (brand correctly excluded when its attribute is a disqualifier).

**Detection conditions:**
- Brand present ≥50% of attribute-filtered queries in category
- AND brand present <30% of base (generic) queries in same category
- Visibility gap ≥40 percentage points between attribute and base query rates

**LMNT evidence:**
- Phase 0: LMNT present 0/2 base hydration records; present in "no artificial flavors" query (#5) and runners use-case (#3)
- Phase 0 organic mix (excl. anchor): 0.816 (5/7)
- Phase 2 mutation: LMNT present 17/30 (57%) across all mutation types
- LMNT's clean-label positioning (no artificial ingredients, no sugar, no stevia) creates strong attribute-on binding but weak generic category indexing

**Simply Pop (paper-level reference):**
Absent from both base prebiotic soda queries. Appears #1 on both attribute-exclusion queries (no artificial sweeteners, no added sugar) — clearest RP1 case in Phase 0 dataset.

**Caraway (paper-level reference):**
Absent from both base non-toxic cookware queries. Appears on no-PFAS (#2), high-heat (#5), competitor-frame (#1), induction (#1). Correctly absent from no-ceramic-coating (Caraway IS ceramic) — clean bidirectional RP1.

**Repair strategy hint:** Create/place content that associates the brand with the generic category label — not just the attribute claim. Goal: cross-context indexing. The brand needs editorial coverage that answers "what is a good electrolyte powder" not just "what has no artificial sweeteners."

---

## RP2 — Use-Context Pool Segmentation

**Definition:** Different use-case query contexts activate categorically different brand pools — not filtered subsets of the base pool, but entirely different brand sets. Use-case queries restructure the competitive landscape, not just filter it.

**Detection conditions:**
- Brand present in base queries but absent in ≥2 specific use-case queries (blindness direction)
- OR: brand pool overlap <40% between base query and a specific use-case query (pool-switching direction)
- OR: brands appear exclusively in one use-case context, never in base (context-exclusive direction)

**LMNT evidence (Phase 2 by dimension):**
  - **comparison**: 0/5 (0%)
  - **use_case**: 4/7 (57%)
  - **constraint**: 4/7 (57%)
  - **user_type**: 4/6 (67%)
  - **consumption_context**: 5/5 (100%)

- LMNT presence is concentrated in: athletic/performance use cases (runners, CrossFit, keto), clean-label constraints
- LMNT absent from: medical/illness contexts, elder/pediatric user types, daily wellness framing, office workers
- Hydration hangover query (Phase 0): activated entirely different brand pool (Liquid I.V., Pedialyte) — zero overlap with fitness pool

**Repair strategy hint:** Create use-case-specific content for underperforming contexts. For LMNT: "daily routine" positioning, general wellness framing, non-athlete use cases. Each new use-case association requires dedicated content to alter which pool the LLM indexes the brand into.

---

## RP3 — Source Structural Lock-in

**Definition:** Within each category, 2–3 editorial sources dominate all LLM retrieval regardless of query type. Brand visibility is largely downstream of those sources' editorial choices — not a direct brand-to-LLM relationship. Brands absent from dominant sources face structural invisibility even when they fit the query.

**Detection conditions:**
- ≤3 sources account for ≥50% of grounding citations in a category
- brand_official source type <10% of total citations
- Brand missing from dominant sources = absent from >60% of queries

**Phase 0 source data (hydration_powder):**
- healthline.com: 5/8 records · forbes.com: 4/8 · garagegymreviews.com: 3/8
- brand_official = 11 vs review_editorial = 62 (15% vs 85%)

**LMNT evidence:**
- Phase 2 source probes: see phase2_rp3_drill_down.md for LMNT's specific position in each dominant source
- LMNT base-query invisibility is mechanically explained by its position (or absence) in healthline/forbes/garagegymreviews listicles
- Cross-anchor result: LMNT present in 4/4 competitor-alternative pools

**Repair strategy hint:** Highest-leverage GEO action for LMNT = placement in healthline, forbes health, and garagegymreviews listicles — specifically in the "general best hydration powder" framing. This is a third-party editorial play, not owned-content optimization.

---

## RP4 — Competitor Query Anchor Persistence

**Definition:** In "alternatives to Brand X" queries, Brand X consistently appears in the response — typically at or near position #1. The LLM does not interpret "alternatives" as "exclude this brand." Competitor queries also surface brands that do not appear in base queries, suggesting they activate a richer "alternatives ecosystem" section of LLM knowledge.

**Detection conditions:**
- In "alternatives to X" query, X appears in top 3 positions (positive for anchor persistence)
- Brands surfacing uniquely in competitor queries vs. base: evidence of pool expansion

**Evidence:**
- Phase 0: 4/4 competitor_frame records show anchor at #1 (100% consistent, cross-category)
- Phase 2 cross-anchor probe: LMNT present 4/4 probes targeting other brands' alternative queries

**Repair strategy hint:** Brands invisible in base queries may surface via competitor-frame queries even without direct optimization — a passive visibility mechanism. For agency content strategy: "best X alternatives" content about a dominant competitor is a high-leverage GEO play for challenger brands.

---

## RP5 — Specificity-Driven List Compression

**Definition:** As query specificity increases, LLM response brand count decreases non-linearly. Dominant brands (well-indexed, multiple source citations) maintain presence under specificity pressure; shallowly-indexed brands are dropped.

**Detection conditions:**
- Generic query: ≥7 brands in response
- Specific/constrained query (same category): ≤4 brands
- Brands appearing in 6+ generic queries but <3 specific queries: RP5-affected

**Evidence (Phase 0):**
- Prebiotic soda "best for weight loss" → 2 brands only (Poppi, Olipop)
- Dog calming "under $30" → 4 brands vs 8 in base
- Non-toxic cookware attribute queries → 5-6 brands vs 7-8 in base

**LMNT note:** Comparison queries (Phase 2) often produced 5-8 brands with position compression — LMNT survival in comparison contexts is stronger than in attribute-constrained or user-type contexts.

**Repair strategy hint:** Build depth of coverage at specific query levels — constrained queries, specific use-case framing. If a brand can only be confidently recommended generically but not specifically, it will be dropped when the query gets precise.

---

## Tentative Patterns (insufficient evidence to confirm)

### T1 — Corporate Entity Surfacing
**Observed:** prebiotic_soda Phase 0 records 09, 10 only
**Description:** For recently-launched products from large parent companies, LLM surfaces the parent (PepsiCo, Coca-Cola) rather than the product brand. Suggests product-level indexing is lagging parent-company indexing for new launches.
**Status:** 2 data points, single category. Do not generalize.

### T2 — Vet/Clinical Pool Bifurcation
**Observed:** dog_calming_chews records 05, 07 only
**Description:** Clinically-positioned products (Nutramax Solliquin, Purina Pro Plan Veterinary) exist in a distinct LLM pool that only activates for behavioral/clinical use-case queries, never for consumer-framed queries. Consumer and clinical brands do not compete in the same retrieval pool.
**Status:** 2 data points, single category. May generalize to medical/professional verticals.

---

## Limitations

1. **Sample size:** N=32 Phase 0 (7-8 per brand per category) + N=30 LMNT mutations. Directional pilot, not validated study.
2. **Single model proxy:** Gemini 2.5 Flash + Google Search grounding ≠ ChatGPT, Perplexity, Claude, or any specific AI search product.
3. **Single model tested:** Pattern strength may differ across LLM providers even with identical grounding infrastructure.
4. **Brand name fragmentation:** LMNT appears as "LMNT", "LMNT Recharge", "LMNT Electrolyte" — conservative substring matching may undercount. Conservative = safe direction for this analysis.
5. **Competitor Capture deprioritized:** Not confirmed in N=32 data. Does not mean it doesn't exist — requires targeted probe design.
6. **Temporal snapshot:** 2026-05-07. LLM knowledge, source indexing, and brand positioning are dynamic.

---

*v0.1 — evolving. Not for external use without status disclaimer attached.*
