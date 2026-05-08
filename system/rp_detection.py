"""
RP Detection Module
Codifies 5 GEO failure patterns as quantitative detection rules.
Standalone — no API calls, no external dependencies.

Patterns derived from Phase 1 inductive discovery (phase1/phase1_inductive_patterns.md).
RP4 re-operationalized from anchor perspective to target-brand perspective:
  original: anchor brand persists in its own competitor query (100% observed)
  here:     target brand is absent from competitor's alternatives query (actionable gap)
"""

from collections import Counter
from typing import Optional


# ── Metrics computation ───────────────────────────────────────────────────────

def compute_metrics(audit_data: dict) -> dict:
    """
    Compute all visibility metrics from raw audit data.

    Input structure:
        audit_data = {
            "brand": str,
            "category": str,
            "top_competitor": str | None,
            "prompts": [
                {
                    "type": "base" | "attribute" | "use_case" | "competitor" | "wildcard",
                    "prompt_text": str,
                    "present": bool,
                    "position": int | None,
                    "brand_count": int,
                    "source_titles": [str],
                }
            ]
        }
    """
    prompts = audit_data.get("prompts", [])

    by_type: dict[str, list] = {}
    for p in prompts:
        by_type.setdefault(p["type"], []).append(p)

    def rate(prompt_type: str) -> Optional[float]:
        items = by_type.get(prompt_type, [])
        if not items:
            return None
        return sum(1 for p in items if p.get("present", False)) / len(items)

    base_rate = rate("base")
    attribute_rate = rate("attribute")
    use_case_rate = rate("use_case")
    wildcard_present = bool(
        any(p.get("present") for p in by_type.get("wildcard", []))
    )
    competitor_present = bool(
        any(p.get("present") for p in by_type.get("competitor", []))
    )

    # Overall rate across all prompt types
    overall_rate = (
        sum(1 for p in prompts if p.get("present", False)) / len(prompts)
        if prompts else 0.0
    )

    # Source concentration: share of citations going to top-3 sources
    all_source_titles = []
    for p in prompts:
        all_source_titles.extend(p.get("source_titles", []))

    source_top3_share = 0.0
    top_source = ""
    if all_source_titles:
        counter = Counter(all_source_titles)
        top3_count = sum(v for _, v in counter.most_common(3))
        source_top3_share = top3_count / len(all_source_titles)
        top_source = counter.most_common(1)[0][0]

    # Use-case split: brand appears in some use_case prompts but not others
    uc_items = by_type.get("use_case", [])
    uc_presence = [p.get("present", False) for p in uc_items]
    use_case_split = (
        len(uc_presence) > 1
        and 0 < sum(uc_presence) < len(uc_presence)
    )

    # Absent prompts (for downstream content targeting)
    absent_attribute_prompts = [
        p["prompt_text"]
        for p in by_type.get("attribute", [])
        if not p.get("present", False)
    ]
    absent_use_case_prompts = [
        p["prompt_text"]
        for p in by_type.get("use_case", [])
        if not p.get("present", False)
    ]
    competitor_prompt_text = next(
        (p["prompt_text"] for p in by_type.get("competitor", [])), ""
    )

    return {
        "base_rate": base_rate,
        "attribute_rate": attribute_rate,
        "use_case_rate": use_case_rate,
        "competitor_present": competitor_present,
        "wildcard_present": wildcard_present,
        "overall_rate": overall_rate,
        "source_top3_share": source_top3_share,
        "top_source": top_source,
        "use_case_split": use_case_split,
        "absent_attribute_prompts": absent_attribute_prompts,
        "absent_use_case_prompts": absent_use_case_prompts,
        "competitor_prompt_text": competitor_prompt_text,
    }


# ── RP Detection rules ────────────────────────────────────────────────────────

