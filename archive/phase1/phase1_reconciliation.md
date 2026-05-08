# Phase 1 Hypothesis Reconciliation

**Date:** 2026-05-07  
**Purpose:** Map inductive patterns (from phase1_inductive_patterns.md) against the v0 mode hypotheses. Produce reconciled pattern list v0.1.

---

## The v0 Hypotheses

Four modes specified in the original project brief:

| v0 Mode | Definition as specified |
|---|---|
| Modifier Cliff | Base prompt → brand appears. Add modifier → brand disappears |
| Competitor Capture | Brand consistently replaced by a specific named competitor |
| Source Starvation | LLM cites third-party content, not brand's own pages |
| Use-Case Blindness | Generic query → brand visible. Use-case query → brand invisible |

---

## Mapping: Inductive Patterns → v0 Modes

---

### Modifier Cliff ↔ P1 (Attribute-Scope Binding)

**Overlap:** Both concern what happens when a modifier is added to a query. Modifier Cliff says "add modifier → brand disappears." P1 captures something richer:

- The disappearance direction exists: Nuun (disappears under attribute exclusion), Made In (disappears under PFAS/ceramic queries)
- But the appearance direction is equally observed and possibly more interesting: Simply Pop, LMNT, Hemp Hounds, Caraway — brands that are *invisible on base queries but surface on attribute queries*

**Verdict: Modifier Cliff is real but incompletely specified.** The v0 definition only looks at brands that start present and fall off. P1 shows the pattern is bidirectional — many brands start *absent* and only surface under modifier. The fuller version should cover both directions.

**Recommendation:** Rename and redefine as **Attribute-Scope Binding** (P1), which explicitly covers both appearance and disappearance as a function of attribute alignment.

---

### Competitor Capture ↔ (No strong evidence)

**Search for evidence:** I looked across all 32 records for systematic pattern of "Brand X appears whenever Brand Y is queried and Brand Y disappears." 

What I found instead:
- **P4 (Anchor Persistence):** The anchor brand itself appears in competitor queries — the opposite of being "captured" by a competitor
- **Different brands dominate different query types** within a category, but there isn't a consistent "Brand X steals from Brand Y" pattern across multiple prompt types

**Specific check:** In dog calming, does any brand consistently appear when Zesty Paws is absent and vice versa? Looking at records 01-08:
- Zesty Paws absent only in record 06 (large dogs). In record 06: VetriScience, Pet Honesty, NaturVet, Pet Naturals, Solliquin, VetIQ, Kradle appear. These are not the same brands as in Zesty Paws-present records — they're different use-context brands, not specifically "stealing" Zesty Paws' slot.

**Verdict: Competitor Capture as defined is NOT clearly supported by this data.** What IS observed is that different query types activate different brand pools (P2), but systematic substitution of one specific brand by another specific brand is not visible in 32 records. This may require more targeted probing in Phase 1 to test properly.

**Recommendation:** Put Competitor Capture on "not confirmed" status. The competitor_frame prompt type is more useful for testing this in Phase 1 depth analysis — specifically: does Zesty Paws consistently appear whenever NaturVet is prominent, or vice versa?

---

### Source Starvation ↔ P3 (Source Structural Lock-in)

**Strong match.** Source Starvation's observation — "LLM cites third-party content not brand's own pages" — is confirmed and extended by P3.

v0 framing: "brand's official content isn't cited."  
P3 framing: "2–3 editorial sources dominate all retrieval; brand official content is structurally marginalized regardless of query type."

The P3 framing is more actionable because it identifies:
1. *Which* sources dominate (e.g., goodhousekeeping, petmd, rover for dog calming)
2. That this is a structural feature of the category, not just a per-brand failure
3. The implication: optimizing owned content alone is insufficient; the lever is getting into the editorial sources that control the category's source stack

**Verdict: Source Starvation confirmed and upgraded.** P3 is the more complete version of this mode.

**Recommendation:** Replace "Source Starvation" with **Source Structural Lock-in** (P3) as the canonical name, with the v0 observation as a component of the broader mechanism.

---

### Use-Case Blindness ↔ P2 (Use-Context Pool Segmentation)

**Partial match.** Use-Case Blindness says "brand visible on generic, invisible on use-case." P2 extends this significantly:

- Use-Case Blindness focuses on *one brand's disappearance*
- P2 shows that use-case queries don't just filter existing brands — they activate entirely different brand pools with near-zero overlap in some cases (e.g., hydration hangovers vs. fitness queries)
- P2 also captures *new brands surfacing* on use-case queries that weren't in the generic list

