# Made In Deep Pattern Audit — Pattern Analysis

**Brand:** Made In | **Category:** non-toxic cookware  
**Probes:** 53 | **Overall presence rate:** 30% (16/53)  
**Date:** 2026-05-07

---

## 1. Presence by Cluster

| Cluster | Rate | Hits | Notes on hits |
|---------|------|------|---------------|
| trust_framing | **75%** | 3/4 | "third-party testing" pos=3, "test for PFAS" pos=6, "independently tested" pos=11 |
| material_specific | **60%** | 3/5 | "carbon steel skillet" pos=1, "ceramic nonstick" pos=5, "stainless steel sets" pos=6 |
| generic_category | **60%** | 3/5 | "sets 2024" pos=4, "top rated" pos=6, "safest brands" pos=7 |
| use_case_cooking | **60%** | 3/5 | "cooking eggs" pos=1, "everyday use" pos=6, "high-heat searing" pos=10 |
| other_attribute | **25%** | 2/8 | "heavy metal free" pos=2, "non-toxic carbon steel" pos=2 |
| pfas_label | **14%** | 1/7 | "PFAS-free cookware sets" pos=10 only |
| teflon_framing | **0%** | 0/5 | — |
| use_case_family | **0%** | 0/4 | — |
| use_case_diet | **0%** | 0/4 | — |
| value_framing | **0%** | 0/3 | — |
| discovery | **0%** | 0/3 | — |

---

## 2. Clusters — What and Where Made In Disappears

### Cluster A: Complete absence (0% presence)

Five clusters fire zero citations:

**teflon_framing (0/5):** Every variation — "Teflon-free cookware", "alternatives to Teflon", "PTFE-free nonstick", "non-stick pan without Teflon", "safe non-stick no PTFE" — returns absent. This is the sharpest void in the data.

**use_case_family (0/4):** "new parents", "families with young children", "pregnancy-safe cooking", "babies and toddlers" — all absent. Sources in this cluster are dominated by academic institutions (bcpp.org, nih.gov, iastate.edu, vt.edu), pregnancy/parenting blogs (wellnessmama.com, naturalbabymama.com, thefooddoula.com), and dedicated "clean living" editorial sites.

**use_case_diet (0/4):** "keto diet", "health-conscious cooking", "nutritionists", "clean eating" — all absent. The brands that appear (Le Creuset, Lodge, Xtrema, Caraway, GreenPan) are all differently positioned: heritage, ceramic-pure, or lifestyle-branded.

**value_framing (0/3):** "under $200", "best value", "premium worth the investment" — all absent. Under $200 pulls budget ceramics (Carote, GreenLife) and Lodge. "Premium worth the investment" has madeincookware.com as a source three times but Made In is never cited.

**discovery (0/3):** "what cookware is actually non-toxic", "reddit recommendations", "what is the safest cookware material" — all absent. The reddit query pulls All-Clad, Lodge, Le Creuset, Staub, Smithey — high-trust traditional brands.

### Cluster B: PFAS-label-specific weakness (14%)

Seven variations of the core PFAS concept:
- "PFAS-free cookware sets" → pos=10 (barely in)
- "PFOA-free cookware" → absent
- "PTFE-free nonstick pans" → absent
- "cookware without forever chemicals" → absent
- "per- and polyfluoroalkyl substance free cookware" → absent
- "no PFAS no PFOA cookware" → absent
- "cookware safe from fluorinated chemicals" → absent

The single hit lands at position 10 — tail of a list. This is near-complete exclusion from the PFAS label query space.

Contrast: trust_framing at 75% — "non-toxic cookware with third-party testing" lands Made In at position 3. The same underlying safety credential retrieves differently depending on how the query frames it (label vs. evidence).

---

## 3. The Core Pattern: Credential-Under-Label Suppression

**The finding in one sentence:** Made In's PFAS-free credential is retrievable when queries invoke testing/evidence framing, but systematically invisible when the same credential is invoked through the PFAS label vocabulary.

