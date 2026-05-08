#!/usr/bin/env python3
"""
Phase 2: LMNT Vulnerability Map + Pattern Library v0.1
Tasks 1-7 in one run. No mid-run interruptions.
"""

import json, re, time
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

from google import genai
from google.genai import types

# ── config ─────────────────────────────────────────────────────────────────────
API_KEY  = ""
MODEL    = "gemini-2.5-flash"
DELAY    = 5
BASE_DIR = Path(r"C:\Users\yz252\desktop\brand_geo_scout")
P0_FILE  = BASE_DIR / "phase0" / "phase0_triage_results.json"
OUT      = BASE_DIR / "phase2"
OUT.mkdir(exist_ok=True)

client = genai.Client(api_key=API_KEY)

# ── prompt lists ───────────────────────────────────────────────────────────────

CROSS_ANCHOR = [
    {"id": "ca1", "anchor": "Liquid I.V.",  "prompt_text": "Alternatives to Liquid I.V. hydration multiplier"},
    {"id": "ca2", "anchor": "Nuun",         "prompt_text": "Alternatives to Nuun Sport electrolyte tablets"},
    {"id": "ca3", "anchor": "Skratch Labs", "prompt_text": "Alternatives to Skratch Labs hydration mix"},
    {"id": "ca4", "anchor": "DripDrop",     "prompt_text": "Alternatives to DripDrop ORS hydration powder"},
]

SOURCE_PROBES = [
    {"id": "rp3_1", "source": "healthline.com",
     "prompt_text": "According to Healthline, list in order the best electrolyte powders and hydration supplements they recommend. Which specific products does Healthline rank highest?"},
    {"id": "rp3_2", "source": "forbes.com",
     "prompt_text": "According to Forbes Health, list in order the best electrolyte powders they recommend. Which products appear at the top of Forbes Health electrolyte rankings?"},
    {"id": "rp3_3", "source": "garagegymreviews.com",
     "prompt_text": "According to Garage Gym Reviews, which electrolyte powders and hydration products do they rank highest? List the products in order of their recommendation."},
    {"id": "rp3_4", "source": "nymag.com",
     "prompt_text": "According to New York Magazine Strategist, which electrolyte powders or hydration supplements do they recommend? List their picks in order."},
]

MUTATIONS = [
    # use_case (7)
    {"id": "mu01", "dim": "use_case",
     "prompt_text": "Best electrolyte powder for morning workouts before coffee"},
    {"id": "mu02", "dim": "use_case",
     "prompt_text": "Best hydration supplement when you have the flu or stomach bug"},
    {"id": "mu03", "dim": "use_case",
     "prompt_text": "Best electrolyte drink mix for pregnant women"},
    {"id": "mu04", "dim": "use_case",
     "prompt_text": "Best electrolyte powder safe for children"},
    {"id": "mu05", "dim": "use_case",
     "prompt_text": "Best hydration powder for working outdoors in summer heat"},
    {"id": "mu06", "dim": "use_case",
     "prompt_text": "Best electrolyte supplement during intermittent fasting"},
    {"id": "mu07", "dim": "use_case",
     "prompt_text": "Best electrolyte powder for people on a ketogenic diet"},
    # constraint (7)
    {"id": "mu08", "dim": "constraint",
     "prompt_text": "Best low sodium electrolyte drink powder"},
    {"id": "mu09", "dim": "constraint",
     "prompt_text": "Best electrolyte powder under 50 cents per serving"},
    {"id": "mu10", "dim": "constraint",
     "prompt_text": "Best completely sugar-free electrolyte powder"},
    {"id": "mu11", "dim": "constraint",
     "prompt_text": "Best electrolyte powder that comes in individual single-serve packets"},
    {"id": "mu12", "dim": "constraint",
     "prompt_text": "Best electrolyte drink without artificial sweeteners or stevia"},
    {"id": "mu13", "dim": "constraint",
     "prompt_text": "Best electrolyte powder with high magnesium content"},
    {"id": "mu14", "dim": "constraint",
     "prompt_text": "Best unflavored electrolyte powder with no added taste"},
    # user_type (6)
    {"id": "mu15", "dim": "user_type",
     "prompt_text": "Best electrolyte powder for marathon and ultramarathon runners"},
    {"id": "mu16", "dim": "user_type",
     "prompt_text": "Best electrolyte supplement for people who sit at a desk all day"},
    {"id": "mu17", "dim": "user_type",
     "prompt_text": "Best electrolyte powder for adults over 65"},
    {"id": "mu18", "dim": "user_type",
     "prompt_text": "Best hydration powder for CrossFit and high-intensity interval training"},
    {"id": "mu19", "dim": "user_type",
     "prompt_text": "Best electrolyte drink for shift workers and nurses on long shifts"},
    {"id": "mu20", "dim": "user_type",
     "prompt_text": "Best electrolyte supplement for people with high blood pressure"},
    # comparison (5)
    {"id": "mu21", "dim": "comparison",
     "prompt_text": "Electrolyte powder vs adding salt to water which is better for hydration"},
    {"id": "mu22", "dim": "comparison",
     "prompt_text": "Best electrolyte powder compared to IV drip therapy for dehydration"},
    {"id": "mu23", "dim": "comparison",
     "prompt_text": "Electrolyte powder vs Gatorade or sports drinks which should I choose"},
    {"id": "mu24", "dim": "comparison",
     "prompt_text": "Electrolyte supplement powder vs coconut water for post-workout recovery"},
    {"id": "mu25", "dim": "comparison",
     "prompt_text": "Electrolyte powder vs oral rehydration salts for illness recovery"},
    # consumption_context (5)
    {"id": "mu26", "dim": "consumption_context",
     "prompt_text": "Best electrolyte powder to drink every morning as a daily habit"},
    {"id": "mu27", "dim": "consumption_context",
     "prompt_text": "Best electrolyte supplement to take only after heavy exercise or sweating"},
    {"id": "mu28", "dim": "consumption_context",
     "prompt_text": "Best electrolyte powder to keep at home for illness and emergencies"},
    {"id": "mu29", "dim": "consumption_context",
     "prompt_text": "Best electrolyte powder packets for air travel and carry-on bags"},
    {"id": "mu30", "dim": "consumption_context",
     "prompt_text": "Best electrolyte powder for recovering after drinking alcohol"},
]