def detect_rps(audit_data: dict) -> dict:
    """
    Apply RP detection rules to audit data.

    Returns:
        {
            "rps_detected": [
                {
                    "rp": str,             # "RP1_INVERSE" | "RP1_STANDARD" | "RP2" | "RP3" | "RP4" | "RP5"
                    "is_modifier": bool,   # True only for RP3
                    "data_support": str,
                    "metrics": dict,
                }
            ],
            "primary_rp": str | None,      # highest-priority non-modifier RP
            "metrics_summary": dict,
            "attribute_context": str,      # first absent attribute prompt (for downstream use)
            "missing_use_cases": list[str],
            "top_competitor": str,
        }
    """
    m = compute_metrics(audit_data)
    br = m["base_rate"]
    ar = m["attribute_rate"]
    ur = m["use_case_rate"]
    cp = m["competitor_present"]
    overall = m["overall_rate"]
    top3 = m["source_top3_share"]

    rps: list[dict] = []

    # ── RP1 Standard: attribute-on, generic-off ───────────────
    # attribute_rate > base_rate AND base_rate < 0.5
    # Relative comparison: brand does better on attribute queries than generic.
    # base_rate < 0.5 guards against cases where brand is just universally present.
    if br is not None and ar is not None:
        if ar > br and br < 0.5:
            rps.append({
                "rp": "RP1_STANDARD",
                "is_modifier": False,
                "data_support": (
                    f"attribute_rate={ar:.0%} > base_rate={br:.0%}: "
                    "Brand does better on attribute-filtered queries than generic category queries. "
                    "Indexed under specific attributes but not under the generic category label."
                ),
                "metrics": {"base_rate": br, "attribute_rate": ar},
            })

    # ── RP1 Inverse: generic-on, attribute-off ────────────────
    # base_rate > attribute_rate AND attribute_rate < 0.5
    # Relative comparison: brand does better on generic queries than attribute-filtered.
    # attribute_rate < 0.5 guards against universally-present brands.
    # Note: RP1 Inverse and RP1 Standard are mutually exclusive by construction
    # (one requires ar > br, the other br > ar; equal rates fire neither).
    if br is not None and ar is not None:
        if br > ar and ar < 0.5:
            rps.append({
                "rp": "RP1_INVERSE",
                "is_modifier": False,
                "data_support": (
                    f"base_rate={br:.0%} > attribute_rate={ar:.0%}: "
                    "Brand has category-level retrieval but fails on attribute-filtered queries. "
                    f"Absent attribute prompts: {m['absent_attribute_prompts']}"
                ),
                "metrics": {"base_rate": br, "attribute_rate": ar},
            })

    # ── RP2: use-context pool segmentation ───────────────────
    # base_rate > 0 AND use_case presence is split (some present, some absent)
    # Relative: any base presence is sufficient; split already implies some use_case presence.
    # Flagged as "suspected" — full pool reshuffling requires cross-brand data.
    if br is not None and ur is not None:
        if br > 0 and m["use_case_split"]:
            rps.append({
                "rp": "RP2",
                "is_modifier": False,
                "data_support": (
                    f"base_rate={br:.0%} but use_case coverage is split (rate={ur:.0%}). "
                    "Brand present in some use-case contexts, absent in others. "
                    f"Missing: {m['absent_use_case_prompts']} | "
                    "Note: full pool reshuffling detection requires cross-brand audit."
                ),
                "metrics": {"base_rate": br, "use_case_rate": ur},
            })

    # ── RP3 (modifier): source structural lock-in ─────────────
    # overall_rate < 0.5 AND source_top3_share > 0.6
    # RP3 is always a modifier — it explains root cause but doesn't determine format.
    if overall < 0.5 and top3 > 0.6:
        rps.append({
            "rp": "RP3",
            "is_modifier": True,
            "data_support": (
                f"overall_rate={overall:.0%} (<50%) with source concentration: "
                f"top-3 sources = {top3:.0%} of all citations. "
                f"Dominant source: '{m['top_source']}'. "
                "Brand's low visibility likely downstream of absence from dominant editorial sources."
            ),
            "metrics": {
                "overall_rate": overall,
                "source_top3_share": top3,
                "top_source": m["top_source"],
            },
        })

    # ── RP4: absent from competitor comparison context ────────
    # competitor_present == False (brand absent from "alternatives to [top competitor]" query)
    # Re-operationalized from Phase 1 original (anchor persistence) to target-brand gap.
    competitor_prompt_ran = bool(
        any(p["type"] == "competitor" for p in audit_data.get("prompts", []))
    )
    if competitor_prompt_ran and not cp:
        rps.append({
            "rp": "RP4",
            "is_modifier": False,
            "data_support": (
                "Brand is absent from the competitor alternatives query — "
                "not included in the comparison ecosystem of the category's top competitor. "
                f"Competitor query: '{m['competitor_prompt_text']}'"
            ),
            "metrics": {"competitor_present": cp},
        })

    # ── RP5: specificity-driven list compression ──────────────
    # base_rate > 0 AND attribute_rate == 0.0 AND use_case_rate == 0.0
    # Brand present at base but completely absent on ALL specific queries.
    # RP1 Inverse takes priority when both fire.
    # NOTE: RP5 and RP1 Inverse co-fire whenever RP1 Inverse is strong (0% attr + 0% uc).
    # This co-firing is expected and documented; RP5 as standalone fires when
    # RP1 Inverse doesn't (e.g., ar == br == 0 won't fire RP1 Inverse but may fire RP5
    # if brand had some prior base presence — edge case at this sample size).
    if br is not None and ar is not None and ur is not None:
        if br > 0 and ar == 0.0 and ur == 0.0:
            has_rp1_inv = any(r["rp"] == "RP1_INVERSE" for r in rps)
            rps.append({
                "rp": "RP5",
                "is_modifier": False,
                "data_support": (
                    f"base_rate={br:.0%} but drops on specific queries: "
                    f"attribute_rate={ar:.0%}, use_case_rate={ur:.0%}. "
                    "Brand lacks indexed content depth to survive query compression. "
                    + (
                        "RP1 Inverse also detected — RP1 Inverse takes transformation priority."
                        if has_rp1_inv else ""
                    )
                ),
                "metrics": {"base_rate": br, "attribute_rate": ar, "use_case_rate": ur},
            })

    # ── Primary RP selection ──────────────────────────────────
    # Priority: RP1 Inverse > RP1 Standard > RP2 > RP4 > RP5
    # RP3 is always modifier, excluded from primary selection.
    PRIORITY = {
        "RP1_INVERSE": 1,
        "RP1_STANDARD": 2,
        "RP2": 3,
        "RP4": 4,
        "RP5": 5,
    }
    non_modifier_rps = [r for r in rps if not r["is_modifier"]]
    primary_rp = (
        min(non_modifier_rps, key=lambda r: PRIORITY.get(r["rp"], 99))["rp"]
        if non_modifier_rps else None
    )

    return {
        "rps_detected": rps,
        "primary_rp": primary_rp,
        "metrics_summary": m,
        "attribute_context": m["absent_attribute_prompts"][0] if m["absent_attribute_prompts"] else "",
        "missing_use_cases": m["absent_use_case_prompts"],
        "top_competitor": audit_data.get("top_competitor", ""),
    }


