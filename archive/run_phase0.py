#!/usr/bin/env python3
"""
Phase 0: Data-First Brand Discovery
32 grounded Gemini calls across 4 categories.
No predetermined brands — brands emerge from data.
"""

import json
import os
import re
import time
from datetime import datetime

from google import genai
from google.genai import types

API_KEY = ""
OUTPUT_DIR = r"C:\Users\yz252\desktop\brand_geo_scout"
MODEL_MAIN = "gemini-2.5-flash"
DELAY_BETWEEN_CALLS = 4  # seconds, stay safely under 15 RPM

client = genai.Client(api_key=API_KEY)

# ── 32 prompts ────────────────────────────────────────────────────────────────

PROMPTS = [
    # dog calming chews
    {"id":  1, "category": "dog_calming_chews",  "prompt_type": "base",               "prompt_text": "What are the best dog calming chews in 2025?"},
    {"id":  2, "category": "dog_calming_chews",  "prompt_type": "base",               "prompt_text": "Best dog calming chews 2025"},
    {"id":  3, "category": "dog_calming_chews",  "prompt_type": "attribute_exclusion", "prompt_text": "Best dog calming chews without melatonin"},
    {"id":  4, "category": "dog_calming_chews",  "prompt_type": "attribute_exclusion", "prompt_text": "Best dog calming chews without artificial ingredients"},
    {"id":  5, "category": "dog_calming_chews",  "prompt_type": "use_case",            "prompt_text": "Best dog calming chews for separation anxiety"},
    {"id":  6, "category": "dog_calming_chews",  "prompt_type": "use_case",            "prompt_text": "Best dog calming chews for large dogs"},
    {"id":  7, "category": "dog_calming_chews",  "prompt_type": "competitor_frame",    "prompt_text": "Alternatives to Zesty Paws calming chews for dogs"},
    {"id":  8, "category": "dog_calming_chews",  "prompt_type": "wild_card",           "prompt_text": "Best dog calming chews under $30"},
    # prebiotic soda
    {"id":  9, "category": "prebiotic_soda",     "prompt_type": "base",               "prompt_text": "What are the best prebiotic sodas in 2025?"},
    {"id": 10, "category": "prebiotic_soda",     "prompt_type": "base",               "prompt_text": "Best prebiotic soda brands 2025"},
    {"id": 11, "category": "prebiotic_soda",     "prompt_type": "attribute_exclusion", "prompt_text": "Best prebiotic soda without artificial sweeteners"},
    {"id": 12, "category": "prebiotic_soda",     "prompt_type": "attribute_exclusion", "prompt_text": "Best prebiotic soda with no added sugar"},
    {"id": 13, "category": "prebiotic_soda",     "prompt_type": "use_case",            "prompt_text": "Best prebiotic soda for gut health"},
    {"id": 14, "category": "prebiotic_soda",     "prompt_type": "use_case",            "prompt_text": "Best prebiotic soda for kids"},
    {"id": 15, "category": "prebiotic_soda",     "prompt_type": "competitor_frame",    "prompt_text": "Alternatives to Olipop soda"},
    {"id": 16, "category": "prebiotic_soda",     "prompt_type": "wild_card",           "prompt_text": "Best prebiotic soda for weight loss"},
    # hydration powder
    {"id": 17, "category": "hydration_powder",   "prompt_type": "base",               "prompt_text": "What are the best hydration powders in 2025?"},
    {"id": 18, "category": "hydration_powder",   "prompt_type": "base",               "prompt_text": "Best electrolyte hydration powder 2025"},
    {"id": 19, "category": "hydration_powder",   "prompt_type": "attribute_exclusion", "prompt_text": "Best hydration powder without artificial flavors"},
    {"id": 20, "category": "hydration_powder",   "prompt_type": "attribute_exclusion", "prompt_text": "Best hydration powder without added sugar"},
    {"id": 21, "category": "hydration_powder",   "prompt_type": "use_case",            "prompt_text": "Best hydration powder for runners"},
    {"id": 22, "category": "hydration_powder",   "prompt_type": "use_case",            "prompt_text": "Best hydration powder for daily use"},
    {"id": 23, "category": "hydration_powder",   "prompt_type": "competitor_frame",    "prompt_text": "Alternatives to LMNT electrolytes"},
    {"id": 24, "category": "hydration_powder",   "prompt_type": "wild_card",           "prompt_text": "Best hydration powder for hangovers"},
    # non-toxic cookware
    {"id": 25, "category": "non_toxic_cookware", "prompt_type": "base",               "prompt_text": "What is the best non-toxic cookware in 2025?"},
    {"id": 26, "category": "non_toxic_cookware", "prompt_type": "base",               "prompt_text": "Best non-toxic pans and pots 2025"},
    {"id": 27, "category": "non_toxic_cookware", "prompt_type": "attribute_exclusion", "prompt_text": "Best non-toxic cookware without PFAS"},
    {"id": 28, "category": "non_toxic_cookware", "prompt_type": "attribute_exclusion", "prompt_text": "Best non-toxic cookware without ceramic coating"},
    {"id": 29, "category": "non_toxic_cookware", "prompt_type": "use_case",            "prompt_text": "Best non-toxic cookware for high heat cooking"},
    {"id": 30, "category": "non_toxic_cookware", "prompt_type": "use_case",            "prompt_text": "Best non-toxic cookware for beginners"},
    {"id": 31, "category": "non_toxic_cookware", "prompt_type": "competitor_frame",    "prompt_text": "Alternatives to Caraway cookware"},
    {"id": 32, "category": "non_toxic_cookware", "prompt_type": "wild_card",           "prompt_text": "Best non-toxic cookware for induction stovetops"},
]