The v0 definition would miss the "Liquid I.V. and Pedialyte only appear for hangovers" observation, which is arguably more actionable: a brand absent from generic queries might still dominate a specific use-case query.

**Verdict: Use-Case Blindness confirmed but understated.** P2 is the more complete version.

**Recommendation:** Replace "Use-Case Blindness" with **Use-Context Pool Segmentation** (P2), which captures both the disappearance and the pool-switching mechanism.

---

## New Inductive Patterns (Not in v0)

### P4 — Competitor Query Anchor Persistence
- 100% consistent across all 4 competitor_frame records
- Not in any v0 mode
- **Status: New mode. Add to reconciled list.**

### P5 — Specificity-Driven List Compression
- Observable in all 4 categories
- Not in any v0 mode
- **Status: New mode. Add to reconciled list.**

### Corporate Entity Surfacing (tentative, prebiotic_soda only)
- PepsiCo/Coca-Cola appearing instead of product brands in base queries
- Not in v0
- **Status: Category-specific tentative pattern. Flag for validation, don't add to core list yet.**

---

## Reconciled Pattern List v0.1

| Code | Name | v0 Relation | Status | Cross-category? |
|---|---|---|---|---|
| RP1 | Attribute-Scope Binding | Replaces + extends "Modifier Cliff" | Core | Yes — all 4 |
| RP2 | Use-Context Pool Segmentation | Replaces + extends "Use-Case Blindness" | Core | Yes — all 4 |
| RP3 | Source Structural Lock-in | Replaces + extends "Source Starvation" | Core | Yes — all 4 |
| RP4 | Competitor Query Anchor Persistence | New — no v0 equivalent | Core | Yes — all 4 |
| RP5 | Specificity-Driven List Compression | New — no v0 equivalent | Core | Yes — all 4 |
| — | Competitor Capture | v0 mode, not confirmed in data | Deprioritized | Needs Phase 1 targeted test |
| — | Corporate Entity Surfacing | New, category-specific | Tentative | prebiotic_soda only |

**Core pattern count: 5.** Within the 2–8 escalation range.

---

## What Changed From v0 to v0.1

**Dropped:** Competitor Capture (no data support). Can be retested in Phase 1 with targeted prompts.

**Renamed + extended:**
- Modifier Cliff → RP1 (Attribute-Scope Binding): bidirectional, not just disappearance
- Use-Case Blindness → RP2 (Use-Context Pool Segmentation): pool-switching, not just filtering
- Source Starvation → RP3 (Source Structural Lock-in): identifies which sources, not just that brand sites aren't cited

**Added:**
- RP4 (Competitor Query Anchor Persistence): 100% consistent new finding
- RP5 (Specificity-Driven List Compression): brand depth indicator

---

## Implications for Selecting Primary Brand

The reconciled patterns suggest different "demo stories" for different candidate brands:

| Candidate | Best Pattern Demonstrated | Demo Story |
|---|---|---|
| **Simply Pop** | RP1 (clearest case) | Attribute-bound brand invisible to generic AI search despite strong product-claim alignment |
| **Caraway** | RP1 + RP2 | Heavily marketed brand that base-query AI search ignores; attribute and competitive context activate it |
| **LMNT** | RP1 + RP3 | Culturally prominent brand invisible on base queries — source lock-in mechanism clearly visible |
| **Ultima Replenisher** | RP1 + RP2 (clean, no confounds) | Cleanest dual-pattern brand for showing positioning-to-visibility alignment |

If the goal is to show **the most dramatic pattern with the clearest narrative**: Simply Pop or Caraway.  
If the goal is to show **multiple patterns interacting**: LMNT or Ultima Replenisher.  
If the goal is to show **a clean independent DTC brand** (no Coca-Cola corporate angle): Caraway or Ultima Replenisher.

---

## Open Questions for Phase 1 Depth Investigation

1. **Competitor Capture retesting:** Design 5-8 prompts specifically designed to test whether any brand pair shows systematic substitution. The current data doesn't disprove it — it just doesn't show it at 8-prompt resolution.

2. **Simply Pop name disambiguation:** "Simply Prebiotic" in record 10 — is this Simply Pop? If yes, the pattern changes. Resolve with a targeted probe.

3. **Source lock-in mechanism:** For the primary brand chosen, identify *which specific editorial sources* are featuring and not featuring it, to make RP3 actionable.

4. **RP4 strategic implication testing:** Does the competitor_frame anchor effect mean brand X benefits from running "alternatives to [competitor]" content? Worth testing.

---

*All findings directional. v0.1 patterns are hypotheses with evidence, not validated taxonomy.*