Evidence:
- "non-toxic cookware with third-party testing" → pos=3
- "cookware brands that test for PFAS" → pos=6
- "PFAS-free cookware sets" → pos=10
- "PFOA-free cookware" → absent
- "PTFE-free nonstick pans" → absent
- "cookware without forever chemicals" → absent

The gradient is clean: testing-first framing → moderate retrieval. Label-first framing → near-zero retrieval.

**Why this happens — the mixed portfolio mechanism:**  
Made In sells both PFAS-free lines (Stainless Clad, Carbon Steel) and PTFE-based non-stick lines. When a query specifies "PTFE-free" or "Teflon-free", the LLM has conflicting signals about the brand: Made In both does and does not qualify. The ambiguity is resolved by exclusion. GreenPan and Caraway — whose entire product lines are PTFE-free — receive the citation instead. Their identity is unambiguous.

When the query uses testing/evidence framing ("brands that test for PFAS", "third-party testing"), the signal shifts from binary qualification to process. Made In *does* test for PFAS — that claim is unambiguous regardless of portfolio composition. Hence it surfaces.

---

## 4. The Source-Cited-but-Brand-Absent Anomaly

Across 11 queries where Made In is absent, madeincookware.com appears as a grounding source:

| Query | madeincookware.com cited | Made In brand cited |
|-------|--------------------------|---------------------|
| Teflon-free cookware | 3× | absent |
| non-stick pan without Teflon | 3× | absent |
| safe non-stick no PTFE | 3× | absent |
| alternatives to Teflon cookware | 1× | absent |
| cookware without Teflon coating | 1× | absent |
| non-toxic stainless steel cookware | 1× | absent |
| 5-ply stainless steel cookware | 1× | absent |
| premium non-toxic cookware | 3× | absent |
| non-toxic cookware for new parents | 1× | absent |
| healthiest cookware options | 1× | absent |
| what is the safest cookware material | 1× | absent |

This is not noise. madeincookware.com is being retrieved as a grounding source — the information exists and is indexed — but the LLM is not synthesizing Made In as a brand recommendation from that source. Two mechanisms:

1. **Educational vs. recommendatory use:** The LLM uses Made In's own site as a reference for general category information (what PTFE is, how non-stick works) without concluding that the brand being cited is the answer to the question.

2. **Mixed-signal site:** Made In's website discusses both PTFE non-stick products and PTFE-free products. When the query requires a PTFE-free brand, the LLM reads the site as ambiguous and defaults to brands with cleaner separation.

This is a variant of Case B: the LLM knows the brand (it uses the source), but doesn't retrieve it at query time. The source is consulted as an educational authority while the brand is excluded from the recommendation.

---

## 5. Pool Segmentation: Who Owns the Absent Clusters

The use_case_family / use_case_diet absence isn't random — a different competitor set owns those queries.

**Family/health-sensitive pool** (use_case_family, use_case_diet):
- Caraway, GreenPan appear consistently — ceramic-based, marketed with lifestyle/wellness framing
- Le Creuset, Lodge appear in nutritionist/clean-eating contexts — heritage/trust framing
- The editorial sources are: bcpp.org, wellnessmama.com, naturalbabymama.com, thefooddoula.com — health advocacy and parenting content

**Performance/craft pool** (use_case_cooking hits):
- Made In appears alongside Lodge, Field Company, de Buyer
- Editorial sources: organicauthority.com, madeincookware.com, thekitchn.com, foodnetwork.com

These are distinct retrieval pools. Made In is indexed as a performance cookware brand that happens to be non-toxic — not as a health/safety-first brand. The family/pregnancy/diet pool doesn't retrieve it because that pool is populated by brands whose primary positioning is the health-safety dimension.

**Induction absence** ("non-toxic cookware for induction stoves") is a sub-signal within this: despite the 5-ply Stainless Clad being explicitly induction-compatible, Caraway, GreenPan, Our Place dominate. Those brands lead with "safe and compatible" positioning on their marketing; Made In leads with "performance and craftsmanship."

