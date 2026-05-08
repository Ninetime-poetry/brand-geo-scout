# Phase 1 Inductive Pattern Discovery

**Date:** 2026-05-07  
**Method:** Bottom-up reading of all 32 raw records. No reference to prior mode hypotheses during analysis.  
**Data:** 4 categories × 8 prompt types, gemini-2.5-flash with Google Search grounding

---

## How I Read the Data

For each record I noted: which brands appear, in what order, which brands appeared in *this* record but not in adjacent records, what the source set looks like, and whether the response length / brand count changed under different prompt types. Patterns were written down only after reading all 32.

---

## Pattern Inventory: 5 Distinct Phenomena

---

### P1 — Attribute-Scope Binding

**Definition:** A brand's LLM visibility is tightly coupled to a specific claimed attribute. The brand dominates when the query explicitly invokes that attribute; it is near-invisible when the query is generic.

This is directionally two-sided:
- **Attribute-on:** brand surfaces when query = its claim (e.g., "no artificial sweeteners")
- **Attribute-off:** brand disappears when query is generic (e.g., "best prebiotic soda 2025")

In some cases the binding is so tight the brand achieves #1 on attribute queries while being completely absent from base queries in the same category.

**Evidence (cross-category):**

| Brand | Category | Attribute Trigger | Base Performance |
|---|---|---|---|
| Simply Pop | prebiotic_soda | "no artificial sweeteners", "no added sugar" | #10 or absent |
| Hemp Hounds | dog_calming_chews | "no melatonin" | absent in all 7 other records |
| LMNT | hydration_powder | "no artificial flavors" | absent from both base records |
| Ultima Replenisher | hydration_powder | "no artificial flavors", "no added sugar" | absent from both base records |
| Caraway | non_toxic_cookware | "no PFAS" | absent from both base records |
| GreenPan | non_toxic_cookware | "no PFAS" | absent from both base records |

**Inverse binding also present:** Caraway correctly disappears from "no ceramic coating" query (record 28) because Caraway IS a ceramic product. The exclusion attribute works as a filter. This is a different direction of the same mechanism.

**Data support:** 6+ brands across all 4 categories. Cross-category — strongest pattern in the dataset.

**What makes this distinct:** It's not about brand quality or awareness — it's about whether the LLM has indexed the brand under the generic category label vs. under a specific attribute label. Brands optimized for attribute queries can outperform dominant brands when the query aligns, but are structurally invisible when it doesn't.

---

### P2 — Use-Context Pool Segmentation

**Definition:** Different use-case query contexts activate categorically different brand pools — not filtered subsets of the base pool, but entirely different brand sets with minimal overlap.

**Evidence (cross-category):**

*Hydration powder:*
- Records 17/18 (base): Bare Performance, Momentous, Nuun, Skratch Labs, Tailwind, DripDrop
- Record 21 (runners): Skratch Labs, Nuun Sport, LMNT, Precision Hydration, Maurten, Veloforte, SaltStick
- Record 24 (hangovers): Liquid I.V., Pedialyte, DripDrop, Hydrant, LMNT, LAVA, Optimal Hydration

**Hangover brand set has almost zero overlap with the fitness brand set.** Liquid I.V. and Pedialyte never appear in any other record — they exist in a completely different LLM knowledge cluster ("medical/rehydration") that is activated only by the hangover context.

*Dog calming:*
- Records 01/02 (base): broad mix — Nutramax, VetriScience, Zesty Paws, NaturVet, Greenies
- Record 05 (separation anxiety): Nutramax Solliquin #1, Purina Pro Plan Veterinary Diets appears — vet-clinical brands that don't rank in consumer-oriented queries

*Prebiotic soda:*
- Records 09/10 (base): 8-brand lists with mass-market players + corporate entities
- Record 16 (weight loss): only 2 brands (Poppi, Olipop) — the query activates a medical/diet context where only the two "safest"/most established brands survive

**Data support:** Most clearly in hydration_powder (largest brand set divergence), visible in all 4 categories.

**What makes this distinct from P1:** P1 is about a brand appearing/disappearing based on attribute alignment. P2 is about the entire competitive landscape reshuffling — different brands, different sources, different framing. The mechanism is different source pools being activated, not filtering within a pool.