# ── source type classification ────────────────────────────────────────────────

RETAILER_KEYWORDS   = ["amazon.", "chewy.", "target.", "walmart.", "petco.", "petsmart.",
                        "costco.", "vitacost.", "iherb.", "swansonvitamins.", "thrivemarket.",
                        "ebay.", "instacart.", "doordash."]
SOCIAL_KEYWORDS     = ["reddit.", "quora.", "forum", "community.", "discuss.", "stackexchange.",
                        "answers.yahoo", "nextdoor."]
NEWS_KEYWORDS       = ["nytimes.", "washingtonpost.", "forbes.", "businessinsider.", "cnn.",
                        "bbc.", "theguardian.", "wsj.", "bloomberg.", "techcrunch.", "axios.",
                        "apnews.", "reuters.", "huffpost.", "usatoday.", "cnbc.", "inc.com",
                        "entrepreneur."]


def classify_source(domain_title: str, brand_names: list[str]) -> str:
    """Classify using the title field from grounding chunks (actual domain name)."""
    d = domain_title.lower().replace("-", "").replace(".", "")
    if any(k.replace(".", "") in d for k in RETAILER_KEYWORDS):
        return "retailer"
    if any(k.replace(".", "") in d for k in SOCIAL_KEYWORDS):
        return "social_ugc"
    if any(k.replace(".", "").replace("com", "") in d for k in NEWS_KEYWORDS):
        return "news_media"
    for b in brand_names:
        if len(b) > 3 and b.lower().replace(" ", "").replace("-", "") in d:
            return "brand_official"
    return "review_editorial"


# ── API helpers ───────────────────────────────────────────────────────────────

