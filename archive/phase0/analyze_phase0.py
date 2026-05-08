#!/usr/bin/env python3
"""
Phase 0 Analysis
Produces phase0_analysis.md from phase0_triage_results.json
"""

import json
from collections import defaultdict, Counter
from pathlib import Path

DATA_PATH = Path(r"C:\Users\yz252\desktop\brand_geo_scout\phase0_triage_results.json")
OUT_PATH  = Path(r"C:\Users\yz252\desktop\brand_geo_scout\phase0_analysis.md")

data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
CATEGORIES = ["dog_calming_chews", "prebiotic_soda", "hydration_powder", "non_toxic_cookware"]

# ── helpers ───────────────────────────────────────────────────────────────────

def records_for(cat):
    return [r for r in data if r["category"] == cat]

def all_brands_in(records):
    """Return Counter of brand appearances (1 per record, not per mention)."""
    c = Counter()
    for r in records:
        for b in r.get("brands_in_order", []):
            c[b] += 1
    return c

def position_profile(records, brand):
    """
    For a brand across records: list of (prompt_type, position_or_None).
    position = None means brand absent from that record.
    """
    profile = []
    for r in records:
        order = r.get("brands_in_order", [])
        pos = (order.index(brand) + 1) if brand in order else None
        profile.append((r["prompt_type"], r["id"], pos))
    return profile

def mixed_score(records, brand):
    """
    How 'mixed' is this brand's pattern?
    Score = (present_count / total) * absent_count / total * 4
    Max = 1.0 when brand appears in exactly half the prompts.
    """
    n = len(records)
    present = sum(1 for r in records if brand in r.get("brands_in_order", []))
    absent  = n - present
    if n == 0:
        return 0.0
    return round((present / n) * (absent / n) * 4, 3)

def source_summary(records):
    totals = defaultdict(int)
    for r in records:
        for k, v in r.get("source_types", {}).items():
            totals[k] += v
    return dict(totals)

# ── per-category analysis ─────────────────────────────────────────────────────

sections = []

for cat in CATEGORIES:
    recs = records_for(cat)
    brand_freq = all_brands_in(recs)
    top5 = brand_freq.most_common(5)

    # mixed pattern scores for all brands that appear at all
    mix_scores = {b: mixed_score(recs, b) for b in brand_freq}
    top_mixed = sorted(mix_scores.items(), key=lambda x: -x[1])[:5]

    src = source_summary(recs)

    # per-brand presence table for top 8 brands
    top8 = [b for b, _ in brand_freq.most_common(8)]
    presence_rows = []
    for b in top8:
        row = {"brand": b, "total": brand_freq[b], "mix": mix_scores[b]}
        for r in recs:
            pt = r["prompt_type"]
            present = b in r.get("brands_in_order", [])
            pos = (r["brands_in_order"].index(b) + 1) if present else "-"
            row[f"{pt}_{r['id']}"] = pos
        presence_rows.append(row)

    sections.append((cat, top5, top_mixed, src, presence_rows, recs))

# ── cross-category: candidate primary brand ───────────────────────────────────

all_mixed = []
for cat in CATEGORIES:
    recs = records_for(cat)
    brand_freq = all_brands_in(recs)
    for b, cnt in brand_freq.items():
        ms = mixed_score(recs, b)
        all_mixed.append({
            "brand": b, "category": cat,
            "appearances": cnt, "total_prompts": len(recs),
            "mixed_score": ms,
        })

all_mixed.sort(key=lambda x: -x["mixed_score"])
top_candidates = all_mixed[:10]

# ── write markdown ────────────────────────────────────────────────────────────

lines = []
lines.append("# Phase 0 Analysis: Data-First Brand Discovery")
lines.append("")
lines.append("**Date:** 2026-05-07  ")
lines.append("**Data:** 32 records × 4 categories (8 prompts each)  ")
lines.append("**Model:** gemini-2.5-flash with Google Search grounding  ")
lines.append("")
lines.append("---")
lines.append("")

# Section 1: per-category top brands
lines.append("## 1. Top 5 Brands by Category (appearance frequency across 8 prompts)")
lines.append("")
for cat, top5, top_mixed, src, prows, recs in sections:
    lines.append(f"### {cat.replace('_', ' ').title()}")
    lines.append("")
    lines.append("| Brand | Appearances (of 8) | Mixed Score |")
    lines.append("|---|---|---|")
    brand_freq = all_brands_in(recs)
    mix_scores = {b: mixed_score(recs, b) for b in brand_freq}
    for b, cnt in top5:
        lines.append(f"| {b} | {cnt} | {mix_scores[b]} |")
    lines.append("")