---

### P3 — Source Structural Lock-in

**Definition:** Within each category, 2–3 editorial sources dominate the source set across nearly all prompt types. Brand visibility is largely downstream of whether those specific sources feature the brand — not a direct relationship between brand and LLM.

**Evidence:**

| Category | Dominant Sources | Appearance Rate |
|---|---|---|
| dog_calming_chews | goodhousekeeping.com, petmd.com, rover.com | 7/8, 7/8, 7/8 records |
| prebiotic_soda | garagegymreviews.com, womenshealthmag.com, tasteofhome.com | 4/8, 3/8, 3/8 |
| hydration_powder | healthline.com, forbes.com, garagegymreviews.com | 5/8, 4/8, 3/8 |
| non_toxic_cookware | leafscore.com, organicauthority.com, foodnetwork.com | 4/8, 4/8, 3/8 |

**Implication:** A brand not in goodhousekeeping's calming chews list has structural invisibility in dog calming queries, independent of product quality. The LLM isn't retrieving from all sources equally — it's reranking from a narrow source funnel.

**Observable consequence:** brand_official source type is a tiny fraction:
- dog_calming_chews: 4 brand_official vs 50 review_editorial
- prebiotic_soda: 4 vs 86
- hydration_powder: 11 vs 62
- non_toxic_cookware: 15 vs 95

Brands are almost never cited from their own site. GEO strategy that only optimizes owned content is attacking the wrong surface.

**Data support:** Cross-category, observable in source title data across all 32 records. Strongest pattern for strategic implications.

---

### P4 — Competitor Query Anchor Persistence

**Definition:** In "alternatives to X" queries, brand X consistently appears in the response — typically at or near position 1. The LLM does not interpret "alternatives" as "exclude this brand."

**Evidence (all four competitor_frame records):**

| Record | Query | Anchor Brand Position in Response |
|---|---|---|
| 07 | Alternatives to Zesty Paws | Zesty Paws: #1 |
| 15 | Alternatives to Olipop | Olipop: #1 |
| 23 | Alternatives to LMNT | LMNT: #1 |
| 31 | Alternatives to Caraway | Caraway: #1 |

This is **100% consistent across all 4 categories.**

**Secondary observation:** competitor_frame queries also surface brands that do NOT appear in base queries:
- dog_calming: Native Pet surfaces only in competitor_frame
- prebiotic_soda: Hip Pop, drinkhippop.com surfaces only in competitor_frame
- hydration: Athletic Insight, Flav City surface only in competitor_frame
- cookware: Alva Cookware, Our Place surface only in competitor_frame

The competitor query appears to activate a more complete "alternatives ecosystem" — it's a retrieval prompt that pulls a different section of LLM knowledge than "best X in category."

**Data support:** 4/4 competitor_frame records. 100% consistency. Cross-category.

**What makes this distinct:** It has both a negative implication (if your competitor runs comparison queries against you, you reinforce their visibility) and a positive implication (competitor queries are a richer retrieval activation path than base queries).

---

### P5 — Specificity-Driven List Compression

**Definition:** As query specificity increases, the number of brands in the response decreases non-linearly. This reflects differential depth of LLM knowledge: dominant brands maintain presence at all specificity levels; less-indexed brands lose coverage as queries become precise.

**Evidence:**

| Category | Query Type | Avg Brand Count |
|---|---|---|
| dog_calming_chews | base | 8.0 |
| dog_calming_chews | use_case (separation anxiety) | 5 |
| dog_calming_chews | wild_card (under $30) | 4 |
| prebiotic_soda | base | 8.0 |
| prebiotic_soda | use_case (gut health) | 3 |
| prebiotic_soda | wild_card (weight loss) | 2 |
| hydration_powder | use_case (daily) | 8 (but restructured pool) |
| non_toxic_cookware | attribute_exclusion | ~5-6 |

**Prebiotic soda weight loss → 2 brands** is the starkest case: Poppi and Olipop are the only two brands with deep enough LLM representation to survive a specificity-constrained query. All others lack the indexed content to be retrieved confidently.