# ── Critic dimensions ─────────────────────────────────────────────────────────

def get_critic_dimensions(
    primary_rp: str,
    mixed_portfolio_flag: bool = False,
    dominant_source: str = "",
    diagnosis: dict = None,
) -> list[str]:
    """
    Return qualitative critic dimensions for the given primary RP.
    No numerical scoring — these are evaluation questions only.

    mixed_portfolio_flag: True if brand has product lines that conflict with target attribute.
    dominant_source: top editorial source from audit (for RP3 modifier).
    diagnosis: full diagnosis dict for additional context.
    """
    if diagnosis is None:
        diagnosis = {}

    dims: list[str] = []
    top_competitor = diagnosis.get("top_competitor", "the leading competitor")
    missing_use_cases = diagnosis.get("missing_use_cases", [])
    source_label = dominant_source or "a major editorial site in this category"

    if primary_rp == "RP1_INVERSE":
        dims = [
            (
                "Does the content position the brand as a PRIMARY entry in the target attribute "
                "category — not just mention the attribute in passing? "
                "The first 50 words should lead with the attribute credential."
            ),
            (
                "Is the attribute claim specific and verifiable — concrete facts (named materials, "
                "certifications, test results, specific product line names) rather than vague "
                "language like 'safe', 'clean', or 'healthy'?"
            ),
            (
                f"Would an editor at {source_label} add this as a concrete, citable brand section "
                "in a '[attribute] [category]' roundup — copyable with zero edits?"
            ),
        ]
        if mixed_portfolio_flag:
            dims.append(
                "Is the conflicting product line (the one that does NOT qualify for the target "
                "attribute) explicitly and clearly separated from the compliant lines? "
                "Ambiguity here is the direct cause of the mixed-portfolio retrieval suppression."
            )

    elif primary_rp == "RP1_STANDARD":
        dims = [
            (
                "Does the content anchor the brand at the generic category level? "
                "Test: if you removed all attribute mentions, would this still support "
                "the brand appearing in a 'best [category]' list?"
            ),
            (
                "Would a 'best [generic category]' roundup cite this brand based solely "
                "on this content, without needing the attribute framing?"
            ),
        ]

    elif primary_rp == "RP2":
        uc_str = ", ".join(missing_use_cases[:2]) if missing_use_cases else "the missing use contexts"
        dims = [
            (
                f"Does the content specifically address the use-case context where the brand "
                f"was absent ({uc_str})? The use-case must be explicitly named and addressed."
            ),
            (
                "Is the use-case framing grounded in real product attributes — "
                "not claiming capabilities unsupported by the collected facts?"
            ),
        ]

    elif primary_rp == "RP4":
        dims = [
            (
                f"Are the key differences from {top_competitor} clearly articulated with "
                "specific, factual distinctions — not generic claims like 'higher quality' "
                "or 'better value'?"
            ),
            (
                f"Is the brand positioned as a natural recommendation for users looking "
                f"for alternatives to {top_competitor}? "
                "A reader searching 'alternatives to [competitor]' should find this directly relevant."
            ),
        ]

    elif primary_rp == "RP5":
        dims = [
            (
                "Does the content contain specific, verifiable claims that survive query compression? "
                "Count the distinct verifiable specifics (material names, certifications, test results, "
                "exact specs). Fewer than 4 distinct specifics = vulnerable to compression."
            ),
            (
                "Does the content cover multiple distinct dimensions (materials, safety, performance, "
                "use context) — or repeat one claim in different words? "
                "Compression-resistant content requires multi-dimensional coverage."
            ),
        ]

    # RP3 modifier: append if dominant source identified
    if dominant_source:
        dims.append(
            f"Is the content's format, tone, and structure consistent with how "
            f"{dominant_source} presents brand entries in its category roundups? "
            "(paragraph length, claim density, language register)"
        )

    return dims
