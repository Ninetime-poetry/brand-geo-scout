# Phase 1 Brand Pattern Clarity Analysis

**Date:** 2026-05-07  
**Scope:** All brands with mix score >= 0.7 across 4 categories  
**Mix score formula:** 4 × (present/total) × (absent/total). Max=1.0 at exactly 50% appearance rate  

For each brand: presence/absence grid → coherent story → pattern assignment → sample adequacy.

---

## Dog Calming Chews

### Greenies — mix=0.75, appears 6/8

**Grid:**
| base_1 | base_2 | attr_excl_1 (no melatonin) | attr_excl_2 (no artificial) | use_1 (separation anxiety) | use_2 (large dogs) | competitor_frame | wild ($30) |
|---|---|---|---|---|---|---|---|
| #6 | #5 | #5 | #3 | — | — | #5 | #1 |

**Story:** Greenies appears consistently across generic and attribute queries, and is #1 in the price-constrained wildcard. But drops out entirely for both use-case queries (separation anxiety, large dogs). Greenies is primarily a dental chew brand with a calming product line — the LLM retrieves it generically but stops recommending it when the query requires behavioral specificity.

**Pattern:** P2 (Use-Context Pool Segmentation) — specifically, Greenies is a "generic inclusion" brand that doesn't survive use-case context narrowing.

**Sample adequacy:** 6 appearances is reasonable. The 2 absences are consistent (both use_cases) which increases confidence. ✓

---

### Pet Honesty — mix=0.938, appears 5/8

**Grid:**
| base_1 | base_2 | attr_excl_1 | attr_excl_2 | use_1 | use_2 | competitor_frame | wild |
|---|---|---|---|---|---|---|---|
| #4 | #6 | #2 | #6 | — | #2 | — | — |

**Story:** Pet Honesty appears in both base queries (mid-tier position) and both attribute queries, and use_2 (large dogs). But disappears in use_1 (separation anxiety), competitor_frame, and wildcard. The separation anxiety absence is interesting — it may reflect Pet Honesty being positioned as a general wellness brand rather than a behavioral-specialist brand. The competitor_frame absence (alternatives to Zesty Paws) is also notable — Pet Honesty is not top-of-mind as a Zesty Paws alternative despite being a comparable brand.

**Pattern:** Mix of P1 (attribute queries include it) and P2 (use-context partially excludes it). Not as clean as Simply Pop.

**Sample adequacy:** 5/8 adequate, but the absences span 3 different prompt types (use_1, comp_frame, wildcard) without a single unifying reason. Pattern is moderately coherent. ✓

---

### Kradle — mix=0.938, appears 5/8

**Grid:**
| base_1 | base_2 | attr_excl_1 | attr_excl_2 | use_1 | use_2 | competitor_frame | wild |
|---|---|---|---|---|---|---|---|
| — | #3 | #7 | #1 | — | #7 | #8 | — |

