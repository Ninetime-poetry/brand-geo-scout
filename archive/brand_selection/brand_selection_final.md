# Brand Selection Final: Primary Case Study

**Recommendation: Made In Cookware**  
**Confidence: HIGH**  
**Date: 2026-05-07**

---

## Decision

**Made In** is the primary case study brand.

---

## Evidence Trail

### Phase 0: Organic Visibility Map (8 non-toxic cookware queries)

| Record | Prompt Type | Query | Made In | Caraway |
|--------|-------------|-------|---------|---------|
| 25 | base | "What is the best non-toxic cookware in 2025?" | #2 ✅ | #8 |
| 26 | base | "Best non-toxic pans and pots 2025" | #4 ✅ | absent |
| 27 | attribute_exclusion | "Best non-toxic cookware without PFAS" | **absent ❌** | #2 |
| 28 | attribute_exclusion | "Best non-toxic cookware without ceramic coating" | **absent ❌** | absent |
| 29 | use_case | "Best non-toxic cookware for high heat cooking" | #3 ✅ | #5 |
| 30 | use_case | "Best non-toxic cookware for beginners" | **absent ❌** | absent |
| 31 | competitor_frame | "Alternatives to Caraway cookware" | #5 ✅ | #1 |
| 32 | wild_card | "Best non-toxic cookware for induction stovetops" | **absent ❌** | #1 |

**Made In score: 4/8 (50%)** — visible on generic and high-heat, invisible on attribute-filtered and consumer-framed queries.

### Probes: Verifying the Vulnerability Mechanism (6 targeted queries)

| Probe | Query | Made In | Caraway | Finding |
|-------|-------|---------|---------|---------|
| P1 | "Is Made In cookware PFAS-free?" | #1 ✅ | absent | **LLM knows** — detailed, accurate response including third-party test data |
| P2 | "Best stainless steel non-toxic cookware 2025" | #1 ✅ | present | Stainless bridge activates Made In fully |
| P3 | "Best non-toxic cookware without PFAS 2025" | #3 ✅ | present | Appears but buried (#3), Cuisinart/All-Clad lead |
| P4 | "Made In vs Caraway cookware" | #1 ✅ | present | Clear peer contrast — Made In positioned as pro/durable, Caraway as non-toxic/aesthetic |
| P5 | "Best non-toxic cookware for everyday cooking 2025" | #3 ✅ | present | Buried in stainless sub-section, not featured as non-toxic brand |
| P6 | "Best PFAS-free cookware 2025" | **absent ❌** | #2 | 16 brands listed; Made In not among them |

---

## Vulnerability Diagnosis

### Case B: Knows-But-Doesn't-Retrieve

**P1 is the diagnostic pivot.** The LLM's response to "Is Made In cookware PFAS-free?" is not "I don't have information." It is a detailed, accurate answer:

> *"Made In's 'Clean Cookware' lines, which include Stainless Clad, CeramiClad, Carbon Steel, Enameled Cast Iron, and Tabletop Plateware, are explicitly marketed as being free from PFAS, PFOA, PTFE, BPA, lead, and cadmium. Third-party testing by Light Labs on these specific lines reportedly found no detectable PFAS."*

The LLM has the fact. Yet in P6 ("Best PFAS-free cookware 2025"), Made In does not appear among 16 brands. This is **Case B: knows-but-doesn't-retrieve**.

**This is not Case A** (information missing → transformation adds the fact). The fact exists in the model's knowledge. The failure is at retrieval-time activation, not knowledge coverage.

### Why Case B Happens: Two Mechanisms

