# Brand Selection Criteria for GEO Failure Mode Discovery Demo

**Status:** v1 — awaiting review  
**Date:** 2026-05-07  
**Purpose:** Establish objective, verifiable criteria for identifying brands suitable as triage subjects in Phase 1. Criteria are derived from the *types of observable signal we need*, not from any pre-existing brand list.

---

## Design Logic (Read Before Criteria)

The four hypothesized failure modes each require a specific observable condition to exist in the data:

| Failure Mode | What You Need to Observe It |
|---|---|
| Modifier Cliff | Brand appears on base query, disappears on modified query |
| Competitor Capture | A named alternative consistently replaces the brand |
| Source Starvation | LLM cites third-party sources, not brand's own pages |
| Use-Case Blindness | Brand appears on generic query, disappears on use-case query |

**Implication:** criteria aren't arbitrary — each one is derived from a specific observability requirement. A brand that fails Criterion 1 won't produce interpretable data at all. A brand that fails Criterion 3 makes Competitor Capture undetectable. I've labeled each criterion with which failure mode(s) it enables.

---

## Primary Criteria (Required — a brand failing any of these disqualifies itself)

---

### Criterion 1: Mid-Tier Awareness
**Enables:** All four failure modes (prerequisite for mixed pattern)

**Definition:**  
The brand is recognized within its vertical but is not a dominant cultural touchstone. It has enough public footprint for grounding to return substantive results, but not so much that LLM training data overwhelms grounding and forces consistent appearance.

**Why this matters for the demo:**  
- Brands with too-high awareness (Nike, Apple) never disappear — the data is flat. Nothing to detect.  
- Brands with too-low awareness (obscure D2C startup, <1yr old) don't appear at all — grounding returns nothing. Also flat.  
- Mixed pattern (appears sometimes, disappears under specific mutations) only exists in the middle band. This is the dramatic tension the demo needs.

**How to verify:**  
Ask: "Would a reasonably informed person outside this vertical recognize this brand name if you said it at a dinner party?"  
- Yes immediately → too high (disqualify or flag)  
- "Maybe, if they're into X" → correct band  
- "Never heard of it" → likely too low  

Secondary check: Google Trends — brand name should show consistent but not dominant search volume over 12 months. Not trending wildly up (too new) or down (dying).

---

### Criterion 2: Natural Query Modifier Surface
**Enables:** Modifier Cliff, Use-Case Blindness

**Definition:**  
The brand's category supports natural, semantically meaningful query modification — modifiers that change the implied use case, user type, constraint, or context. These modifiers must be things a real user would actually type, not artificial.

**Why this matters for the demo:**  
Modifier Cliff and Use-Case Blindness can only be detected if there are valid modifiers to test. A brand in a category with few natural modifiers can't produce these failure modes, making the demo artificially clean.

**How to verify:**  
Without research, can you generate 6+ distinct, non-trivial query modifiers for the category in 60 seconds? Examples of good modifier types:
- User type: "for beginners", "for seniors", "for athletes"  
- Constraint: "under $50", "without X ingredient", "travel size"  
- Use case: "for joint support", "for focus", "for post-workout"  
- Context: "at a desk job", "for outdoor use", "for small spaces"  

If you struggle to get to 6, the category's modifier surface is too narrow.

---

### Criterion 3: Named, Comparable Competitor Density
**Enables:** Competitor Capture

**Definition:**  
The brand operates in a category with at least 3-4 named competitors that (a) an LLM would plausibly know about, (b) are meaningfully comparable (similar positioning, price tier, or use case), and (c) are likely to appear in comparison-style queries.

**Why this matters for the demo:**  
Competitor Capture requires a specific substitution to be detectable — not just absence, but "X appeared instead." If there are no comparable named competitors, absence just looks like Use-Case Blindness. You need the substitution to be identifiable.

**How to verify:**  
Can you name 4 brand competitors in the category without looking them up? If yes, an LLM likely can too. Bonus signal: if these competitors run "vs." or comparison content (e.g., "[Brand A] vs [Brand B]"), the category has enough explicit comparison structure for Competitor Capture to manifest.

---

### Criterion 4: Active Third-Party Content Ecosystem
**Enables:** Source Starvation

