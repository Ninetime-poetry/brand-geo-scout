# Critic Dimension Templates

Critic dimensions are dynamically selected based on which RP fired.
Each dimension is a qualitative question — no numerical scoring.
The critic outputs a list of actionable critique items, or an empty list to stop iteration.

---

## RP1 Inverse

Applied when: `base_rate >= 0.5 AND attribute_rate < 0.5`

**Core dimensions (always active):**

1. **category_anchor**
   "Does the content position the brand as a PRIMARY entry in the [attribute] category — not just mention the attribute in passing? The first 50 words should make the brand's [attribute] credentials the lead, not a footnote."

2. **claim_specificity**
   "Is the attribute claim specific and verifiable? Look for: named materials, certifications, test results, specific product line names. Flag any vague language ('safe', 'healthy', 'clean') that isn't backed by a concrete fact."

3. **editorial_hook**
   "Would an editor at [dominant_source] add this as a concrete, citable brand section in a '[attribute] [category]' roundup? Test: could you copy this section into such an article with zero edits and have it fit?"

**Conditional dimension (active only when `mixed_portfolio_flag=True`):**

4. **disambiguation**
   "Is the conflicting product line (the one that does NOT qualify for the target attribute) explicitly and clearly separated from the compliant lines? The separation must be unambiguous to a reader skimming — not just implied."

---

## RP1 Standard

Applied when: `base_rate < 0.5 AND attribute_rate >= 0.5`

1. **category_bridge**
   "Does the content establish the brand at the generic category level? Test: if you removed all mentions of [attribute], would this content still support the brand appearing in a 'best [category]' list?"

2. **breadth_signal**
   "Would a 'best [generic category]' roundup cite this brand based solely on this content? The content should give a reader reason to recommend the brand even without attribute-specific context."

---

## RP2

Applied when: `base_rate >= 0.5 AND use_case presence is split`

1. **use_case_coverage**
   "Does the content specifically address the use-case context where the brand was absent in audit ([missing_use_cases])? The missing context must be explicitly named and addressed — not just implied."

2. **context_authenticity**
   "Is the use-case framing grounded in real product attributes? Flag any positioning that requires the brand to claim capabilities not supported by the collected facts."

---

## RP4

Applied when: `competitor_present == False`

1. **competitive_differentiation**
   "Are the key differences from [top_competitor] clearly articulated with specific, factual distinctions — not just generic ('higher quality', 'better value')? Each differentiation point should be verifiable."

2. **alternatives_framing**
   "Is the brand positioned as a natural recommendation for users looking for alternatives to [top_competitor]? A reader searching 'alternatives to [competitor]' should find this content directly relevant."

---

## RP5

Applied when: `base_rate >= 0.5 AND attribute_rate < 0.5 AND use_case_rate < 0.5`

1. **specificity_depth**
   "Does the content contain specific, verifiable claims that would survive query compression? Count the distinct verifiable specifics (exact material names, certifications, test results, precise specs). If fewer than 4 distinct specifics, content will likely drop under high-specificity queries."

2. **breadth_of_claims**
   "Does the content cover multiple distinct query dimensions (materials, safety, performance, use context) — or does it repeat one claim in different words? Compression-resistant content needs multi-dimensional coverage."

---

## RP3 Modifier

Appended to whichever primary RP fires, when RP3 is detected.

1. **source_alignment**
   "Is the content's format, tone, and structure consistent with how [top_dominant_source] presents brand entries in its category roundups? Check: paragraph length, heading use, claim density, language register."

---

## Stopping Conditions

- **Stop early:** If all dimensions return "OK" (empty critique list), stop and proceed to functional validation.
- **Iteration cap:** Maximum 3 critique-refine iterations regardless of remaining critique items.
- **At iteration 3:** If critique items remain, output current version and flag as "not fully converged — residual critique items passed to Phase 4."