---

## 6. RP Vocabulary Analysis — Fit and Non-Fit

**RP1 Inverse (generic-on, attribute-off): Partial fit**  
The pattern holds for the PFAS label axis: Made In appears on generic category queries (60%) but disappears on PFAS-label-specific queries (14%). The fit is directionally correct.  
*But:* Made In does well on some attribute queries — "non-toxic carbon steel" pos=2, "heavy metal free" pos=2 — so the suppression is not uniformly attribute-type. The suppression is specifically on queries that use chemical label vocabulary tied to PTFE/PFAS.

**RP2 (use-context pool segmentation): Fits the use_case splits**  
Made In is indexed in the performance use-case pool (cooking eggs, searing, everyday cooking) and absent from the protective/lifestyle pool (families, pregnancy, keto, nutritionists). This matches RP2's pool segmentation logic: different query contexts pull from different editorial pools.  
*New nuance:* The segmentation axis isn't just "use context" — it's the underlying *identity of the searcher*. Performance cooks vs. health-protective caregivers trigger different retrieval pools.

**RP3 (source structural lock-in): Novel variant observed**  
The "source-cited-but-brand-absent" pattern (madeincookware.com as source in 11 absent queries) is a RP3-adjacent phenomenon but inverted: normally RP3 describes lock-in to a *third-party editorial source*. Here, Made In's own domain is being indexed without translating to brand citation. The editorial site structure isn't failing to index Made In — it's failing to convert that indexing into a recommendation.

**RP4 (competitor context absence): Not clearly tested here**  
The main 17-prompt audit found Made In present in the GreenPan alternatives query. This audit didn't re-probe competitor framing, so no new signal.

**RP5 (specificity-driven list compression): Doesn't fit**  
Made In handles specificity well when it's in the right pool — pos=1 on "best carbon steel skillet", pos=1 on "non-toxic pan for cooking eggs". The issue isn't specificity → compression. Made In has strong specific-query coverage *within its material identity pool*. The absences are pool-exclusion, not compression.

**Pattern that exceeds current RP vocabulary:**  
*Credential-under-label suppression via portfolio ambiguity.* Made In's PFAS-free credential exists in the LLM's grounding sources (own site indexed), is verifiable (third-party testing), and is sometimes cited (trust framing). But when the query uses PTFE/Teflon/forever-chemicals vocabulary, the mixed portfolio creates an eligibility ambiguity that excludes the brand. This isn't cleanly RP1 (it's not a generic vs. attribute split), isn't RP5 (it's not compression), and isn't RP3 (it's not editorial source access). It's a brand-level eligibility disambiguation failure driven by portfolio composition.

---

## 7. Summary: Three Distinct Suppression Mechanisms

**Mechanism 1 — Chemical label exclusion (primary)**  
PFAS/PTFE/Teflon-label queries → near-zero presence. Root cause: mixed portfolio creates eligibility ambiguity. GreenPan/Caraway win because their identity is unambiguous. Made In's own site is consulted but the brand isn't cited. Affects: pfas_label, teflon_framing, most of other_attribute.

**Mechanism 2 — Pool-identity mismatch (secondary)**  
Health-protective/lifestyle searcher contexts → zero presence. Root cause: Made In is indexed as a performance brand, not a health-advocacy brand. The family/pregnancy/nutrition pool is populated by different editorial sources and brands with different primary positioning. Affects: use_case_family, use_case_diet, discovery.

**Mechanism 3 — Price tier exclusion (tertiary)**  
Value queries → zero presence. Root cause: Made In is premium-priced and is simply not included in sub-$200 or "best value" roundups. This is not a framing or content problem — it's a product positioning reality that has a corresponding content gap (no non-toxic budget-segment Made In content exists). Affects: value_framing.

Mechanisms 1 and 2 are actionable via content intervention. Mechanism 3 is not (without a product repositioning).