**Definition:**  
The brand's category has a meaningful body of editorial, affiliate, or review content published by third parties — sites that independently review and rank products in the category. This content must be the *type* that Gemini grounding is likely to surface.

**Why this matters for the demo:**  
Source Starvation is invisible without this. If no third-party ecosystem exists, LLM grounding has nowhere to go except the brand's own site — there's no starvation to detect. The interesting signal is when the ecosystem exists but the brand's own pages are not being cited.

**How to verify:**  
Google "[category] best [product type]" — do at least 5 non-brand results appear from editorial/review sites (not just Amazon, not just Reddit, but actual editorial sites like Wirecutter equivalents, health publications, lifestyle sites)? If yes, the ecosystem exists.

---

## Supporting Criteria (Preferred — not disqualifying if absent, but improve data quality)

---

### Criterion 5: SKU or Use-Case Segmentation Within the Brand
**Enables:** Amplifies Modifier Cliff and Use-Case Blindness signals

**Definition:**  
The brand has a recognizable internal structure — either a hero product + line extensions, or a clearly differentiated product family addressing different use cases or audiences.

**Why this matters for the demo:**  
Brands with only one product type can't show intra-brand retrievability differences. A brand with a "sleep" SKU and a "focus" SKU creates the opportunity to test whether the LLM surfaces both or only one, which makes the vulnerability map richer.

**How to verify:**  
Does the brand's own website have more than one distinct product category? Are those categories differentiated by use case (not just flavor/size)?

---

### Criterion 6: Purchase-Intent Query Category
**Enables:** Demo realism; makes the GEO case intuitive to non-technical audience

**Definition:**  
The brand operates in a category where it is natural and common for people to ask an AI assistant "what's the best X for Y" with buying intent. The query structure must be something a real consumer would actually type.

**Why this matters for the demo:**  
GEO's business case rests on AI search influencing purchase decisions. If the category doesn't have purchase-intent queries (e.g., a news brand, a purely informational service), the demo's business relevance is diminished. GR0 is a marketing agency — their clients care about conversion.

**How to verify:**  
Would a person realistically ask a chatbot for a product recommendation in this category before buying? Categories with high natural fit: supplements, skincare, pet products, beverages, fitness equipment, software tools, home goods. Lower fit: insurance, utilities, B2B services, news publishers.

---

### Criterion 7: Grounding-Accessible Public Presence
**Enables:** Operational — without this, we can't run Phase 1

**Definition:**  
The brand has sufficient publicly indexed content (brand site, press coverage, reviews, social) that Gemini grounding can return substantive results. This is not about awareness — it's about content indexability.

**Why this matters for the demo:**  
This is purely operational. If grounding returns 0-1 sources, we can't observe patterns, can't categorize sources, and can't run the Phase 1 probe meaningfully.

**How to verify:**  
Google "[brand name] review" — does this return 10+ independent results (not the brand's own site, not just Amazon listings)? If yes, grounding will have material to work with.

---

## Summary Table

| Criterion | Type | Failure Mode(s) Enabled | Disqualifying if Missing? |
|---|---|---|---|
| 1. Mid-Tier Awareness | Primary | All (mixed pattern prerequisite) | Yes |
| 2. Natural Query Modifier Surface | Primary | Modifier Cliff, Use-Case Blindness | Yes |
| 3. Named Competitor Density | Primary | Competitor Capture | Yes |
| 4. Active Third-Party Ecosystem | Primary | Source Starvation | Yes |
| 5. SKU / Use-Case Segmentation | Supporting | Amplifies #2 signal | No |
| 6. Purchase-Intent Category | Supporting | Demo realism | No |
| 7. Grounding-Accessible Presence | Supporting | Operational | Soft yes |

---

## One Structural Note for the Long List

When building the brand pool (next step), the 7 brands selected for triage should span at least 3 distinct verticals. The Pattern Library's claim to generalizability depends on not being a single-vertical artifact. A taxonomy derived entirely from, say, supplements would have an obvious objection: "this is just supplement behavior." Cross-vertical pattern consistency is what makes the failure modes feel like *structural* GEO phenomena, not category quirks.

This means the long list should intentionally include:
- 2-3 categories that are obviously high-fit (health/wellness, pet, beverage)
- 1-2 categories that are less obvious but worth testing (home goods, personal finance tools, software)
- Avoid: categories that are inherently hard to test (B2B, entertainment, news)