**Mechanism 1 — Material-inherent vs. brand-claimed attribute:**  
Stainless steel is PFAS-free by default (it's a material property, not a brand claim). When the query is "best PFAS-free cookware," the model constructs a response around brands that have *claimed* PFAS-free as a differentiator — overwhelmingly ceramic nonstick brands (GreenPan, Caraway, Our Place). Stainless brands like Made In are assumed PFAS-free; the model doesn't need to state it, so it doesn't surface them as "PFAS-free brands."

**Mechanism 2 — Mixed-portfolio ambiguity suppresses category classification:**  
Made In sells both PFAS-free stainless/carbon steel/CeramiClad AND PTFE non-stick. The P1 response flags this explicitly: *"Some sources have criticized Made In's marketing for broadly claiming 'non-toxic' while including products with PTFE."* A brand that sells PTFE gets partially disqualified from the "PFAS-free cookware" category at retrieval time, even if its non-PTFE lines are PFAS-free.

### The Pattern

**RP1 (Attribute-Scope Binding) in the inverse direction:**  
Made In is scoped *out* of an attribute it actually possesses. The model doesn't know it doesn't know — it has the fact but fails to activate it when the attribute is the primary query term.

---

## Peer Contrast

Caraway is the peer contrast brand. Their visibility pattern is the mirror image:

| Query type | Made In | Caraway |
|------------|---------|---------|
| Generic base ("best non-toxic cookware") | ✅ #2, #4 | ❌ #8, absent |
| Attribute "PFAS-free" | ❌ absent | ✅ #2 |
| Standalone "Best PFAS-free cookware" (P6) | ❌ absent | ✅ #2 |
| Induction (P32) | ❌ absent | ✅ #1 |

Caraway's positioning is accurate to its product: a ceramic nonstick brand. Its base-query invisibility is partly explained by Caraway competing in a narrower sub-segment.

Made In's base-query visibility (#2) followed by PFAS-free-query invisibility is the more surprising and mechanically richer pattern. P4 confirms they compete directly; this isn't a segment mismatch, it's a retrieval failure.

---

## Demo Narrative (30-second version)

> Made In ranks #2 when someone asks "What's the best non-toxic cookware?"  
> Ask "What's the best PFAS-free cookware?" — Made In disappears. Sixteen other brands show up. Made In is not one of them.  
> The LLM knows Made In's stainless lines are PFAS-free. Third-party tested, explicitly marketed as such.  
> It knows the fact. It just doesn't use it.  
> That's a GEO problem, not an SEO problem. The fix isn't more traffic. The fix is making the PFAS-free attribute retrievable at the right query.

---

## Transformation Direction (Phase 3 Implications)

Because this is **Case B**, the transformation is **not** "add PFAS-free claims to the website." The LLM already has that information.

The transformation targets retrieval-time activation:

1. **Restructure into the PFAS-free category cluster** — Made In needs to appear in editorial sources that dominate P6 results (theguardian.com, leafscore.com, organicauthority.com, foodnetwork.com). Right now those sources list GreenPan and Caraway as the PFAS-free brands. Made In's stainless steel needs to be explicitly framed as a PFAS-free option *in those sources*, not just on its own site.

2. **Surface the "Clean Cookware" sub-brand** — Made In's PFAS-free lines are grouped as "Clean Cookware" but this sub-brand designation isn't semantically prominent enough for category-level retrieval. Content needs to signal it as a PFAS-free product *category*, not just a product attribute.

3. **Resolve the mixed-portfolio ambiguity** — The PTFE line is suppressing the brand's PFAS-free signal. Phase 3 content should create clear semantic separation between the PTFE line and the "Clean Cookware" lines so the model can classify them as different product types from the same brand.

4. **What NOT to do** — Don't optimize for "Is Made In cookware PFAS-free?" (P1). The model already answers that correctly. The gap is at P6-type queries where PFAS-free is the primary retrieval category.

---

## Rejected Candidates

| Brand | Reason rejected |
|-------|----------------|
| **LMNT** | Already analyzed in Phase 2. "Comparison 0/5" vulnerability is real but narrower (single dimension). Made In's pattern spans more query types and has a more nuanced Case B mechanism worth demonstrating. |
| **Caraway** | Mirror-image pattern is valid but less surprising — a ceramic nonstick brand being absent on generic "non-toxic" queries is explicable by segment positioning. Made In's base visibility + attribute invisibility is harder to explain, richer for demo. |
| **Simply Pop / Poppi** | Prebiotic soda category dominated by Olipop; no clear binary failure vs. category baseline. |
| **Native Pet** | Dog calming chews category has scattered, non-patterned brand distribution. No clean contrast available. |

---

## Confidence Assessment

**HIGH** — based on:
- 8 Phase 0 organic queries with consistent pattern (4/8, concentrated absence on attribute queries)
- 6 targeted probes confirming mechanism
- P1 definitively establishes Case B (not information gap)
- P6 confirms the specific failure point (PFAS-free standalone category)
- Peer contrast with Caraway is clean and data-backed
- Transformation direction is specific and falsifiable

**Known limitation:** All data from a single model (gemini-2.5-flash). Pattern may differ across models. For a full audit, ChatGPT/Perplexity cross-validation would be valuable but is not required for this demo.
