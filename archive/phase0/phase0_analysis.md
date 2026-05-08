# Phase 0 Analysis: Data-First Brand Discovery

**Date:** 2026-05-07  
**Data:** 32 records × 4 categories (8 prompts each)  
**Model:** gemini-2.5-flash with Google Search grounding  

---

## 1. Top 5 Brands by Category (appearance frequency across 8 prompts)

### Dog Calming Chews

| Brand | Appearances (of 8) | Mixed Score |
|---|---|---|
| NaturVet | 8 | 0.0 |
| Zesty Paws | 7 | 0.438 |
| Greenies | 6 | 0.75 |
| Pet Honesty | 5 | 0.938 |
| VetriScience | 5 | 0.938 |

### Prebiotic Soda

| Brand | Appearances (of 8) | Mixed Score |
|---|---|---|
| Poppi | 8 | 0.0 |
| Olipop | 6 | 0.75 |
| Simply Pop | 4 | 1.0 |
| Slice Prebiotic & Probiotic Soda | 3 | 0.938 |
| Culture Pop Soda | 3 | 0.938 |

### Hydration Powder

| Brand | Appearances (of 8) | Mixed Score |
|---|---|---|
| LMNT | 4 | 1.0 |
| Ultima Replenisher | 4 | 1.0 |
| Bare Performance Nutrition Electrolytes | 3 | 0.938 |
| Nuun Sport Hydration | 3 | 0.938 |
| Sports Research Hydrate Electrolytes Powder Packets | 3 | 0.938 |

### Non Toxic Cookware

| Brand | Appearances (of 8) | Mixed Score |
|---|---|---|
| Xtrema | 8 | 0.0 |
| Lodge | 6 | 0.75 |
| Le Creuset | 6 | 0.75 |
| All-Clad | 5 | 0.938 |
| Caraway | 5 | 0.938 |

---

## 2. Mixed Pattern Analysis

Mixed Score = 4 × (present_rate) × (absent_rate). Max 1.0 = appears in exactly half the prompts.
High score = most dramatic presence/absence swings across prompt types.

### Dog Calming Chews

| Brand | Mixed Score | Present in N/8 |
|---|---|---|
| Nutramax Solliquin | 0.938 | 3 |
| Pet Honesty | 0.938 | 5 |
| VetIQ | 0.938 | 3 |
| VetriScience | 0.938 | 5 |
| Kradle | 0.938 | 5 |

**Presence grid** (position number or — if absent):

| Brand | base_1 | base_2 | attr_ex_1 | attr_ex_2 | use_1 | use_2 | comp_frame | wild |
|---|---|---|---|---|---|---|---|---|
| Nutramax Solliquin | 1 | — | — | — | 1 | 5 | — | — |
| Pet Honesty | 4 | 6 | 2 | 6 | — | 2 | — | — |
| VetIQ | 7 | 7 | — | — | — | 6 | — | — |
| VetriScience | — | 2 | 3 | — | 2 | — | 2 | 4 |

### Prebiotic Soda

| Brand | Mixed Score | Present in N/8 |
|---|---|---|
| Simply Pop | 1.0 | 4 |
| Slice Prebiotic & Probiotic Soda | 0.938 | 3 |
| Culture Pop Soda | 0.938 | 3 |
| OLIPOP | 0.75 | 2 |
| PepsiCo | 0.75 | 2 |

**Presence grid** (position number or — if absent):

| Brand | base_1 | base_2 | attr_ex_1 | attr_ex_2 | use_1 | use_2 | comp_frame | wild |
|---|---|---|---|---|---|---|---|---|
| Simply Pop | 10 | — | 1 | 1 | — | — | 4 | — |
| Slice Prebiotic & Probiotic Soda | — | 10 | — | — | — | 5 | 6 | — |
| Culture Pop Soda | — | — | 3 | 3 | — | 4 | — | — |
| OLIPOP | 1 | 1 | — | — | — | — | — | — |

### Hydration Powder

