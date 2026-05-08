# Phase 3 Debrief: GEO Transformation System

**Date:** 2026-05-07  
**Cases run:** Made In (non-toxic cookware), LMNT (hydration powder)

---

## 1. RP Detection — What Worked and What Surprised

### Threshold fix was necessary and correct

The original absolute-floor thresholds (`br >= 0.5` for RP1 Inverse) failed on Made In's 17-prompt audit: `base_rate=40%` is a real visibility gap, but 40% < 50% meant the floor swallowed the signal entirely. Switching to relative comparison (`br > ar AND ar < 0.5`) correctly fires RP1_INVERSE when the base-to-attribute gap is directionally meaningful regardless of absolute level.

The fix aligns with what RP1_Inverse actually means: the brand is *relatively* better on generic queries than on attribute-filtered ones — a ratio, not a floor.

### RP5 didn't co-fire on Made In (expected, explained)

RP5 requires `ar == 0.0`. In the final 17-prompt run, Made In's attribute_rate came out at 20% (1/5 attribute prompts hit — "lead and cadmium free cooking pots"). That single hit prevented RP5 from firing alongside RP1_INVERSE. This is correct behavior: the 17-prompt expansion diluted what was 0/5 in the 8-prompt run to 1/5. The RP5 co-fire pattern described in the code comments ("0% attr + 0% uc → strongest form of RP1 Inverse") applies only when the attribute gap is total — this run had a partial gap.

### RP coverage blind spot discovered on LMNT

LMNT's audit returned: `base_rate=60%, attribute_rate=80%, use_case_rate=0%`.

No RP fires:
- RP1 Inverse: `ar (80%) > br (60%)` — wrong direction
- RP1 Standard: `ar > br` ✓, but `br (60%) < 0.5` fails — guard prevents false positive on universally-present brands but also silences this case
- RP2: `use_case_split` requires some present AND some absent in use_case — when **all** use_case prompts return absent, `sum(uc_presence) == 0`, split is False
- RP5: `ar == 0.0` — fails (ar=80%)
- RP4: both competitor prompts present — doesn't fire

LMNT has a real GEO problem (complete use_case invisibility despite strong attribute presence), but falls through every current rule. This is a genuine coverage gap: **RP2 should also fire when use_case_rate == 0.0 regardless of split**, since total absence is a stronger signal than partial absence.

This would be the natural Phase 4 rule addition: `if br > 0 and ur == 0.0: fire RP2` (or a new RP6 for complete use_case dropout).

---

## 2. Format Quality — RP-guided vs. Fallback

**Made In (RP1_INVERSE → editorial_listicle_entry):**
- Critique loop converged at **v1** — zero items
- Content leads with PFAS-free + Light Labs third-party verification within first 50 words
- `mixed_portfolio_flag=True` correctly triggered the portfolio disambiguation block ("Non-Compliant Product Lines" section) — directly addresses the root cause of mixed-portfolio retrieval suppression
- Functional validation: position 1 (was position 2 in the broken run — listicle format likely improved positioning)

**LMNT (Primary RP: None → category_positioning_article fallback):**
- Critique loop ran **all 3 iterations** (converged at v3)
- Critique feedback across iterations: paragraph density, assertion tone, language register mismatch vs. Healthline editorial style
- Final content is noticeably weaker: generic structure, repetitive framing ("LMNT is formulated with..."), no sharp editorial hook
- Functional validation still PASSED at position 1 — but this reflects the closed-context limitation (see §3), not content quality

**Key takeaway:** When the RP system fires correctly, the format selection is tight and the drafter has a specific failure mode to fix. The fallback `category_positioning_article` is structurally underspecified — the drafter produces safe but inert prose without a targeted gap to close.

---

## 3. Functional Validation — Known Limitation

Both brands PASSED at position 1 in iteration 1. This is expected given the closed-context design: the transformed content is included verbatim in the prompt, so the LLM is essentially asked "given this passage about Brand X, does Brand X appear?" — nearly guaranteed to pass.

**The real validation question** is whether the transformed content, if published, would improve the brand's position in a live grounded query *without* the content being injected into context. This is a delta measurement (pre-content baseline vs. post-publication re-audit), which requires:
1. Actually publishing/indexing the content
2. Waiting for grounding sources to update
3. Re-running the same audit prompts and comparing positions

Phase 3's validator is a structural integration test, not a true effectiveness test. This is documented and intentional — Phase 4 scope.

---

## 4. Pipeline Component Performance Summary

| Component | Made In | LMNT |
|-----------|---------|------|
| Audit (17 prompts) | Clean, no retries | Clean, no retries |
| RP Detection | RP1_INVERSE correctly fired | No RP (coverage gap) |
| mixed_portfolio_flag | Correctly True | Correctly False |
| Fact collection | 77 facts | 79 facts |
| Critique iterations | 1 (converged v1) | 3 (converged v3) |
| Functional validation | PASSED pos=1 | PASSED pos=1 |
| Format quality | Strong (targeted) | Weak (fallback) |

---

## 5. Recommended Phase 4 Items

1. **RP2 total-dropout rule**: `if br > 0 and ur == 0.0` should fire RP2 (or a new RP6) — LMNT exposed this gap
2. **Delta validation**: pre/post position comparison against baseline audit to replace closed-context pass/fail
3. **Format templates**: `category_positioning_article` needs a tighter brief — the current fallback produces structurally diffuse content
4. **RP1_Standard depth**: `br < 0.5` guard correctly prevents false positives but may silence brands at 50-60% base rate with real attribute gaps — revisit with more brand cases