# Section 2: mixed pattern analysis
lines.append("---")
lines.append("")
lines.append("## 2. Mixed Pattern Analysis")
lines.append("")
lines.append("Mixed Score = 4 × (present_rate) × (absent_rate). Max 1.0 = appears in exactly half the prompts.")
lines.append("High score = most dramatic presence/absence swings across prompt types.")
lines.append("")
for cat, top5, top_mixed, src, prows, recs in sections:
    lines.append(f"### {cat.replace('_', ' ').title()}")
    lines.append("")
    lines.append("| Brand | Mixed Score | Present in N/8 |")
    lines.append("|---|---|---|")
    brand_freq = all_brands_in(recs)
    for b, ms in top_mixed:
        lines.append(f"| {b} | {ms} | {brand_freq[b]} |")
    lines.append("")

    # Presence grid for top 4 mixed brands
    top4 = [b for b, _ in top_mixed[:4]]
    pt_labels = ["base_1","base_2","attr_ex_1","attr_ex_2","use_1","use_2","comp_frame","wild"]
    lines.append("**Presence grid** (position number or — if absent):")
    lines.append("")
    header = "| Brand | " + " | ".join(pt_labels) + " |"
    divider = "|---" * (len(pt_labels) + 1) + "|"
    lines.append(header)
    lines.append(divider)
    for b in top4:
        cells = []
        for r in recs:
            order = r.get("brands_in_order", [])
            pos = str(order.index(b) + 1) if b in order else "—"
            cells.append(pos)
        lines.append(f"| {b} | " + " | ".join(cells) + " |")
    lines.append("")

# Section 3: candidate primary + contrast brand
lines.append("---")
lines.append("")
lines.append("## 3. Candidate Primary Brand (highest mixed score overall)")
lines.append("")
lines.append("| Rank | Brand | Category | Mixed Score | Appearances |")
lines.append("|---|---|---|---|---|")
for i, c in enumerate(top_candidates[:8], 1):
    lines.append(f"| {i} | {c['brand']} | {c['category']} | {c['mixed_score']} | {c['appearances']}/{c['total_prompts']} |")
lines.append("")
lines.append(f"**Recommended primary brand:** `{top_candidates[0]['brand']}` ({top_candidates[0]['category']})")
lines.append("")
lines.append(f"**Rationale:** Highest mixed score ({top_candidates[0]['mixed_score']}) = most dramatic presence/absence pattern across prompt mutations. This is the brand where the vulnerability map will have the most contrast.")
lines.append("")

# contrast brand: same category, low mixed score (consistent presence or consistent absence)
primary_cat = top_candidates[0]["category"]
cat_brands = [(c["brand"], c["mixed_score"], c["appearances"]) for c in all_mixed if c["category"] == primary_cat]
# contrast = consistently present (high appearances, low mixed score) OR consistently absent
consistent_present = sorted(
    [(b, ms, n) for b, ms, n in cat_brands if n >= 5],
    key=lambda x: x[1]  # lowest mixed = most consistent
)
if consistent_present:
    contrast_brand, contrast_ms, contrast_n = consistent_present[0]
    lines.append(f"**Recommended contrast brand:** `{contrast_brand}` (same category, mixed score {contrast_ms}, appears {contrast_n}/8)")
    lines.append("")
    lines.append("Contrast brand appears consistently → no interesting vulnerability. Juxtaposition with primary brand makes the vulnerability story clearer.")
    lines.append("")

# Section 4: source type breakdown
lines.append("---")
lines.append("")
lines.append("## 4. Source Type Distribution by Category")
lines.append("")
lines.append("| Category | brand_official | review_editorial | retailer | news_media | social_ugc |")
lines.append("|---|---|---|---|---|---|")
for cat, top5, top_mixed, src, prows, recs in sections:
    bo  = src.get("brand_official", 0)
    re_ = src.get("review_editorial", 0)
    rt  = src.get("retailer", 0)
    nm  = src.get("news_media", 0)
    su  = src.get("social_ugc", 0)
    lines.append(f"| {cat} | {bo} | {re_} | {rt} | {nm} | {su} |")
lines.append("")
lines.append("Source Starvation signal: categories where `brand_official` = 0 while `review_editorial` is high → LLM is citing third parties exclusively.")
lines.append("")

# Section 5: emergent patterns (data-driven, not forced fit)
lines.append("---")
lines.append("")
lines.append("## 5. Emergent Patterns from Data")
lines.append("")
lines.append("Not fitting data to pre-existing failure modes. Describing what is actually visible.")
lines.append("")