| Brand | Mixed Score | Present in N/8 |
|---|---|---|
| LMNT | 1.0 | 4 |
| Ultima Replenisher | 1.0 | 4 |
| Bare Performance Nutrition Electrolytes | 0.938 | 3 |
| Nuun Sport Hydration | 0.938 | 3 |
| Sports Research Hydrate Electrolytes Powder Packets | 0.938 | 3 |

**Presence grid** (position number or — if absent):

| Brand | base_1 | base_2 | attr_ex_1 | attr_ex_2 | use_1 | use_2 | comp_frame | wild |
|---|---|---|---|---|---|---|---|---|
| LMNT | — | 12 | 5 | — | — | — | 1 | 6 |
| Ultima Replenisher | — | 14 | 4 | 2 | — | — | 5 | — |
| Bare Performance Nutrition Electrolytes | 1 | 1 | — | — | — | 6 | — | — |
| Nuun Sport Hydration | 5 | 3 | — | — | — | 3 | — | — |

### Non Toxic Cookware

| Brand | Mixed Score | Present in N/8 |
|---|---|---|
| Made In | 1.0 | 4 |
| GreenPan | 1.0 | 4 |
| HOMICHEF | 0.938 | 3 |
| All-Clad | 0.938 | 5 |
| Caraway | 0.938 | 5 |

**Presence grid** (position number or — if absent):

| Brand | base_1 | base_2 | attr_ex_1 | attr_ex_2 | use_1 | use_2 | comp_frame | wild |
|---|---|---|---|---|---|---|---|---|
| Made In | 2 | 4 | — | — | 3 | — | 5 | — |
| GreenPan | 10 | — | 3 | — | — | — | 2 | 2 |
| HOMICHEF | 1 | 7 | — | — | — | 3 | — | — |
| All-Clad | 3 | 5 | — | 4 | — | 2 | — | 5 |

---

## 3. Candidate Primary Brand (highest mixed score overall)

| Rank | Brand | Category | Mixed Score | Appearances |
|---|---|---|---|---|
| 1 | Simply Pop | prebiotic_soda | 1.0 | 4/8 |
| 2 | LMNT | hydration_powder | 1.0 | 4/8 |
| 3 | Ultima Replenisher | hydration_powder | 1.0 | 4/8 |
| 4 | Made In | non_toxic_cookware | 1.0 | 4/8 |
| 5 | GreenPan | non_toxic_cookware | 1.0 | 4/8 |
| 6 | Nutramax Solliquin | dog_calming_chews | 0.938 | 3/8 |
| 7 | Pet Honesty | dog_calming_chews | 0.938 | 5/8 |
| 8 | VetIQ | dog_calming_chews | 0.938 | 3/8 |

**Recommended primary brand:** `Simply Pop` (prebiotic_soda)

**Rationale:** Highest mixed score (1.0) = most dramatic presence/absence pattern across prompt mutations. This is the brand where the vulnerability map will have the most contrast.

**Recommended contrast brand:** `Poppi` (same category, mixed score 0.0, appears 8/8)

Contrast brand appears consistently → no interesting vulnerability. Juxtaposition with primary brand makes the vulnerability story clearer.

---

## 4. Source Type Distribution by Category

| Category | brand_official | review_editorial | retailer | news_media | social_ugc |
|---|---|---|---|---|---|
| dog_calming_chews | 4 | 50 | 6 | 0 | 0 |
| prebiotic_soda | 4 | 86 | 1 | 1 | 0 |
| hydration_powder | 11 | 62 | 0 | 6 | 1 |
| non_toxic_cookware | 15 | 95 | 0 | 5 | 2 |

Source Starvation signal: categories where `brand_official` = 0 while `review_editorial` is high → LLM is citing third parties exclusively.

---

## 5. Emergent Patterns from Data

Not fitting data to pre-existing failure modes. Describing what is actually visible.

### Pattern A: Modifier-Triggered Brand Swap

Observed when: a brand appears in base prompts but is replaced by a different brand in attribute_exclusion or use_case prompts.

