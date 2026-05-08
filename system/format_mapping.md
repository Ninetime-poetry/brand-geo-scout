# RP-to-Format Mapping

## Priority Order

| Priority | RP | Format |
|----------|----|--------|
| 1 | RP1 Inverse | Editorial listicle entry |
| 2 | RP1 Standard | Category positioning article |
| 3 | RP2 | Use-case Q&A |
| 4 | RP4 | Comparison content |
| 5 | RP5 | Authority depth content |
| — | RP3 | *Modifier only (not primary)* |

**Priority reasoning (one-liner per level):**
- RP1 Inverse > RP1 Standard: Inverse is a retrieval-time activation gap (knowledge exists, isn't retrieved); Standard is a broader indexing gap — more targeted problem = more targeted fix.
- RP1 Standard > RP2: Standard is a category-level visibility failure affecting all generic queries; RP2 is scoped to specific use-case contexts.
- RP2 > RP4: RP2 is a pool segmentation failure affecting organic queries; RP4 is a comparison-frame gap that's narrower and can be addressed after organic visibility is fixed.
- RP4 > RP5: RP4 has a specific, addressable gap (comparison content); RP5 requires the broadest content investment (depth across all dimensions).
- RP3 as modifier: root cause amplifier — explains WHY other RPs occur, but doesn't change what content to write, only where to target it.

---

## Format Specifications

### RP1 Inverse → Editorial Listicle Entry

**What:** A 450–600 word brand section written as if it belongs in a "[attribute] [category]" editorial roundup (e.g., "Best PFAS-free cookware 2025" on leafscore.com).

**Mechanism:** Brand is category-visible but attribute-invisible because it doesn't appear in attribute-specific editorial content. The LLM retrieves from editorial roundups; writing in that format creates the missing retrieval anchor.

**Structure:**
- Lead (50 words): brand name + primary attribute credential (specific, verifiable)
- Body (300–400 words): product lines, materials, testing/certifications, performance context
- Portfolio disambiguation block (if `mixed_portfolio_flag=True`): explicit separation of compliant vs non-compliant lines
- Close (50–100 words): who it's best for + one differentiator

**RP3 modifier:** If RP3 detected, the content is styled to match the dominant editorial source's tone and structure.

---

### RP1 Standard → Category Positioning Article

**What:** A 400–500 word article section that bridges the brand from its specific attribute to the generic category level.

**Mechanism:** Brand is indexed under specific attribute queries but absent from generic "best [category]" queries. Content needs to establish it as a generic category player, with the attribute as supporting evidence rather than primary framing.

**Structure:**
- Lead: brand as a notable [category] option (generic framing first)
- Body: 2–3 reasons it belongs in "best [category]" lists (attribute mentioned as supporting, not primary)
- Close: suitability across buyer types

---

### RP2 → Use-Case Q&A

**What:** 2 Q&A entries (one per missing use-case context identified in audit), ~150–200 words per entry.

**Mechanism:** Brand is absent from specific use-case retrieval pools. Q&A format matches the query structure ("best X for Y") and is the format that use-case editorial content uses.

**Structure per entry:**
- Q: Is [brand] good for [use_case]?
- A: 150–200 word answer grounded in real product attributes

---

### RP4 → Comparison Content

**What:** A 450–550 word comparison piece: [brand] vs. [top competitor identified in audit].

**Mechanism:** Brand absent from comparison-frame queries. Comparison content creates the brand↔competitor association that activates RP4 retrieval paths. Competitor queries activate a different, more complete brand pool than base queries (Phase 1 finding).

**Structure:**
- Brief positioning of both brands
- 3–4 key dimensions where they differ (with specifics)
- Guidance: which buyer should choose which

---

### RP5 → Authority Depth Content

**What:** A 600–700 word multi-dimensional deep-dive covering all angles of the brand in the category.

**Mechanism:** Brand drops under query compression because it lacks indexed content depth. Higher content density across multiple dimensions (materials, safety, performance, use contexts, limitations) increases retrieval probability as queries become specific.

**Structure:** Intro → materials/ingredients → safety profile → performance → best for → limitations

---

## Multi-RP Handling

When multiple non-modifier RPs fire simultaneously:

1. **RP1 Inverse + RP5:** Lead with listicle entry (RP1 Inverse format), but apply RP5's specificity depth requirements within it. Critic checks both RP1 Inverse and RP5 dimensions.

2. **RP1 Inverse + RP4:** Lead with listicle entry. Append a brief comparison hook section (2–3 sentences) at the end positioning brand vs. top competitor.

3. **RP1 Inverse + RP2:** Lead with listicle entry. The use-case gap is secondary — addressed via more specific use-case framing within the listicle body.

4. **RP3 always appends source alignment check** to whatever primary format fires.