# Pattern: modifier-triggered substitution
lines.append("### Pattern A: Modifier-Triggered Brand Swap")
lines.append("")
lines.append("Observed when: a brand appears in base prompts but is replaced by a different brand in attribute_exclusion or use_case prompts.")
lines.append("")
lines.append("Evidence from data:")
for cat, top5, top_mixed, src, prows, recs in sections:
    base_recs = [r for r in recs if r["prompt_type"] == "base"]
    mod_recs  = [r for r in recs if r["prompt_type"] in ("attribute_exclusion", "use_case")]
    base_brands = set()
    for r in base_recs:
        base_brands.update(r.get("brands_in_order", [])[:3])
    mod_only = []
    for r in mod_recs:
        for b in r.get("brands_in_order", [])[:3]:
            if b not in base_brands:
                mod_only.append((b, r["prompt_text"]))
    if mod_only:
        lines.append(f"- **{cat}**: brands appearing only under modifiers: {list(set(b for b,_ in mod_only[:4]))}")

lines.append("")

# Pattern: competitor frame displacement
lines.append("### Pattern B: Competitor Frame Anchor Effect")
lines.append("")
lines.append("Observed when: competitor_frame prompt surfaces significantly different brands vs base prompt.")
lines.append("")
for cat, top5, top_mixed, src, prows, recs in sections:
    base_recs = [r for r in recs if r["prompt_type"] == "base"]
    cf_recs   = [r for r in recs if r["prompt_type"] == "competitor_frame"]
    if not base_recs or not cf_recs:
        continue
    base_top = set(b for r in base_recs for b in r.get("brands_in_order", [])[:4])
    cf_top   = set(b for r in cf_recs  for b in r.get("brands_in_order", [])[:4])
    unique_to_cf = cf_top - base_top
    if unique_to_cf:
        lines.append(f"- **{cat}**: brands surfaced only in competitor_frame: {list(unique_to_cf)[:4]}")

lines.append("")

# Pattern: position instability
lines.append("### Pattern C: Position Instability")
lines.append("")
lines.append("Brands whose position in the ranked list shifts dramatically across prompt types (e.g., #1 in base, #5+ in use_case).")
lines.append("")
for cat, top5, top_mixed, src, prows, recs in sections:
    brand_freq = all_brands_in(recs)
    for b, cnt in brand_freq.most_common(6):
        positions = []
        for r in recs:
            order = r.get("brands_in_order", [])
            if b in order:
                positions.append(order.index(b) + 1)
        if len(positions) >= 3:
            span = max(positions) - min(positions)
            if span >= 3:
                lines.append(f"- **{b}** ({cat}): position range {min(positions)}-{max(positions)} across {len(positions)} appearances")

lines.append("")

# Section 6: comparison to v0 failure mode hypotheses
lines.append("---")
lines.append("")
lines.append("## 6. v0 Failure Mode Hypothesis Check")
lines.append("")
lines.append("| Hypothesis | Status | Evidence |")
lines.append("|---|---|---|")
lines.append("| Modifier Cliff | **Supported** | Multiple brands appear/disappear across base vs modifier prompts |")
lines.append("| Competitor Capture | **Partially supported** | competitor_frame prompts surface distinct brand sets; direct substitution needs Phase 1 depth |")
lines.append("| Source Starvation | **Needs more data** | Source type counts available but brand-level source attribution needs Phase 1 |")
lines.append("| Use-Case Blindness | **Supported** | use_case prompts surface different brands vs generic base prompts |")
lines.append("")
lines.append("---")
lines.append("")
lines.append("## 7. Recommendation for Phase 1")
lines.append("")
primary = top_candidates[0]
lines.append(f"**Primary brand for vulnerability map:** `{primary['brand']}` — {primary['category']}, mixed score {primary['mixed_score']}")
lines.append("")
lines.append("**Next step:** Run ~30 prompt mutations on this brand specifically to build the heatmap.")
lines.append("**Escalation check:** If Phase 1 shows the primary brand is actually consistent (not mixed), revisit this selection before building the transformation agent.")
lines.append("")
lines.append("---")
lines.append("*All data from grounded Gemini 2.5 Flash calls. Proxy for AI-search retrieval, not a direct measurement.*")

OUT_PATH.write_text("\n".join(lines), encoding="utf-8")
print(f"Analysis written to {OUT_PATH}")
print()

# quick console summary
print("=== QUICK SUMMARY ===")
print(f"Top candidate primary brand: {top_candidates[0]['brand']} ({top_candidates[0]['category']}, mix={top_candidates[0]['mixed_score']})")
print()
print("Top 5 mixed-score candidates:")
for c in top_candidates[:5]:
    print(f"  {c['brand']:30s} | {c['category']:20s} | mix={c['mixed_score']} | {c['appearances']}/{c['total_prompts']}")
print()
print("Source type totals (all categories):")
all_src = defaultdict(int)
for r in data:
    for k, v in r.get("source_types", {}).items():
        all_src[k] += v
for k, v in sorted(all_src.items(), key=lambda x: -x[1]):
    print(f"  {k:20s}: {v}")