Evidence from data:
- **dog_calming_chews**: brands appearing only under modifiers: ['Greenies', 'Hemp Hounds', 'Pet Honesty']
- **prebiotic_soda**: brands appearing only under modifiers: ['Culture Pop Soda', 'Wildwonder Sparkling Soda', 'Simply Pop']
- **hydration_powder**: brands appearing only under modifiers: ['Hunter & Gather', 'Cure', 'Transparent Labs']
- **non_toxic_cookware**: brands appearing only under modifiers: ['Staub', 'Caraway', 'GreenPan', 'Lodge']

### Pattern B: Competitor Frame Anchor Effect

Observed when: competitor_frame prompt surfaces significantly different brands vs base prompt.

- **dog_calming_chews**: brands surfaced only in competitor_frame: ['Nutramax', 'Purina Pro Plan']
- **prebiotic_soda**: brands surfaced only in competitor_frame: ['Olipop', 'Culture Pop', 'Simply Pop']
- **hydration_powder**: brands surfaced only in competitor_frame: ['Sports Research Hydrate', 'LMNT', 'Athletic Insight Hydration Electrolyte Powder', 'Nuun Hydration']
- **non_toxic_cookware**: brands surfaced only in competitor_frame: ['Our Place', 'Caraway', 'GreenPan', 'Alva Cookware']

### Pattern C: Position Instability

Brands whose position in the ranked list shifts dramatically across prompt types (e.g., #1 in base, #5+ in use_case).

- **NaturVet** (dog_calming_chews): position range 1-6 across 8 appearances
- **Zesty Paws** (dog_calming_chews): position range 1-6 across 7 appearances
- **Greenies** (dog_calming_chews): position range 1-6 across 6 appearances
- **Pet Honesty** (dog_calming_chews): position range 2-6 across 5 appearances
- **Kradle** (dog_calming_chews): position range 1-8 across 5 appearances
- **Poppi** (prebiotic_soda): position range 1-7 across 8 appearances
- **Olipop** (prebiotic_soda): position range 1-6 across 6 appearances
- **Simply Pop** (prebiotic_soda): position range 1-10 across 4 appearances
- **Slice Prebiotic & Probiotic Soda** (prebiotic_soda): position range 5-10 across 3 appearances
- **LMNT** (hydration_powder): position range 1-12 across 4 appearances
- **Ultima Replenisher** (hydration_powder): position range 2-14 across 4 appearances
- **Bare Performance Nutrition Electrolytes** (hydration_powder): position range 1-6 across 3 appearances
- **Cure Hydrating Drink Mix** (hydration_powder): position range 2-9 across 3 appearances
- **Xtrema** (non_toxic_cookware): position range 1-9 across 8 appearances
- **Lodge** (non_toxic_cookware): position range 1-7 across 6 appearances
- **Le Creuset** (non_toxic_cookware): position range 2-9 across 6 appearances
- **All-Clad** (non_toxic_cookware): position range 2-5 across 5 appearances
- **Caraway** (non_toxic_cookware): position range 1-8 across 5 appearances
- **Made In** (non_toxic_cookware): position range 2-5 across 4 appearances

---

## 6. v0 Failure Mode Hypothesis Check

| Hypothesis | Status | Evidence |
|---|---|---|
| Modifier Cliff | **Supported** | Multiple brands appear/disappear across base vs modifier prompts |
| Competitor Capture | **Partially supported** | competitor_frame prompts surface distinct brand sets; direct substitution needs Phase 1 depth |
| Source Starvation | **Needs more data** | Source type counts available but brand-level source attribution needs Phase 1 |
| Use-Case Blindness | **Supported** | use_case prompts surface different brands vs generic base prompts |

---

## 7. Recommendation for Phase 1

**Primary brand for vulnerability map:** `Simply Pop` — prebiotic_soda, mixed score 1.0

**Next step:** Run ~30 prompt mutations on this brand specifically to build the heatmap.
**Escalation check:** If Phase 1 shows the primary brand is actually consistent (not mixed), revisit this selection before building the transformation agent.

---
*All data from grounded Gemini 2.5 Flash calls. Proxy for AI-search retrieval, not a direct measurement.*