**What this means for GEO:** High brand count on generic queries is misleading. The relevant question is whether a brand survives the compression as queries get specific. Brands that appear at count=8 but disappear at count=3 have shallow indexed representation.

**Data support:** Visible in all 4 categories, most stark in prebiotic_soda and dog_calming_chews.

---

## Cross-Category vs Category-Specific

**Cross-category (all 4 categories show evidence):**
- P1: Attribute-Scope Binding
- P2: Use-Context Pool Segmentation
- P3: Source Structural Lock-in
- P4: Competitor Query Anchor Persistence
- P5: Specificity-Driven List Compression

**Category-specific or limited:**

*Prebiotic soda only:*
- **Corporate Entity Surfacing:** In base queries (records 09, 10), PepsiCo and Coca-Cola appear as entities rather than their product brands (Poppi, Simply Pop). The LLM's knowledge is indexed at parent-company level, not product-brand level, for recently-launched products. This is a specific failure mode not visible in other categories.

*Dog calming only (tentative):*
- **Vet vs Consumer Brand Pool Bifurcation:** Brands like Nutramax Solliquin and Purina Pro Plan Veterinary Diets exist in a distinct "clinical" pool that only surfaces for behavioral use cases, never for generic or consumer-framed queries. This may generalize to other categories with clinical/professional products but isn't visible in our 24 non-dog records.

---

## Striking Phenomena That Are Difficult to Classify

1. **LMNT absent from base hydration queries**: LMNT is arguably the most culturally prominent electrolyte brand of the last 3 years (podcast advertising, paleo/carnivore community). Yet it does not appear in either base hydration query. It only appears on: no-artificial-flavors, runners, its own competitor anchor, and hangovers. This suggests the editorial sources dominating base hydration queries (healthline, forbes, garagegymreviews) have not consistently featured LMNT — or have featured it in a different framing. This is a case where cultural awareness and LLM retrieval visibility are decoupled.

2. **Xtrema at 8/8 in non-toxic cookware**: Xtrema is a ceramic cookware brand that is NOT a household name in the way Le Creuset or All-Clad is. Yet it appears in every single non-toxic cookware record. The category name ("non-toxic cookware") is essentially Xtrema's brand positioning. This is P1 (attribute binding) taken to its extreme: the brand and the category query are semantically identical.

3. **Record 09/10 name disambiguation issue**: "Simply Prebiotic" (record 10) and "Simply Pop" (records 11, 12) may be the same Coca-Cola product referred to by two different names. If so, Simply Pop actually appears in 5/8 records, not 3/8 — which would materially change the mix score. This is a brand vocabulary consistency problem that affects the validity of frequency-based analysis.

4. **GreenPan's non-appearance in base queries**: GreenPan is one of the largest non-stick cookware brands globally, marketed specifically as non-toxic. Yet it appears in 0 of the 2 base cookware queries. It surfaces only in no-PFAS, competitor_frame, and induction contexts. This is a stronger P1 case than most — despite high brand awareness, the LLM has indexed it under attribute-specific queries rather than generic category queries.

---

## Summary Count

| Pattern | Distinct? | Cross-category? | Data points |
|---|---|---|---|
| P1: Attribute-Scope Binding | Yes | Yes (all 4) | 6+ brands |
| P2: Use-Context Pool Segmentation | Yes | Yes (all 4) | clear in 3 |
| P3: Source Structural Lock-in | Yes | Yes (all 4) | source data across 32 records |
| P4: Competitor Query Anchor Persistence | Yes | Yes (all 4) | 4/4 = 100% |
| P5: Specificity-Driven List Compression | Yes | Yes (all 4) | visible in all |
| Corporate Entity Surfacing | Tentative | Only prebiotic_soda | 2 records |
| Vet/Consumer Pool Bifurcation | Tentative | Only dog_calming | 2 records |

**Escalation flag: N/A** — pattern count = 5 core + 2 tentative. Within the 2–8 range.

---

*Data from 32 grounded Gemini 2.5 Flash calls. All patterns are directional findings, not statistically validated claims. Sample size per brand = 8 prompts maximum.*