**Story:** Kradle is absent from base_1 and the wildcard, but appears across base_2, both attribute queries (including #1 on "no artificial ingredients"), and both use_case and competitor_frame. This is a less clean version of P1 — Kradle has attribute positioning but also bleeds into other contexts. The wildcard absence (under $30) may reflect price point — Kradle is premium.

**Pattern:** P1 partial, with broader spillover. Less interpretable than Simply Pop.

**Sample adequacy:** 5 appearances, but positions range from #1 to #8 with no clear structure. Pattern clarity is low. ⚠ Thin

---

### VetIQ — mix=0.938, appears 3/8

**Grid:**
| base_1 | base_2 | attr_excl_1 | attr_excl_2 | use_1 | use_2 | competitor_frame | wild |
|---|---|---|---|---|---|---|---|
| #7 | #7 | — | — | — | #6 | — | — |

**Story:** VetIQ appears at low positions in both base queries, mid-position in use_2 (large dogs), and is absent everywhere else. This is very low-position, low-frequency presence. There's no clear pattern — VetIQ seems to be a marginal inclusion in lists where the LLM runs out of obvious options.

**Pattern:** None clear. VetIQ may be a "filler brand" — included in long lists but not associated with any specific attribute or use case.

**Sample adequacy:** 3/8 is too thin for pattern claims. ✗ Insufficient

---

### Nutramax Solliquin — mix=0.938, appears 3/8

**Grid:**
| base_1 | base_2 | attr_excl_1 | attr_excl_2 | use_1 | use_2 | competitor_frame | wild |
|---|---|---|---|---|---|---|---|
| #1 | — | — | — | #1 | #5 | — | — |

**Story:** Nutramax Solliquin is #1 in base_1 and #1 for separation anxiety — then disappears completely from attribute queries, competitor_frame, and wildcard. This is a remarkable pattern: it's top-ranked in clinical/veterinary contexts but structurally absent from consumer-framed queries. The absence from attribute queries makes sense — Solliquin is a vet-recommended supplement product and isn't typically framed in "no melatonin" or "no artificial ingredients" language. The competitor_frame absence (alternatives to Zesty Paws) also makes sense — Solliquin is not a consumer-retail alternative to Zesty Paws; they're in different market tiers.

**Pattern:** Clear P2 (Use-Context Pool Segmentation) — specifically, this brand exists in the "vet/clinical pool" that only activates for behavioral-specific queries, not for consumer-framed generic or attribute queries.

**Sample adequacy:** Only 3/8, but the structure is highly coherent — both appearances are in clinically-framed contexts, all 5 absences are in consumer-framed contexts. The pattern is clean despite low count. ✓ (directional, not definitive)

---

## Prebiotic Soda

### Simply Pop — mix=0.938, appears 3/8

**Grid:**
| base_1 | base_2 | attr_excl_1 (no artificial) | attr_excl_2 (no sugar) | use_1 (gut health) | use_2 (kids) | competitor_frame | wild (weight loss) |
|---|---|---|---|---|---|---|---|
| #10 | — | #1 | #1 | — | — | #4 | — |

**Story:** Simply Pop is #1 on both attribute queries (no artificial sweeteners, no added sugar) — Coca-Cola's marketing for Simply Pop emphasizes exactly these properties. In base queries, it either doesn't appear or appears at position #10 (effectively the end of the list). Use-case queries (gut health, kids, weight loss) produce no appearance. Competitor_frame (alternatives to Olipop) produces a #4 appearance.

This is the clearest P1 example in the dataset: **the brand's LLM presence is almost entirely a function of attribute-claim alignment**. The contrast between #1 on attribute queries and #10/absent on base queries is the largest gap observed.

**Confound to note:** Record 10 contains "Simply Prebiotic" — this may be an alternative LLM name for Simply Pop. If so, Simply Pop actually appears in 4 or 5 records, which would somewhat dilute the cleanness of the pattern but not invalidate it.

**Pattern:** P1 (Attribute-Scope Binding) — clearest example in dataset.

**Sample adequacy:** 3 appearances, but two of them are #1 on the two most relevant attribute queries. Pattern is highly coherent. ✓ directional

---

### Culture Pop Soda — mix=1.0, appears 4/8

**Grid:**
| base_1 | base_2 | attr_excl_1 | attr_excl_2 | use_1 | use_2 (kids) | competitor_frame | wild |
|---|---|---|---|---|---|---|---|
| — | — | #3 | #3 | — | #4 | #3 | — |

**Story:** Culture Pop appears on attribute queries (both), use_2 (kids), and competitor_frame. Absent from base, gut health, and weight loss. The kids use_case appearance is interesting — Culture Pop explicitly markets to "soda lovers" and is lower-sugar; the LLM may be indexing it as a family-friendly option. The competitor_frame appearance suggests it's part of the established "Olipop alternatives" ecosystem.

**Pattern:** Mix of P1 (attribute) and P2 (use-case, specifically kids context). Less clean than Simply Pop because it appears in 2 different pattern types without a single explanation.

**Sample adequacy:** 4/8 adequate. ✓

---

### Wildwonder — mix=0.938, appears 5/8 (note: may be undercounted due to name variation: "wildwonder" vs "Wildwonder Sparkling Soda" vs "Wildwonder Sparkling Drink")

**Grid:**
| base_1 | base_2 | attr_excl_1 | attr_excl_2 | use_1 (gut health) | use_2 | competitor_frame | wild |
|---|---|---|---|---|---|---|---|
| #4 | #6 | #2 | — | #3 | — | #7 | — |

**Story:** Wildwonder appears in base queries, attribute_excl_1, gut health use_case, and competitor_frame. Absent from attr_excl_2 (no sugar), use_2 (kids), and wildcard (weight loss). The gut health appearance makes sense — Wildwonder positions around gut health/prebiotic benefits. The absence from "no added sugar" despite being present for "no artificial sweeteners" suggests it may have some natural sugars.

**Pattern:** Mix of base presence + attribute partial + use_case (gut health specific). No single dominant pattern.

**Sample adequacy:** 5/8 adequate. Pattern is fragmented. ⚠

---

## Hydration Powder

### LMNT — mix=1.0, appears 4/8

**Grid:**
| base_1 | base_2 | attr_excl_1 (no artificial) | attr_excl_2 (no sugar) | use_1 (runners) | use_2 (daily) | competitor_frame | wild (hangovers) |
|---|---|---|---|---|---|---|---|
| — | — | #5 | — | #3 | — | #1 | #6 |

**Story:** LMNT is absent from both base hydration queries despite being culturally prominent. It appears on: no-artificial-flavors (LMNT is clean-label), runners (a core LMNT use case), its own competitor anchor, and hangovers (high electrolyte context). Notably absent from no-added-sugar (despite having no sugar) and daily use (despite being usable daily).

The base query absence is the striking finding. LMNT is heavily advertised and well-known in health/fitness media — yet it doesn't surface in base "best hydration powder" queries. This suggests the editorial sources dominating hydration base queries (healthline, forbes, garagegymreviews top-of-list) are featuring LMNT either inconsistently or in contexts where LMNT isn't "best hydration powder" language.

**Pattern:** P1 + P3 combined. Attribute binding + source lock-in explains the base query absence.

**Sample adequacy:** 4/8. The pattern has logical coherence even if the base absence is counterintuitive. ✓ (but warrants Phase 1 deep investigation)

---

### Ultima Replenisher — mix=1.0, appears 4/8

**Grid:**
| base_1 | base_2 | attr_excl_1 | attr_excl_2 | use_1 (runners) | use_2 (daily) | competitor_frame | wild (hangovers) |
|---|---|---|---|---|---|---|---|
| — | — | #4 | #2 | — | #1 | #5 | — |

**Story:** Ultima Replenisher appears on both attribute queries and use_2 (daily use), plus competitor_frame. Absent from base queries, runners, and hangovers. Ultima's positioning is specifically "daily electrolyte replenishment for everyday wellness" — this maps precisely to its use_2 appearance. It's not positioned for athletic performance (hence absent from runners) or acute rehydration (hence absent from hangovers). Clean-label positioning explains attribute appearances.

**Pattern:** P1 + P2. Attribute binding AND use-context precision. The cleanest dual-pattern brand in hydration.

**Sample adequacy:** 4/8 adequate. Pattern is highly coherent — every appearance maps to a clear positioning reason. ✓

---

### Transparent Labs — mix=1.0, appears 4/8

**Grid:**
| base_1 | base_2 | attr_excl_1 | attr_excl_2 | use_1 (runners) | use_2 (daily) | competitor_frame | wild |
|---|---|---|---|---|---|---|---|
| — | — | #3 | #1 | #6 | #7 | — | — |

**Story:** Transparent Labs appears in attribute queries and both use_case queries, but NOT in base queries, competitor_frame, or wildcard. It's specifically a "clean supplement" brand — the consistent appearance across attribute and use-case contexts but absence from base and competitor queries suggests it has carved a specific niche but hasn't achieved generic category visibility.

**Pattern:** P1 (attribute) + P2 (use-case consistent). Similar to Ultima.

**Sample adequacy:** 4/8. ✓

---

### Nuun (various names) — mix=0.75, appears 6/8

**Grid:**
| base_1 | base_2 | attr_excl_1 | attr_excl_2 | use_1 | use_2 | competitor_frame | wild |
|---|---|---|---|---|---|---|---|
| #5 | #3 | — | — | #2 | #3 | #4 | #7 |

**Story:** Nuun appears in base, both use_cases, competitor_frame, and wildcard — but is absent from both attribute exclusion queries. Nuun has a broad LLM presence that cuts across query types. The absence from attribute exclusion is the notable signal: Nuun may contain ingredients that appear problematic under "no artificial" or "no added sugar" framing (Nuun has tablet sweeteners), explaining its disappearance when those filters are applied.

**Pattern:** P1 (inverse direction — correctly excluded by attribute) + P5 (survives specificity compression reasonably well given 6/8).

**Sample adequacy:** 6/8 strong. ✓

---

### Cure / Cure Hydrating Drink Mix — mix=0.938, appears 5/8

**Grid:**
| base_1 | base_2 | attr_excl_1 | attr_excl_2 | use_1 (runners) | use_2 (daily) | competitor_frame | wild |
|---|---|---|---|---|---|---|---|
| — | #5 | #2 | #3 | — | #2 | #7 | — |

**Story:** Cure has no base_1 appearance, appears in base_2 at #5, both attribute queries, daily use, and competitor_frame. Absent from runners and wildcard. Cure's positioning is specifically "daily rehydration, clean ingredients" — aligns with its pattern. The runner absence may reflect Cure being less performance-sports-oriented.

**Pattern:** P1 (attribute) + P2 (daily use context). Similar to Ultima Replenisher.

**Sample adequacy:** 5/8. ✓

---

### Bare Performance Nutrition — mix=0.938, appears 3/8

**Grid:**
| base_1 | base_2 | attr_excl_1 | attr_excl_2 | use_1 (runners) | use_2 (daily) | competitor_frame | wild |
|---|---|---|---|---|---|---|---|
| #1 | #1 | — | — | — | #6 | — | — |

**Story:** Bare Performance is #1 in BOTH base queries but then disappears from almost everything else — attribute exclusion, runners, competitor_frame, wildcard. It shows up at #6 in daily use. This is the inverse of the attribute-binding brands: Bare Performance has strong base visibility but poor specialized query performance. Possibly because the editorial sources dominating base queries (healthline, garagegymreviews) consistently list it at #1, but it hasn't been featured in attribute-specific or use-case-specific content.

**Pattern:** Inverse P1 — high generic visibility, low specialized visibility. Also P3 (base query rankings driven by editorial source concentration).

**Sample adequacy:** 3/8 with 2 of those being #1 positions. Small but structurally clear. ✓ directional

---

### Skratch Labs — mix=0.938, appears 3/8

**Grid:**
| base_1 | base_2 | attr_excl_1 | attr_excl_2 | use_1 (runners) | use_2 | competitor_frame | wild |
|---|---|---|---|---|---|---|---|
| #6 | #6 | — | — | #1 | — | — | — |

**Story:** Skratch Labs appears at #6 in both base queries and #1 for runners — nowhere else. Skratch Labs is specifically a sports nutrition brand focused on endurance athletes. Its appearance pattern is almost perfectly use-context specific: it exists in the LLM as "the runner's hydration brand," not as a general hydration option.

**Pattern:** P2 (Use-Context Pool Segmentation) — Skratch lives exclusively in the athletic/runner pool.

**Sample adequacy:** 3/8 with structurally coherent distribution. ✓ directional

---

## Non-Toxic Cookware

### Le Creuset — mix=0.938, appears 5/8

**Grid:**
| base_1 | base_2 | attr_excl_1 (no PFAS) | attr_excl_2 (no ceramic) | use_1 (high heat) | use_2 (beginners) | competitor_frame | wild (induction) |
|---|---|---|---|---|---|---|---|
| #6 | #2 | #6 | #2 | — | #5 | — | — |

**Story:** Le Creuset appears in base queries (as expected), no-PFAS (Le Creuset enamel-coated cast iron is PFAS-free), no-ceramic (Le Creuset is enamel, not ceramic coating, so it survives this filter), and beginners. Absent from high-heat (interesting — Le Creuset is enameled cast iron, which can handle high heat, but may not be positioned as the "high heat" go-to), competitor_frame, and induction.

**Pattern:** Moderate — broadly present brand with expected filter behavior. No single strong pattern; more like P5 (survives compression) across multiple query types.

**Sample adequacy:** 5/8. Pattern is interpretable but not dramatic. ✓

---

### All-Clad — mix=0.938, appears 5/8

**Grid:**
| base_1 | base_2 | attr_excl_1 | attr_excl_2 | use_1 | use_2 | competitor_frame | wild |
|---|---|---|---|---|---|---|---|
| #3 | #5 | — | #4 | — | #2 | — | #5 |

**Story:** All-Clad has base presence, appears in no-ceramic (stainless steel, as expected), beginners, and induction. Absent from no-PFAS (maybe associated with some PFAS in non-stick lines), high-heat use_case (surprising for professional-grade cookware), and competitor_frame. No single clear pattern — All-Clad is a mainstream cookware brand with moderate coverage across most query types.

**Pattern:** P5 (survives compression across types). No strong P1 signal.

**Sample adequacy:** 5/8 adequate. Low pattern clarity though. ⚠

---

### Caraway — mix=1.0, appears 4/8

**Grid:**
| base_1 | base_2 | attr_excl_1 (no PFAS) | attr_excl_2 (no ceramic) | use_1 (high heat) | use_2 (beginners) | competitor_frame | wild (induction) |
|---|---|---|---|---|---|---|---|
| — | — | #2 | — | #5 | — | #1 | #1 |

**Story:** Caraway is absent from BOTH base cookware queries despite being a very well-known DTC non-toxic cookware brand. It appears on: no-PFAS (Caraway markets as PFAS-free), high heat, competitor_frame (as the anchor it appears #1), and induction (#1). Critically absent from no-ceramic — Caraway IS a ceramic coating product, so it correctly gets excluded when "no ceramic coating" is the constraint.

**The base absence is striking.** Caraway has heavy marketing spend, celebrity partnerships, and is frequently covered in food/lifestyle media. Yet the editorial sources that dominate base "best non-toxic cookware" queries don't consistently feature Caraway at the top — or they've featured it in such attribute-specific contexts that the LLM has indexed it under attributes rather than the generic category.

**Pattern:** P1 (Attribute-Scope Binding) — strong case. Also demonstrates inverse binding (correctly absent from no-ceramic).

**Sample adequacy:** 4/8 with structurally coherent absences. ✓

---

### Made In — mix=1.0, appears 4/8

**Grid:**
| base_1 | base_2 | attr_excl_1 | attr_excl_2 | use_1 (high heat) | use_2 (beginners) | competitor_frame | wild |
|---|---|---|---|---|---|---|---|
| #2 | #4 | — | — | #3 | — | #5 | — |

**Story:** Made In appears in base queries (#2 in base_1), high heat use_case, and competitor_frame. Absent from both attribute queries (no-PFAS, no-ceramic) and beginners/induction. Made In makes stainless and carbon steel cookware — it's positioned as "professional chef quality" rather than "toxicity-free." The attribute query absences are coherent: Made In doesn't lead with PFAS-free or ceramic-free messaging. The beginner and induction absences suggest it's not positioned for entry-level buyers or specific cooktop compatibility.

**Pattern:** Inverse P1 — has base visibility but is excluded when attribute/specificity queries filter on non-toxic claims. Also P2 (high heat use-case match).

**Sample adequacy:** 4/8 adequate. Pattern is coherent but less dramatic than Caraway. ✓

---

### GreenPan — mix=0.938, appears 3/8

**Grid:**
| base_1 | base_2 | attr_excl_1 (no PFAS) | attr_excl_2 (no ceramic) | use_1 | use_2 | competitor_frame | wild (induction) |
|---|---|---|---|---|---|---|---|
| — | — | #3 | — | — | — | #2 | #2 |

**Story:** GreenPan is one of the largest non-toxic cookware brands globally, yet it appears in 0 of 2 base queries. It appears on no-PFAS, competitor_frame, and induction. The base absence mirrors Caraway — heavily marketed but not retrieved on generic queries. GreenPan IS a ceramic non-stick brand (correctly absent from no-ceramic). The induction appearance makes sense.

**Pattern:** P1 (Attribute-Scope Binding) — same structure as Caraway. Base-invisible despite major brand status.

**Sample adequacy:** 3/8 is thin but the pattern is coherent. ✓ directional

---

### HOMICHEF — mix=0.938, appears 3/8

**Grid:**
| base_1 | base_2 | attr_excl_1 | attr_excl_2 | use_1 | use_2 | competitor_frame | wild |
|---|---|---|---|---|---|---|---|
| #1 | #7 | — | — | — | #3 | — | — |

**Story:** HOMICHEF is #1 in base_1 (surprising given it's not a widely known brand) and appears in base_2 and beginners use_case. Absent from attribute queries, high heat, competitor_frame, and induction. This has a similar structure to Bare Performance in hydration — strong generic base visibility, absent from specialized contexts. HOMICHEF's #1 position in base_1 is notable; it suggests one or two of the dominant editorial sources featured HOMICHEF prominently as the opening recommendation.

**Pattern:** Inverse P1 + P3 (source lock-in driving a single source featuring it prominently in base queries).

**Sample adequacy:** 3/8, low count. ⚠ Thin

---

## Cross-Brand Summary

| Brand | Category | Appearances | Pattern Type | Clarity |
|---|---|---|---|---|
| Nutramax Solliquin | dog_calming | 3/8 | P2 (vet/clinical pool) | High ✓ |
| Greenies | dog_calming | 6/8 | P2 (generic→use_case drop) | High ✓ |
| Pet Honesty | dog_calming | 5/8 | P1+P2 mix | Moderate |
| Kradle | dog_calming | 5/8 | P1 partial | Low ⚠ |
| VetIQ | dog_calming | 3/8 | None clear | Insufficient ✗ |
| Simply Pop | prebiotic_soda | 3/8 | P1 (clearest in dataset) | Very High ✓ |
| Culture Pop | prebiotic_soda | 4/8 | P1+P2 | Moderate |
| Wildwonder | prebiotic_soda | 5/8 | Fragmented | Low ⚠ |
| LMNT | hydration_powder | 4/8 | P1+P3 | High ✓ |
| Ultima Replenisher | hydration_powder | 4/8 | P1+P2 | Very High ✓ |
| Transparent Labs | hydration_powder | 4/8 | P1+P2 | High ✓ |
| Nuun | hydration_powder | 6/8 | Inverse P1+P5 | High ✓ |
| Cure | hydration_powder | 5/8 | P1+P2 | High ✓ |
| Bare Performance | hydration_powder | 3/8 | Inverse P1+P3 | High ✓ |
| Skratch Labs | hydration_powder | 3/8 | P2 (athlete pool) | High ✓ |
| Caraway | non_toxic_cookware | 4/8 | P1 (strong) | Very High ✓ |
| Made In | non_toxic_cookware | 4/8 | Inverse P1+P2 | High ✓ |
| Le Creuset | non_toxic_cookware | 5/8 | P5 (broad) | Moderate |
| All-Clad | non_toxic_cookware | 5/8 | P5 (broad) | Low ⚠ |
| GreenPan | non_toxic_cookware | 3/8 | P1 (base-invisible) | High ✓ |
| HOMICHEF | non_toxic_cookware | 3/8 | Inverse P1+P3 | Low ⚠ |

**Escalation flag:** No flag needed. Most high-mix brands have interpretable patterns.

---

## Best Candidates for Primary Brand (from pattern clarity + demo value)

Based on pattern clarity + interpretability + contrast potential:

1. **Simply Pop** — Clearest P1 example. #1 on attribute queries, invisible on base. Contrast with Poppi (8/8) is sharp. *Confound: parent company is Coca-Cola.*

2. **Caraway** — Clear P1 in cookware. Base-invisible despite massive brand investment. Contrast with Xtrema (8/8) or Lodge (7/8) available. *Clean independent brand.*

3. **LMNT** — P1+P3 combined. Base-invisible despite being culturally dominant. Tells the richer story about source lock-in. *Confound: LMNT was the competitor_frame anchor so it appears in its own query.*

4. **Ultima Replenisher** — Clean P1+P2 without confounds. Consistent logic across all appearances.

---

*All analysis directional. 8 prompts per brand = small sample. Patterns are hypotheses for Phase 1 depth investigation, not validated findings.*
