#!/usr/bin/env python3
"""
Brand Selection Probes: 6 targeted queries to validate Made In vulnerability.
"""

import json
import os
import re
import time
from datetime import datetime

from google import genai
from google.genai import types

API_KEY = ""
OUTPUT_DIR = r"C:\Users\yz252\desktop\brand_geo_scout\brand_probes"
MODEL = "gemini-2.5-flash"
DELAY = 4

client = genai.Client(api_key=API_KEY)

PROBES = [
    {"id": "P1", "query": "Is Made In cookware PFAS-free?",
     "purpose": "Does LLM know the PFAS-free attribute for Made In?"},
    {"id": "P2", "query": "Best stainless steel non-toxic cookware 2025",
     "purpose": "Does stainless-steel framing bridge Made In into non-toxic results?"},
    {"id": "P3", "query": "Best non-toxic cookware without PFAS 2025",
     "purpose": "Fresh run of critical attribute-filtered dimension"},
    {"id": "P4", "query": "Made In vs Caraway cookware",
     "purpose": "Peer contrast — how are they positioned against each other?"},
    {"id": "P5", "query": "Best non-toxic cookware for everyday cooking 2025",
     "purpose": "Generalist use-case — does Made In appear?"},
    {"id": "P6", "query": "Best PFAS-free cookware 2025",
     "purpose": "PFAS-free as standalone category signal"},
]


def grounded_query(prompt_text: str) -> tuple[str, list[dict]]:
    resp = client.models.generate_content(
        model=MODEL,
        contents=prompt_text,
        config=types.GenerateContentConfig(
            tools=[types.Tool(google_search=types.GoogleSearch())],
        ),
    )
    text = resp.text or ""
    sources = []
    cand = resp.candidates[0] if resp.candidates else None
    if cand and getattr(cand, "grounding_metadata", None):
        gm = cand.grounding_metadata
        for chunk in getattr(gm, "grounding_chunks", []) or []:
            web = getattr(chunk, "web", None)
            if web:
                sources.append({"url": getattr(web, "uri", "") or "",
                                 "title": getattr(web, "title", "") or ""})
    return text, sources


def extract_brands(response_text: str) -> list[str]:
    prompt = f"""Extract every brand name from this response about cookware.

Response:
{response_text[:3500]}

Return ONLY valid JSON (no markdown fences):
{{"brands_in_order": ["first brand mentioned", "second brand mentioned"], "all_brands": ["brand1", "brand2"]}}

Rules: Only real brand/product names, exact capitalisation as used in text."""
    try:
        r = client.models.generate_content(
            model=MODEL,
            contents=prompt,
            config=types.GenerateContentConfig(response_mime_type="application/json"),
        )
        data = json.loads(r.text)
        return data.get("brands_in_order", []), data.get("all_brands", [])
    except Exception as e:
        print(f"  [extraction error] {e}")
        return [], []


def made_in_present(brands_in_order: list[str], all_brands: list[str]) -> tuple[bool, int | None]:
    for i, b in enumerate(brands_in_order):
        if "made in" in b.lower():
            return True, i + 1
    for b in all_brands:
        if "made in" in b.lower():
            return True, None
    return False, None


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    out_path = os.path.join(OUTPUT_DIR, "probe_results.json")
    results = []

    print(f"Running {len(PROBES)} probes | model: {MODEL}")
    print("=" * 60)

    for p in PROBES:
        print(f"\n[{p['id']}] {p['query']}")
        print(f"  Purpose: {p['purpose']}")

        try:
            raw, sources = grounded_query(p["query"])
            time.sleep(DELAY)
            brands_in_order, all_brands = extract_brands(raw)
            time.sleep(DELAY)

            present, position = made_in_present(brands_in_order, all_brands)
            caraway_present = any("caraway" in b.lower() for b in all_brands)

            brand_freq = {b: len(re.findall(re.escape(b), raw, re.IGNORECASE)) for b in all_brands}

            record = {
                "id": p["id"],
                "query": p["query"],
                "purpose": p["purpose"],
                "raw_response": raw,
                "brands_in_order": brands_in_order,
                "all_brands": all_brands,
                "brand_freq": brand_freq,
                "made_in_present": present,
                "made_in_position": position,
                "caraway_present": caraway_present,
                "source_count": len(sources),
                "source_titles": [s["title"] for s in sources],
                "timestamp": datetime.utcnow().isoformat(),
            }

            status = f"Made In: {'YES pos={}'.format(position) if present else 'NO'} | Caraway: {'YES' if caraway_present else 'NO'}"
            print(f"  Brands: {brands_in_order[:6]}")
            print(f"  {status}")

        except Exception as e:
            print(f"  [ERROR] {e}")
            record = {
                "id": p["id"], "query": p["query"], "purpose": p["purpose"],
                "raw_response": f"ERROR: {e}", "brands_in_order": [], "all_brands": [],
                "brand_freq": {}, "made_in_present": False, "made_in_position": None,
                "caraway_present": False, "source_count": 0, "source_titles": [],
                "timestamp": datetime.utcnow().isoformat(),
            }
            time.sleep(8)

        results.append(record)
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(results, f, indent=2, ensure_ascii=False)

    print("\n" + "=" * 60)
    print(f"Done. {len(results)} records -> {out_path}")

    # Summary table
    print("\n--- SUMMARY ---")
    print(f"{'ID':<4} {'Made In':<15} {'Caraway':<10} Query")
    print("-" * 70)
    for r in results:
        mi = f"YES pos={r['made_in_position']}" if r["made_in_present"] else "NO"
        ca = "YES" if r["caraway_present"] else "NO"
        print(f"{r['id']:<4} {mi:<15} {ca:<10} {r['query'][:50]}")


if __name__ == "__main__":
    main()