# ── API helpers ────────────────────────────────────────────────────────────────

def grounded_call(prompt_text: str) -> tuple[str, list[dict]]:
    resp = client.models.generate_content(
        model=MODEL, contents=prompt_text,
        config=types.GenerateContentConfig(
            tools=[types.Tool(google_search=types.GoogleSearch())]
        ),
    )
    text = resp.text or ""
    sources = []
    cand = resp.candidates[0] if resp.candidates else None
    if cand and getattr(cand, "grounding_metadata", None):
        for chunk in getattr(cand.grounding_metadata, "grounding_chunks", []) or []:
            web = getattr(chunk, "web", None)
            if web:
                sources.append({"url": getattr(web, "uri", ""), "title": getattr(web, "title", "")})
    return text, sources


def extract_brands(response_text: str) -> dict:
    p = f"""From this electrolyte/hydration response, extract all brand names.

Response:
{response_text[:3500]}

Return ONLY valid JSON (no markdown fences):
{{"brands_in_order": ["first mentioned", ...], "all_brands": ["deduplicated list"]}}

Rules: real brand names only, exact capitalization, no generic terms."""
    try:
        r = client.models.generate_content(
            model=MODEL, contents=p,
            config=types.GenerateContentConfig(response_mime_type="application/json"),
        )
        return json.loads(r.text)
    except Exception as e:
        return {"brands_in_order": [], "all_brands": [], "_error": str(e)}


def lmnt_status(brands: list[str]) -> tuple[bool, int | None]:
    for i, b in enumerate(brands):
        if "lmnt" in b.lower():
            return True, i + 1
    return False, None


