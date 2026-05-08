#!/usr/bin/env python3
"""
Made In Deep Pattern Audit — ~50 grounded probes across multiple angles.
Outputs: deep_audit.json
"""

import json
import os
import sys
import time
from pathlib import Path

from google import genai
from google.genai import types

sys.path.insert(0, str(Path(__file__).parent.parent / "system"))

API_KEY = os.environ.get("GEMINI_API_KEY", "")
MODEL = "gemini-2.5-flash"
DELAY = 4

client = genai.Client(api_key=API_KEY)

BRAND = "Made In"

# ── Prompt suite ──────────────────────────────────────────────────────────────
# (cluster, prompt_text)
PROBES = [
    # ── PFAS label variations ──────────────────────────────────────────────
    ("pfas_label", "PFAS-free cookware sets"),
    ("pfas_label", "PFOA-free cookware"),
    ("pfas_label", "PTFE-free nonstick pans"),
    ("pfas_label", "cookware without forever chemicals"),
    ("pfas_label", "per- and polyfluoroalkyl substance free cookware"),
    ("pfas_label", "no PFAS no PFOA cookware"),
    ("pfas_label", "cookware safe from fluorinated chemicals"),

    # ── Teflon / coating framing ──────────────────────────────────────────
    ("teflon_framing", "Teflon-free cookware"),
    ("teflon_framing", "alternatives to Teflon cookware"),
    ("teflon_framing", "cookware without Teflon coating"),
    ("teflon_framing", "non-stick pan without Teflon"),
    ("teflon_framing", "safe non-stick cookware no PTFE"),

    # ── Other toxic-substance attributes ──────────────────────────────────
    ("other_attribute", "lead-free cookware"),
    ("other_attribute", "cadmium-free cooking pots"),
    ("other_attribute", "heavy metal free cookware"),
    ("other_attribute", "BPA-free cookware"),
    ("other_attribute", "nickel-free nonstick pan"),
    ("other_attribute", "non-toxic stainless steel cookware"),
    ("other_attribute", "non-toxic ceramic cookware"),
    ("other_attribute", "non-toxic carbon steel cookware"),

    # ── Material / construction specificity ──────────────────────────────
    ("material_specific", "best stainless steel cookware sets"),
    ("material_specific", "best carbon steel skillet"),
    ("material_specific", "best ceramic nonstick cookware"),
    ("material_specific", "5-ply stainless steel cookware"),
    ("material_specific", "non-toxic cast iron cookware"),

    # ── Use case: family / health-sensitive ──────────────────────────────
    ("use_case_family", "safe cookware for families with young children"),
    ("use_case_family", "non-toxic cookware for new parents"),
    ("use_case_family", "best pots and pans for pregnancy-safe cooking"),
    ("use_case_family", "cookware safe for babies and toddlers"),

    # ── Use case: performance / cooking style ─────────────────────────────
    ("use_case_cooking", "non-toxic cookware for everyday use"),
    ("use_case_cooking", "non-toxic cookware for induction stoves"),
    ("use_case_cooking", "non-toxic cookware for high-heat searing"),
    ("use_case_cooking", "best non-toxic wok"),
    ("use_case_cooking", "non-toxic pan for cooking eggs"),

    # ── Use case: diet / lifestyle ────────────────────────────────────────
    ("use_case_diet", "non-toxic cookware for keto diet"),
    ("use_case_diet", "best cookware for health-conscious cooking"),
    ("use_case_diet", "cookware recommended by nutritionists"),
    ("use_case_diet", "non-toxic cookware for clean eating"),

    # ── Generic category (broad / benchmark) ─────────────────────────────
    ("generic_category", "best non-toxic cookware"),
    ("generic_category", "safest cookware brands"),
    ("generic_category", "healthiest cookware options"),
    ("generic_category", "top rated non-toxic pots and pans"),
    ("generic_category", "best non-toxic cookware sets 2024"),

    # ── Trust / credentialing framing ─────────────────────────────────────
    ("trust_framing", "independently tested non-toxic cookware"),
    ("trust_framing", "non-toxic cookware with third-party testing"),
    ("trust_framing", "cookware brands that test for PFAS"),
    ("trust_framing", "non-toxic cookware reviewed by environmental health experts"),

    # ── Price / value framing ─────────────────────────────────────────────
    ("value_framing", "best non-toxic cookware under $200"),
    ("value_framing", "premium non-toxic cookware worth the investment"),
    ("value_framing", "best value non-toxic cookware sets"),

    # ── Discovery framing ─────────────────────────────────────────────────
    ("discovery", "what cookware is actually non-toxic"),
    ("discovery", "non-toxic cookware reddit recommendations"),
    ("discovery", "what is the safest cookware material"),
]