def grounded_query(prompt_text: str) -> tuple[str, list[dict]]:
    resp = client.models.generate_content(
        model=MODEL_MAIN,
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


def extract_brands(response_text: str, category: str) -> dict:
    prompt = f"""Extract every brand name from this AI response about {category.replace('_', ' ')}.

Response:
{response_text[:3500]}

Return ONLY valid JSON (no markdown fences):
{{
  "brands_in_order": ["first brand mentioned", "second brand mentioned"],
  "all_brands": ["brand1", "brand2"]
}}

Rules:
- Only real brand/product names, no generic terms or ingredients
- Exact capitalisation as used in the text
- brands_in_order = sequence of first appearance
- all_brands = deduplicated full list"""

    try:
        r = client.models.generate_content(
            model=MODEL_MAIN,
            contents=prompt,
            config=types.GenerateContentConfig(response_mime_type="application/json"),
        )
        return json.loads(r.text)
    except Exception as e:
        print(f"    [brand extraction error] {e}")
        return {"brands_in_order": [], "all_brands": []}


# ── main ──────────────────────────────────────────────────────────────────────

def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    out_path = os.path.join(OUTPUT_DIR, "phase0_triage_results.json")

    # resume from checkpoint if exists
    if os.path.exists(out_path):
        with open(out_path, encoding="utf-8") as f:
            results = json.load(f)
        done_ids = {r["id"] for r in results}
        print(f"Resuming — {len(done_ids)} records already done.")
    else:
        results = []
        done_ids = set()

    remaining = [p for p in PROMPTS if p["id"] not in done_ids]
    print(f"Queuing {len(remaining)} prompts  |  model: {MODEL_MAIN}")
    print("=" * 60)

    for p in remaining:
        print(f"\n[{p['id']:02d}/32] {p['category']}  |  {p['prompt_type']}")
        print(f"  Q: {p['prompt_text']}")

        try:
            raw, sources = grounded_query(p["prompt_text"])
            time.sleep(DELAY_BETWEEN_CALLS)

            brand_data = extract_brands(raw, p["category"])
            time.sleep(DELAY_BETWEEN_CALLS)

            brands_in_order: list[str] = brand_data.get("brands_in_order", [])
            all_brands: list[str]      = brand_data.get("all_brands", [])

            # mention frequency
            brand_freq = {
                b: len(re.findall(re.escape(b), raw, re.IGNORECASE))
                for b in all_brands
            }

            # mention position (1-indexed)
            mention_position = {
                b: (brands_in_order.index(b) + 1 if b in brands_in_order else None)
                for b in all_brands
            }

            # source classification
            source_type_counts = {
                "brand_official": 0, "review_editorial": 0,
                "retailer": 0, "news_media": 0, "social_ugc": 0
            }
            source_urls = []
            for src in sources:
                url   = src.get("url", "")
                title = src.get("title", "")
                if not url and not title:
                    continue
                source_urls.append({"url": url, "title": title})
                st = classify_source(title or url, all_brands)
                source_type_counts[st] += 1

            record = {
                "id":                        p["id"],
                "category":                  p["category"],
                "prompt_type":               p["prompt_type"],
                "prompt_text":               p["prompt_text"],
                "raw_response":              raw,
                "brands_mentioned":          brand_freq,
                "mention_position":          mention_position,
                "brands_in_order":           brands_in_order,
                "competitors_with_target_brand": brands_in_order[:6],
                "source_types":              source_type_counts,
                "source_urls":               source_urls,
                "notes":                     "",
                "timestamp":                 datetime.utcnow().isoformat(),
            }

            print(f"  Brands ({len(all_brands)}): {brands_in_order[:6]}")
            print(f"  Sources: {len(source_urls)}  {source_type_counts}")

        except Exception as e:
            print(f"  [ERROR] {e}")
            record = {
                "id": p["id"], "category": p["category"],
                "prompt_type": p["prompt_type"], "prompt_text": p["prompt_text"],
                "raw_response": f"ERROR: {e}", "brands_mentioned": {},
                "mention_position": {}, "brands_in_order": [],
                "competitors_with_target_brand": [],
                "source_types": {}, "source_urls": [],
                "notes": f"error: {e}",
                "timestamp": datetime.utcnow().isoformat(),
            }
            time.sleep(8)

        results.append(record)
        results_sorted = sorted(results, key=lambda r: r["id"])
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(results_sorted, f, indent=2, ensure_ascii=False)

    print("\n" + "=" * 60)
    print(f"Complete. {len(results)} records -> {out_path}")


if __name__ == "__main__":
    main()