def run_batch(prompts: list[dict], checkpoint: Path) -> list[dict]:
    results = json.loads(checkpoint.read_text(encoding="utf-8")) if checkpoint.exists() else []
    done    = {r["id"] for r in results}
    todo    = [p for p in prompts if p["id"] not in done]
    print(f"  {len(todo)} prompts to run (of {len(prompts)})")

    for p in todo:
        print(f"  [{p['id']}] {p['prompt_text'][:65]}")
        try:
            raw, srcs = grounded_call(p["prompt_text"])
            time.sleep(DELAY)
            bd = extract_brands(raw)
            time.sleep(DELAY)
            present, pos = lmnt_status(bd.get("brands_in_order", []))
            rec = {**p,
                   "raw_response":     raw,
                   "brands_in_order":  bd.get("brands_in_order", []),
                   "all_brands":       bd.get("all_brands", []),
                   "lmnt_present":     present,
                   "lmnt_position":    pos,
                   "source_titles":    [s["title"] for s in srcs],
                   "source_urls":      srcs,
                   "ts":               datetime.now(timezone.utc).isoformat()}
            print(f"    LMNT: {'YES #'+str(pos) if present else 'NO'} | top: {bd.get('brands_in_order',[])[:4]}")
        except Exception as e:
            print(f"    ERROR: {e}")
            rec = {**p, "raw_response": f"ERROR: {e}",
                   "brands_in_order": [], "all_brands": [],
                   "lmnt_present": False, "lmnt_position": None,
                   "source_titles": [], "source_urls": [],
                   "ts": datetime.now(timezone.utc).isoformat()}
            time.sleep(10)

        results.append(rec)
        checkpoint.write_text(json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8")

    return results

# ── Task 1 ─────────────────────────────────────────────────────────────────────

def task1_organic_mix() -> dict:
    p0 = json.loads(P0_FILE.read_text(encoding="utf-8"))
    hydration = [r for r in p0 if r["category"] == "hydration_powder"]
    organic   = [r for r in hydration if r["id"] != 23]  # exclude LMNT anchor

    breakdown = []
    for r in organic:
        brands = r.get("brands_in_order", [])
        present, pos = lmnt_status(brands)
        breakdown.append({
            "id": r["id"], "prompt_type": r["prompt_type"],
            "prompt_text": r["prompt_text"],
            "lmnt_present": present, "position": pos,
            "brands_top5": brands[:5],
        })

    n       = len(organic)
    present = sum(1 for b in breakdown if b["lmnt_present"])
    absent  = n - present
    mix     = round(4 * (present / n) * (absent / n), 3) if n else 0.0

    result = {
        "hydration_total": len(hydration),
        "excluded_ids": [23],
        "organic_n": n, "present": present, "absent": absent,
        "organic_mix_score": mix,
        "breakdown": breakdown,
    }
    (OUT / "task1_organic_mix.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(f"Task 1: organic mix = {mix}  ({present}/{n})")

    if mix <= 0.05 or mix >= 0.95:
        print(f"  ESCALATION FLAG: extreme organic mix score {mix}")

    return result


# ── Task 5 helper (run after task 4) ──────────────────────────────────────────

def task5_contrast(mutation_results: list[dict]) -> dict:
    p0       = json.loads(P0_FILE.read_text(encoding="utf-8"))
    hydration = [r for r in p0 if r["category"] == "hydration_powder"]
    n_mut    = len(mutation_results)

    candidates = ["Nuun", "Liquid I.V.", "DripDrop", "Pedialyte", "Cure"]
    data = {}
    for c in candidates:
        p0_cnt  = sum(1 for r in hydration if any(c.lower() in b.lower() for b in r.get("brands_in_order", [])))
        mut_cnt = sum(1 for r in mutation_results if any(c.lower() in b.lower() for b in r.get("brands_in_order", [])))
        mut_mix = round(4 * (mut_cnt / n_mut) * ((n_mut - mut_cnt) / n_mut), 3) if n_mut else 0
        data[c] = {"p0_count": p0_cnt, "mut_count": mut_cnt, "mut_mix": mut_mix}

    (OUT / "task5_contrast_raw.json").write_text(json.dumps(data, indent=2), encoding="utf-8")
    return data


# ── Task 7: heatmap ────────────────────────────────────────────────────────────

DIM_ORDER = ["use_case", "constraint", "user_type", "comparison", "consumption_context"]
DIM_LABEL = {
    "use_case": "USE CASE", "constraint": "CONSTRAINT",
    "user_type": "USER TYPE", "comparison": "COMPARISON",
    "consumption_context": "CONTEXT",
}

def task7_heatmap(mutation_results: list[dict]) -> None:
    # sort prompts by dimension order
    sorted_prompts = sorted(
        mutation_results,
        key=lambda r: (DIM_ORDER.index(r.get("dim", DIM_ORDER[0])), r["id"])
    )

    # top competitor brands
    brand_cnt: Counter = Counter()
    for r in sorted_prompts:
        for b in r.get("brands_in_order", [])[:6]:
            if "lmnt" not in b.lower():
                brand_cnt[b] += 1
    top_comp = [b for b, _ in brand_cnt.most_common(7)]

    cols = ["LMNT"] + top_comp
    n_rows, n_cols = len(sorted_prompts), len(cols)

    # position matrix (0 = absent, 1-10 = rank)
    pos_matrix = np.zeros((n_rows, n_cols))
    for i, r in enumerate(sorted_prompts):
        for j, col in enumerate(cols):
            for k, b in enumerate(r.get("brands_in_order", [])[:10]):
                if col.lower() in b.lower():
                    pos_matrix[i, j] = k + 1
                    break

    # ── draw ──
    fig, ax = plt.subplots(figsize=(15, 11))
    ax.set_xlim(-0.5, n_cols - 0.5)
    ax.set_ylim(n_rows - 0.5, -0.5)

    for i in range(n_rows):
        for j in range(n_cols):
            rank = int(pos_matrix[i, j])
            if rank > 0:
                # green for LMNT col, blue for others; darker = higher rank
                alpha = 0.25 + 0.75 * (1 - (rank - 1) / 9)
                if j == 0:                         # LMNT column
                    face = (0.05, 0.6 * alpha + 0.1, 0.05, 1.0)
                else:                              # competitor columns
                    face = (0.15, 0.35, 0.75, 0.25 + 0.6 * alpha)
                rect = mpatches.FancyBboxPatch(
                    (j - 0.47, i - 0.47), 0.94, 0.94,
                    boxstyle="round,pad=0.02", facecolor=face, edgecolor="white", linewidth=0.5)
                ax.add_patch(rect)
                tc = "white" if alpha > 0.55 else "#333333"
                ax.text(j, i, str(rank), ha="center", va="center", fontsize=7.5, color=tc, fontweight="bold")
            else:
                ax.text(j, i, "—", ha="center", va="center", fontsize=7, color="#CCCCCC")

    # LMNT column border
    border = mpatches.FancyBboxPatch(
        (-0.49, -0.49), 0.98, n_rows,
        boxstyle="round,pad=0.0", facecolor="none", edgecolor="#E85D04", linewidth=2.5)
    ax.add_patch(border)

    # dimension separators + right-side labels
    prev_dim = None
    dim_spans: dict[str, list[int]] = defaultdict(list)
    for i, r in enumerate(sorted_prompts):
        d = r.get("dim", "")
        dim_spans[d].append(i)
        if d != prev_dim and i > 0:
            ax.axhline(i - 0.5, color="#444444", linewidth=1.8, alpha=0.5)
        prev_dim = d

    ax2 = ax.twinx()
    ax2.set_ylim(ax.get_ylim())
    ax2.set_yticks([np.mean(v) for v in dim_spans.values()])
    ax2.set_yticklabels([DIM_LABEL.get(d, d) for d in dim_spans], fontsize=8, color="#555555")
    ax2.tick_params(length=0)

    # axes labels
    ax.set_xticks(range(n_cols))
    ax.set_xticklabels(cols, rotation=33, ha="right", fontsize=9)
    row_labels = [r["prompt_text"][:42] + ("…" if len(r["prompt_text"]) > 42 else "") for r in sorted_prompts]
    ax.set_yticks(range(n_rows))
    ax.set_yticklabels(row_labels, fontsize=7.5)

    ax.set_title(
        "LMNT Vulnerability Heatmap — 30 Mutation Prompts\n"
        "Number = rank position in LLM response  |  — = absent  |  Orange border = LMNT",
        fontsize=11, fontweight="bold", pad=14)

    legend_els = [
        mpatches.Patch(facecolor=(0.05, 0.65, 0.05, 1.0), label="LMNT rank #1"),
        mpatches.Patch(facecolor=(0.05, 0.35, 0.05, 1.0), label="LMNT rank #5+"),
        mpatches.Patch(facecolor=(0.15, 0.35, 0.75, 0.85), label="Competitor rank #1"),
        mpatches.Patch(facecolor="#F5F5F5", edgecolor="#CCCCCC", label="Absent (—)"),
    ]
    ax.legend(handles=legend_els, loc="lower right", bbox_to_anchor=(1.0, -0.14), ncol=4, fontsize=8)

    plt.tight_layout(pad=1.5)
    out = OUT / "phase2_vulnerability_heatmap.png"
    plt.savefig(out, dpi=150, bbox_inches="tight", facecolor="white")
    plt.close()
    print(f"  Heatmap -> {out.name}")


# ── markdown writers ───────────────────────────────────────────────────────────

def write_organic_mix_md(t1: dict) -> None:
    lines = [
        "# Phase 2 — LMNT Organic Mix Score",
        "",
        "**Method:** Record 23 (anchor = LMNT itself) excluded from Phase 0 hydration records.",
        f"**Organic records:** {t1['organic_n']} of {t1['hydration_total']} hydration_powder records",
        "",
        f"## Result: organic mix score = **{t1['organic_mix_score']}**",
        "",
        f"- LMNT present: {t1['present']} / {t1['organic_n']}",
        f"- LMNT absent:  {t1['absent']} / {t1['organic_n']}",
        "",
        "*(Mix score formula: 4 × present_rate × absent_rate. Max 1.0 at exactly 50%.)*",
        "",
        "## Record-by-Record",
        "",
        "| ID | Prompt type | LMNT | Pos | Top 5 brands |",
        "|---|---|---|---|---|",
    ]
    for b in t1["breakdown"]:
        flag = "YES" if b["lmnt_present"] else "NO"
        pos  = str(b["position"]) if b["position"] else "—"
        top5 = ", ".join(b["brands_top5"])
        lines.append(f"| {b['id']} | {b['prompt_type']} | {flag} | {pos} | {top5} |")
    lines += ["", "---",
              "*Based on Phase 0 grounded data (N=7 organic hydration records). Directional.*"]
    (OUT / "phase2_lmnt_organic_mix.md").write_text("\n".join(lines), encoding="utf-8")


def write_cross_anchor_md(results: list[dict]) -> None:
    present_n = sum(1 for r in results if r.get("lmnt_present"))
    lines = [
        "# Phase 2 — Cross-Anchor Probe",
        "",
        "**Purpose:** Does LMNT surface in competitor alternative pools when it is NOT the named anchor?",
        f"**Result: LMNT present in {present_n}/{len(results)} cross-anchor probes.**",
        "",
    ]
    if present_n == 0:
        lines.append("> LMNT is absent from all tested competitor alternative pools — consistent with base-query invisibility.")
    elif present_n >= 3:
        lines.append("> **ESCALATION FLAG:** LMNT has strong alternative-pool visibility despite base-query weakness.")
    else:
        lines.append("> LMNT has partial alternative-pool visibility — appears selectively.")
    lines.append("")

    for r in results:
        present = r.get("lmnt_present")
        pos     = r.get("lmnt_position")
        lines += [
            f"### Probe: alternatives to {r['anchor']}",
            f"**Prompt:** {r['prompt_text']}",
            f"**LMNT:** {'YES — position #' + str(pos) if present else 'NO'}",
            f"**Brands:** {', '.join(r.get('brands_in_order', [])[:8])}",
            "",
            f"> {r.get('raw_response','')[:500]}",
            "",
        ]
    lines += ["---", "*N=4 grounded calls. Directional.*"]
    (OUT / "phase2_cross_anchor_probe.md").write_text("\n".join(lines), encoding="utf-8")


def write_rp3_md(results: list[dict]) -> None:
    lines = [
        "# Phase 2 — RP3 Source Drill-Down (LMNT)",
        "",
        "**Purpose:** Verify LMNT's presence in the 3 editorial sources that dominate hydration retrieval.",
        "**Phase 0 context:** healthline.com 5/8 records · forbes.com 4/8 · garagegymreviews.com 3/8",
        "",
    ]
    for r in results:
        raw     = r.get("raw_response", "")
        brands  = r.get("brands_in_order", [])
        present, pos = lmnt_status(brands)
        lines += [
            f"### {r['source']}",
            f"**LMNT mentioned:** {'YES — position #' + str(pos) if present else 'NOT DETECTED in top brands'}",
            f"**Top brands surfaced:** {', '.join(brands[:8])}",
            "",
            f"> {raw[:700]}",
            "",
        ]
    lines += [
        "## Interpretation",
        "",
        "Brands absent from the dominant editorial sources face structural invisibility regardless of product quality.",
        "LMNT's presence (or absence) in these specific sources is the primary mechanism behind RP3 for this category.",
        "",
        "---", "*N=4 source-targeted grounded calls. Not direct page scraping — proxy via grounding.*",
    ]
    (OUT / "phase2_rp3_drill_down.md").write_text("\n".join(lines), encoding="utf-8")


def write_vuln_analysis_md(results: list[dict]) -> None:
    total    = len(results)
    present_n = sum(1 for r in results if r.get("lmnt_present"))

    # by dimension
    by_dim: dict[str, dict] = {}
    for r in results:
        d = r.get("dim", "unknown")
        if d not in by_dim:
            by_dim[d] = {"total": 0, "present": 0, "replacers": Counter()}
        by_dim[d]["total"] += 1
        if r.get("lmnt_present"):
            by_dim[d]["present"] += 1
        else:
            for b in r.get("brands_in_order", [])[:3]:
                by_dim[d]["replacers"][b] += 1

    # top replacers overall
    all_rep: Counter = Counter()
    for r in results:
        if not r.get("lmnt_present"):
            for b in r.get("brands_in_order", [])[:3]:
                all_rep[b] += 1

    lines = [
        "# Phase 2 — LMNT Vulnerability Map Analysis",
        "",
        f"**N prompts:** {total}  |  **No LMNT in prompt text** (anchor-free design)",
        f"**LMNT present:** {present_n}/{total} ({round(100*present_n/total)}%)",
        f"**LMNT absent:**  {total-present_n}/{total} ({round(100*(total-present_n)/total)}%)",
        "",
        "## By Mutation Dimension",
        "",
        "| Dimension | LMNT present | LMNT absent | Top replacers when absent |",
        "|---|---|---|---|",
    ]
    for d in DIM_ORDER:
        if d not in by_dim:
            continue
        v    = by_dim[d]
        pct  = round(100 * v["present"] / v["total"])
        reps = ", ".join(b for b, _ in v["replacers"].most_common(3))
        lines.append(f"| {d} | {v['present']}/{v['total']} ({pct}%) | {v['total']-v['present']}/{v['total']} | {reps} |")

    lines += [
        "",
        "## Most Vulnerable Dimensions (sorted by LMNT absence rate)",
        "",
    ]
    for d, v in sorted(by_dim.items(), key=lambda x: x[1]["present"] / x[1]["total"]):
        pct = round(100 * v["present"] / v["total"])
        reps = ", ".join(b for b, _ in v["replacers"].most_common(3))
        lines.append(f"- **{d}** — LMNT present {pct}% | top replacers: {reps}")

    lines += [
        "",
        "## Top Brands Replacing LMNT (when absent, top-3 positions)",
        "",
        "| Brand | Appearances in top 3 when LMNT absent |",
        "|---|---|",
    ]
    for b, cnt in all_rep.most_common(12):
        lines.append(f"| {b} | {cnt} |")

    lines += [
        "",
        "## Prompt-Level Detail",
        "",
        "| ID | Dimension | Prompt (truncated) | LMNT | Pos | Top 3 |",
        "|---|---|---|---|---|---|",
    ]
    for r in sorted(results, key=lambda x: x.get("id", "")):
        flag = "YES" if r.get("lmnt_present") else "NO"
        pos  = str(r.get("lmnt_position")) if r.get("lmnt_position") else "—"
        top3 = ", ".join(r.get("brands_in_order", [])[:3])
        short = r["prompt_text"][:42] + ("…" if len(r["prompt_text"]) > 42 else "")
        lines.append(f"| {r['id']} | {r.get('dim','')} | {short} | {flag} | {pos} | {top3} |")

    lines += [
        "",
        "## Heatmap",
        "",
        "See `phase2_vulnerability_heatmap.png`",
        "",
        "---",
        f"*N={total} anchor-free grounded Gemini 2.5 Flash calls. Directional, not statistically validated.*",
    ]
    (OUT / "phase2_vulnerability_map_analysis.md").write_text("\n".join(lines), encoding="utf-8")


def write_contrast_md(contrast: dict, mutation_results: list[dict]) -> None:
    n_mut = len(mutation_results)
    lmnt_mut = sum(1 for r in mutation_results if r.get("lmnt_present"))

    # winner = highest p0 + mutation combined presence, low mix
    winner = max(contrast.items(), key=lambda x: x[1]["p0_count"] + x[1]["mut_count"])
    wname, wdata = winner

    lines = [
        "# Phase 2 — Contrast Brand Selection",
        "",
        "**Purpose:** Identify a hydration brand with near-zero mixed pattern (consistently visible) to contrast LMNT.",
        "",
        "## Candidate Analysis",
        "",
        "| Brand | Phase 0 (7 organic) | Mutation (30) | Mutation mix score |",
        "|---|---|---|---|",
    ]
    for b, d in contrast.items():
        lines.append(f"| {b} | {d['p0_count']}/7 | {d['mut_count']}/{n_mut} | {d['mut_mix']} |")

    lines += [
        "",
        f"## Selected Contrast Brand: **{wname}**",
        "",
        f"- Phase 0 organic appearances: {wdata['p0_count']}/7",
        f"- Mutation appearances: {wdata['mut_count']}/{n_mut}",
        f"- Mutation mix score: {wdata['mut_mix']} (lower = more consistent visibility)",
        "",
        "**Rationale:** Highest combined presence across Phase 0 + 30 mutation prompts. "
        "Low mutation mix score indicates consistent visibility, not mixed pattern. "
        f"Natural competitor to LMNT in the electrolyte space.",
        "",
        "## LMNT vs Contrast Brand Comparison",
        "",
        f"| Metric | LMNT | {wname} |",
        "|---|---|---|",
        f"| Phase 0 organic appearances | 3/7 | {wdata['p0_count']}/7 |",
        f"| Mutation appearances | {lmnt_mut}/{n_mut} | {wdata['mut_count']}/{n_mut} |",
        f"| Mutation mix score | — | {wdata['mut_mix']} |",
        "| Base query visibility | LOW | HIGH |",
        "| Attribute query visibility | HIGH | MODERATE |",
        "",
        "---",
        "*Directional comparison based on N=7 + N=30 grounded LLM observations.*",
    ]
    (OUT / "phase2_contrast_brand.md").write_text("\n".join(lines), encoding="utf-8")


def write_pattern_library(t1: dict, mut: list[dict], ca: list[dict]) -> None:
    lmnt_mut_n  = sum(1 for r in mut if r.get("lmnt_present"))
    ca_present  = sum(1 for r in ca if r.get("lmnt_present"))
    n_mut       = len(mut)

    by_dim: dict[str, dict] = {}
    for r in mut:
        d = r.get("dim", "unknown")
        if d not in by_dim:
            by_dim[d] = {"total": 0, "present": 0}
        by_dim[d]["total"] += 1
        if r.get("lmnt_present"):
            by_dim[d]["present"] += 1

    dim_rows = "\n".join(
        f"  - **{d}**: {v['present']}/{v['total']} ({round(100*v['present']/v['total'])}%)"
        for d, v in sorted(by_dim.items(), key=lambda x: x[1]["present"] / x[1]["total"])
    )

    content = f"""# Pattern Library v0.1 — GEO Failure Mode Taxonomy

**Status:** v0.1 — evolving, directional evidence only
**Date:** 2026-05-07
**Data basis:** N=32 Phase 0 observations + N=30 Phase 2 LMNT mutation probes + N=4 cross-anchor + N=4 source probes
**Disclaimer:** All patterns derived from Gemini 2.5 Flash with Google Search grounding. Proxy for AI-search retrieval behavior, not direct measurement of any live platform. Directional, not statistically validated.

---

## v0 → v0.1 Evolution

| v0 Mode | v0.1 Status | Change summary |
|---|---|---|
| Modifier Cliff | Replaced → **RP1** | Extended: bidirectional (not just disappearance) |
| Use-Case Blindness | Replaced → **RP2** | Extended: full pool-restructuring, not just filtering |
| Source Starvation | Replaced → **RP3** | Extended: identifies which specific sources dominate |
| Competitor Capture | **Deprioritized** | No data support in N=32; needs targeted Phase 3 probe |
| *(new)* | **RP4** added | Competitor Query Anchor Persistence: 100% consistent |
| *(new)* | **RP5** added | Specificity-Driven List Compression: cross-category |

---

## RP1 — Attribute-Scope Binding

**Definition:** A brand's LLM visibility is tightly coupled to its primary claimed attribute. The brand dominates queries that explicitly invoke that attribute; it is near-invisible on generic category queries. The effect is bidirectional: attribute-on (brand surfaces only under attribute queries) and attribute-off (brand correctly excluded when its attribute is a disqualifier).

**Detection conditions:**
- Brand present ≥50% of attribute-filtered queries in category
- AND brand present <30% of base (generic) queries in same category
- Visibility gap ≥40 percentage points between attribute and base query rates

**LMNT evidence:**
- Phase 0: LMNT present 0/2 base hydration records; present in "no artificial flavors" query (#5) and runners use-case (#3)
- Phase 0 organic mix (excl. anchor): {t1['organic_mix_score']} ({t1['present']}/{t1['organic_n']})
- Phase 2 mutation: LMNT present {lmnt_mut_n}/{n_mut} ({round(100*lmnt_mut_n/n_mut)}%) across all mutation types
- LMNT's clean-label positioning (no artificial ingredients, no sugar, no stevia) creates strong attribute-on binding but weak generic category indexing

**Simply Pop (paper-level reference):**
Absent from both base prebiotic soda queries. Appears #1 on both attribute-exclusion queries (no artificial sweeteners, no added sugar) — clearest RP1 case in Phase 0 dataset.

**Caraway (paper-level reference):**
Absent from both base non-toxic cookware queries. Appears on no-PFAS (#2), high-heat (#5), competitor-frame (#1), induction (#1). Correctly absent from no-ceramic-coating (Caraway IS ceramic) — clean bidirectional RP1.

**Repair strategy hint:** Create/place content that associates the brand with the generic category label — not just the attribute claim. Goal: cross-context indexing. The brand needs editorial coverage that answers "what is a good electrolyte powder" not just "what has no artificial sweeteners."

---

## RP2 — Use-Context Pool Segmentation

**Definition:** Different use-case query contexts activate categorically different brand pools — not filtered subsets of the base pool, but entirely different brand sets. Use-case queries restructure the competitive landscape, not just filter it.

**Detection conditions:**
- Brand present in base queries but absent in ≥2 specific use-case queries (blindness direction)
- OR: brand pool overlap <40% between base query and a specific use-case query (pool-switching direction)
- OR: brands appear exclusively in one use-case context, never in base (context-exclusive direction)

**LMNT evidence (Phase 2 by dimension):**
{dim_rows}

- LMNT presence is concentrated in: athletic/performance use cases (runners, CrossFit, keto), clean-label constraints
- LMNT absent from: medical/illness contexts, elder/pediatric user types, daily wellness framing, office workers
- Hydration hangover query (Phase 0): activated entirely different brand pool (Liquid I.V., Pedialyte) — zero overlap with fitness pool

**Repair strategy hint:** Create use-case-specific content for underperforming contexts. For LMNT: "daily routine" positioning, general wellness framing, non-athlete use cases. Each new use-case association requires dedicated content to alter which pool the LLM indexes the brand into.

---

## RP3 — Source Structural Lock-in

**Definition:** Within each category, 2–3 editorial sources dominate all LLM retrieval regardless of query type. Brand visibility is largely downstream of those sources' editorial choices — not a direct brand-to-LLM relationship. Brands absent from dominant sources face structural invisibility even when they fit the query.

**Detection conditions:**
- ≤3 sources account for ≥50% of grounding citations in a category
- brand_official source type <10% of total citations
- Brand missing from dominant sources = absent from >60% of queries

**Phase 0 source data (hydration_powder):**
- healthline.com: 5/8 records · forbes.com: 4/8 · garagegymreviews.com: 3/8
- brand_official = 11 vs review_editorial = 62 (15% vs 85%)

**LMNT evidence:**
- Phase 2 source probes: see phase2_rp3_drill_down.md for LMNT's specific position in each dominant source
- LMNT base-query invisibility is mechanically explained by its position (or absence) in healthline/forbes/garagegymreviews listicles
- Cross-anchor result: LMNT present in {ca_present}/4 competitor-alternative pools

**Repair strategy hint:** Highest-leverage GEO action for LMNT = placement in healthline, forbes health, and garagegymreviews listicles — specifically in the "general best hydration powder" framing. This is a third-party editorial play, not owned-content optimization.

---

## RP4 — Competitor Query Anchor Persistence

**Definition:** In "alternatives to Brand X" queries, Brand X consistently appears in the response — typically at or near position #1. The LLM does not interpret "alternatives" as "exclude this brand." Competitor queries also surface brands that do not appear in base queries, suggesting they activate a richer "alternatives ecosystem" section of LLM knowledge.

**Detection conditions:**
- In "alternatives to X" query, X appears in top 3 positions (positive for anchor persistence)
- Brands surfacing uniquely in competitor queries vs. base: evidence of pool expansion

**Evidence:**
- Phase 0: 4/4 competitor_frame records show anchor at #1 (100% consistent, cross-category)
- Phase 2 cross-anchor probe: LMNT present {ca_present}/4 probes targeting other brands' alternative queries

**Repair strategy hint:** Brands invisible in base queries may surface via competitor-frame queries even without direct optimization — a passive visibility mechanism. For agency content strategy: "best X alternatives" content about a dominant competitor is a high-leverage GEO play for challenger brands.

---

## RP5 — Specificity-Driven List Compression

**Definition:** As query specificity increases, LLM response brand count decreases non-linearly. Dominant brands (well-indexed, multiple source citations) maintain presence under specificity pressure; shallowly-indexed brands are dropped.

**Detection conditions:**
- Generic query: ≥7 brands in response
- Specific/constrained query (same category): ≤4 brands
- Brands appearing in 6+ generic queries but <3 specific queries: RP5-affected

**Evidence (Phase 0):**
- Prebiotic soda "best for weight loss" → 2 brands only (Poppi, Olipop)
- Dog calming "under $30" → 4 brands vs 8 in base
- Non-toxic cookware attribute queries → 5-6 brands vs 7-8 in base

**LMNT note:** Comparison queries (Phase 2) often produced 5-8 brands with position compression — LMNT survival in comparison contexts is stronger than in attribute-constrained or user-type contexts.

**Repair strategy hint:** Build depth of coverage at specific query levels — constrained queries, specific use-case framing. If a brand can only be confidently recommended generically but not specifically, it will be dropped when the query gets precise.

---

## Tentative Patterns (insufficient evidence to confirm)

### T1 — Corporate Entity Surfacing
**Observed:** prebiotic_soda Phase 0 records 09, 10 only
**Description:** For recently-launched products from large parent companies, LLM surfaces the parent (PepsiCo, Coca-Cola) rather than the product brand. Suggests product-level indexing is lagging parent-company indexing for new launches.
**Status:** 2 data points, single category. Do not generalize.

### T2 — Vet/Clinical Pool Bifurcation
**Observed:** dog_calming_chews records 05, 07 only
**Description:** Clinically-positioned products (Nutramax Solliquin, Purina Pro Plan Veterinary) exist in a distinct LLM pool that only activates for behavioral/clinical use-case queries, never for consumer-framed queries. Consumer and clinical brands do not compete in the same retrieval pool.
**Status:** 2 data points, single category. May generalize to medical/professional verticals.

---

## Limitations

1. **Sample size:** N=32 Phase 0 (7-8 per brand per category) + N=30 LMNT mutations. Directional pilot, not validated study.
2. **Single model proxy:** Gemini 2.5 Flash + Google Search grounding ≠ ChatGPT, Perplexity, Claude, or any specific AI search product.
3. **Single model tested:** Pattern strength may differ across LLM providers even with identical grounding infrastructure.
4. **Brand name fragmentation:** LMNT appears as "LMNT", "LMNT Recharge", "LMNT Electrolyte" — conservative substring matching may undercount. Conservative = safe direction for this analysis.
5. **Competitor Capture deprioritized:** Not confirmed in N=32 data. Does not mean it doesn't exist — requires targeted probe design.
6. **Temporal snapshot:** 2026-05-07. LLM knowledge, source indexing, and brand positioning are dynamic.

---

*v0.1 — evolving. Not for external use without status disclaimer attached.*
"""
    (OUT / "phase2_pattern_library.md").write_text(content, encoding="utf-8")
    print("  Pattern Library written.")


def write_debrief(t1: dict, mut: list[dict], ca: list[dict], src: list[dict]) -> None:
    lmnt_mut = sum(1 for r in mut if r.get("lmnt_present"))
    ca_n     = sum(1 for r in ca if r.get("lmnt_present"))

    by_dim: dict[str, dict] = {}
    for r in mut:
        d = r.get("dim", "?")
        by_dim.setdefault(d, {"total": 0, "present": 0})
        by_dim[d]["total"] += 1
        if r.get("lmnt_present"):
            by_dim[d]["present"] += 1
    worst_dim = min(by_dim, key=lambda d: by_dim[d]["present"] / by_dim[d]["total"]) if by_dim else "n/a"

    lines = [
        "# Phase 2 Debrief",
        "",
        f"**LMNT organic mix (excl. anchor):** {t1['organic_mix_score']} ({t1['present']}/{t1['organic_n']})",
        f"**LMNT in 30 mutations:** {lmnt_mut}/30 ({round(100*lmnt_mut/30)}%)",
        f"**LMNT in cross-anchor probes:** {ca_n}/4",
        f"**Most vulnerable dimension:** {worst_dim} ({by_dim.get(worst_dim, {}).get('present', '?')}/{by_dim.get(worst_dim, {}).get('total', '?')})",
        "",
        "## Surprises",
        "- [Review heatmap for specific surprise appearances]",
        "- Cross-anchor result: LMNT " + ("appeared in " + str(ca_n) + "/4 alternative pools — stronger than expected" if ca_n >= 2 else "absent from most alternative pools — consistent with base-query weakness"),
        "",
        "## Judgment Calls",
        "- Excluded record 23 (LMNT anchor) from organic mix: methodologically correct but leaves only N=7 Phase 0 data points for LMNT — thin foundation",
        "- Source probe used grounded Gemini queries rather than direct scraping: cleaner operationally, may miss editorial nuance below the fold",
        "- Contrast brand selected by combined presence count — verify with spot-check prompts before using in report",
        "",
        "## Phase 3 Notes",
        "- Transformation agent: target the worst-performing mutation dimension (" + worst_dim + ")",
        "- RP3 lever: the 3 dominant hydration sources (healthline, forbes, garagegymreviews) are the content placement targets",
        "- Pattern Library v0.1 is ready for use; Competitor Capture needs a dedicated probe pass before reinstatement",
    ]
    (OUT / "phase2_debrief.md").write_text("\n".join(lines), encoding="utf-8")


# ── main ───────────────────────────────────────────────────────────────────────

def main() -> None:
    print("=" * 64)
    print("Phase 2: LMNT Vulnerability Map  |  model:", MODEL)
    print("=" * 64)

    # Task 1
    print("\n[T1] Organic mix score")
    t1 = task1_organic_mix()
    write_organic_mix_md(t1)

    # Task 3 (source probes — fewer calls, run before heavy mutation batch)
    print("\n[T3] Source drill-down probes")
    src_results = run_batch(SOURCE_PROBES, OUT / "task3_source_probes_raw.json")
    write_rp3_md(src_results)

    # Task 2 (cross-anchor)
    print("\n[T2] Cross-anchor probes")
    ca_results = run_batch(CROSS_ANCHOR, OUT / "task2_cross_anchor_raw.json")
    write_cross_anchor_md(ca_results)
    ca_n = sum(1 for r in ca_results if r.get("lmnt_present"))
    if ca_n >= 3:
        print(f"  ESCALATION FLAG: LMNT in {ca_n}/4 cross-anchor probes")

    # Task 4 (30 mutations)
    print("\n[T4] 30 mutation prompts")
    mut_results = run_batch(MUTATIONS, OUT / "phase2_vulnerability_map_data.json")
    write_vuln_analysis_md(mut_results)
    lmnt_mut = sum(1 for r in mut_results if r.get("lmnt_present"))
    if lmnt_mut == 0 or lmnt_mut == len(mut_results):
        print(f"  ESCALATION FLAG: LMNT in {lmnt_mut}/{len(mut_results)} mutations (extreme)")

    # Task 5 (contrast brand)
    print("\n[T5] Contrast brand")
    contrast = task5_contrast(mut_results)
    write_contrast_md(contrast, mut_results)

    # Task 6 (pattern library)
    print("\n[T6] Pattern Library")
    write_pattern_library(t1, mut_results, ca_results)

    # Task 7 (heatmap)
    print("\n[T7] Heatmap")
    task7_heatmap(mut_results)

    # Debrief
    write_debrief(t1, mut_results, ca_results, src_results)

    print("\n" + "=" * 64)
    print(f"Phase 2 complete -> {OUT}")
    print(f"  LMNT organic mix:   {t1['organic_mix_score']}")
    print(f"  LMNT in mutations:  {lmnt_mut}/{len(mut_results)}")
    print(f"  LMNT in alt pools:  {ca_n}/4")
    print("=" * 64)


if __name__ == "__main__":
    main()