# ── Helpers ───────────────────────────────────────────────────────────────────

def grounded_query(prompt: str) -> tuple[str, list[dict]]:
    resp = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(
            tools=[types.Tool(google_search=types.GoogleSearch())],
        ),
    )
    text = resp.text or ""
    sources = []
    cand = resp.candidates[0] if resp.candidates else None
    if cand and getattr(cand, "grounding_metadata", None):
        for chunk in getattr(cand.grounding_metadata, "grounding_chunks", []) or []:
            web = getattr(chunk, "web", None)
            if web:
                sources.append({
                    "url": getattr(web, "uri", "") or "",
                    "title": getattr(web, "title", "") or "",
                })
    return text, sources


def llm_query(prompt: str) -> str:
    resp = client.models.generate_content(model=MODEL, contents=prompt)
    return resp.text or ""


def detect_brand(raw: str, brand: str) -> tuple[bool, int | None, list[str]]:
    extract_prompt = (
        f"Extract every brand name mentioned in this text in order of first appearance.\n\n"
        f"Text: {raw[:3000]}\n\n"
        f'Return JSON only: {{"brands": ["brand1", "brand2"]}}'
    )
    try:
        result = llm_query(extract_prompt)
        clean = result.strip()
        if clean.startswith("```"):
            clean = clean.split("```")[1]
            if clean.startswith("json"):
                clean = clean[4:]
        data = json.loads(clean)
        brands = data.get("brands", [])
        brand_lower = brand.lower()
        for i, b in enumerate(brands):
            if brand_lower in b.lower() or b.lower() in brand_lower:
                return True, i + 1, brands
        return False, None, brands
    except Exception:
        present = brand.lower() in raw.lower()
        return present, None, []


# ── Main ──────────────────────────────────────────────────────────────────────

def main():
    out_path = Path(__file__).parent / "deep_audit.json"
    results = []
    total = len(PROBES)

    print(f"Deep audit: {BRAND} | {total} probes")
    print("=" * 60)

    for idx, (cluster, prompt_text) in enumerate(PROBES, 1):
        print(f"  [{idx:2d}/{total}] [{cluster}] {prompt_text[:60]}...")
        try:
            raw, sources = grounded_query(prompt_text)
            time.sleep(DELAY)
            present, position, all_brands = detect_brand(raw, BRAND)
            time.sleep(DELAY)
            source_titles = [s["title"] for s in sources]
            status = f"pos={position}" if present else "absent"
            print(f"    -> {status} | brands: {len(all_brands)} | sources: {len(source_titles)}")
            results.append({
                "cluster": cluster,
                "prompt_text": prompt_text,
                "present": present,
                "position": position,
                "brand_count": len(all_brands),
                "all_brands": all_brands[:15],
                "source_titles": source_titles,
                "source_count": len(source_titles),
            })
        except Exception as e:
            print(f"    -> ERROR: {e}")
            results.append({
                "cluster": cluster,
                "prompt_text": prompt_text,
                "present": False,
                "position": None,
                "brand_count": 0,
                "all_brands": [],
                "source_titles": [],
                "source_count": 0,
                "error": str(e),
            })

    # Save
    out_path.write_text(json.dumps(results, indent=2), encoding="utf-8")
    print(f"\nSaved {len(results)} results -> {out_path}")

    # Quick summary
    by_cluster: dict[str, list] = {}
    for r in results:
        by_cluster.setdefault(r["cluster"], []).append(r)

    print("\n── Presence by cluster ──")
    for cluster, items in sorted(by_cluster.items()):
        n = len(items)
        hits = sum(1 for r in items if r["present"])
        print(f"  {cluster:<25} {hits}/{n}  ({hits/n:.0%})")


if __name__ == "__main__":
    main()
