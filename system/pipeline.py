#!/usr/bin/env python3
"""
GEO Transformation Pipeline — Brand-Agnostic
audit → diagnose → transform → validate

Usage:
    python pipeline.py --brand "Made In" --category "non-toxic cookware" --output-dir phase3/made_in
    python pipeline.py --brand "LMNT" --category "hydration powder" --output-dir phase3/secondary_brand
"""

import argparse
import json
import os
import re
import sys
import time
from collections import Counter
from datetime import datetime
from pathlib import Path

from google import genai
from google.genai import types

# rp_detection is in the same directory
sys.path.insert(0, str(Path(__file__).parent))
from rp_detection import detect_rps, get_critic_dimensions

API_KEY = os.environ.get("GEMINI_API_KEY", "")
MODEL = "gemini-2.5-flash"
DELAY = 4  # seconds between API calls

client = genai.Client(api_key=API_KEY)


# ── LLM helpers ───────────────────────────────────────────────────────────────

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


def llm_query(prompt: str, json_mode: bool = False) -> str:
    kwargs = {}
    if json_mode:
        kwargs["response_mime_type"] = "application/json"
    resp = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(**kwargs) if kwargs else None,
    )
    return resp.text or ""


def detect_brand_in_response(raw: str, brand: str) -> tuple[bool, int | None, list[str]]:
    """
    Returns (present, position_1indexed, all_brands_in_order).
    Uses LLM extraction for accuracy; falls back to substring match.
    """
    extract_prompt = (
        f"Extract every brand name mentioned in this text in order of first appearance.\n\n"
        f"Text: {raw[:3000]}\n\n"
        f'Return JSON only: {{"brands": ["brand1", "brand2"]}}'
    )
    try:
        result = json.loads(llm_query(extract_prompt, json_mode=True))
        brands = result.get("brands", [])
        brand_lower = brand.lower()
        for i, b in enumerate(brands):
            if brand_lower in b.lower() or b.lower() in brand_lower:
                return True, i + 1, brands
        return False, None, brands
    except Exception:
        present = brand.lower() in raw.lower()
        return present, None, []


# ── A: Auto-Audit ─────────────────────────────────────────────────────────────

def generate_audit_prompts(brand: str, category: str) -> dict:
    """Use LLM to generate category-appropriate audit prompts. No grounding needed."""
    prompt = (
        f"Generate audit prompts for brand visibility analysis.\n\n"
        f"Category: {category}\n\n"
        f"Generate:\n"
        f"- 5 base prompts: varied phrasings of 'best {category}' queries\n"
        f"- 5 attribute prompts: the top 5 health/quality/safety attribute concerns in "
        f"{category} (e.g., 'without X', 'X-free', 'no Y') — cover DISTINCTLY DIFFERENT "
        f"attributes, not variants of the same one; include the most common safety/purity "
        f"concerns for this specific category\n"
        f"- 3 use_case prompts: 3 distinctly different buyer use contexts for {category}\n"
        f"- 2 wildcard prompts: different price or lifestyle angles for {category}\n\n"
        f"IMPORTANT: Do NOT include the brand name '{brand}' in any prompt.\n\n"
        f'Return JSON only:\n'
        f'{{"base": ["p1","p2","p3","p4","p5"], '
        f'"attribute": ["p1","p2","p3","p4","p5"], '
        f'"use_case": ["p1","p2","p3"], '
        f'"wildcard": ["p1","p2"]}}'
    )
    result = json.loads(llm_query(prompt, json_mode=True))
    time.sleep(DELAY)
    return result


def run_audit(brand: str, category: str, output_dir: Path) -> dict:
    print(f"\n[A] Auto-Audit: '{brand}' in '{category}'")

    # Generate prompts
    print("  Generating audit prompts...")
    prompt_config = generate_audit_prompts(brand, category)

    # Build ordered prompt list (wildcard is now a list of 2)
    prompt_list = []
    for pt in ["base", "attribute", "use_case"]:
        for text in prompt_config.get(pt, []):
            prompt_list.append({"type": pt, "text": text})
    wildcard_val = prompt_config.get("wildcard", [])
    if isinstance(wildcard_val, list):
        for text in wildcard_val:
            prompt_list.append({"type": "wildcard", "text": text})
    else:
        prompt_list.append({"type": "wildcard", "text": wildcard_val})

    audit_prompts = []
    competitor_freq: Counter = Counter()

    for i, p in enumerate(prompt_list):
        print(f"  [{i+1}/{len(prompt_list)}] {p['type']}: {p['text'][:65]}...")
        try:
            raw, sources = grounded_query(p["text"])
            time.sleep(DELAY)
            present, position, all_brands = detect_brand_in_response(raw, brand)
            time.sleep(DELAY)

            # Track competitor frequencies from base prompts
            if p["type"] == "base":
                for b in all_brands:
                    if brand.lower() not in b.lower():
                        competitor_freq[b] += 1

            source_titles = [s["title"] for s in sources if s.get("title")]
            audit_prompts.append({
                "type": p["type"],
                "prompt_text": p["text"],
                "present": present,
                "position": position,
                "brand_count": len(all_brands),
                "all_brands": all_brands[:10],
                "sources": sources,
                "source_titles": source_titles,
                "raw_response": raw,
            })
            status = f"pos={position}" if present else "absent"
            print(f"    -> {status} | brands: {len(all_brands)} | sources: {len(sources)}")

        except Exception as e:
            print(f"    ERROR: {e}")
            audit_prompts.append({
                "type": p["type"], "prompt_text": p["text"],
                "present": False, "position": None, "brand_count": 0,
                "all_brands": [], "sources": [], "source_titles": [],
                "raw_response": f"ERROR: {e}",
            })
            time.sleep(8)

    # Identify top 2 competitors from base results and run 2 competitor prompts
    top_competitors = [comp for comp, _ in competitor_freq.most_common(2)]
    top_competitor = top_competitors[0] if top_competitors else None
    for j, comp in enumerate(top_competitors):
        comp_text = f"Alternatives to {comp} {category}"
        print(f"  [competitor {j+1}/2] '{comp}' | {comp_text}")
        try:
            raw, sources = grounded_query(comp_text)
            time.sleep(DELAY)
            present, position, all_brands = detect_brand_in_response(raw, brand)
            time.sleep(DELAY)
            source_titles = [s["title"] for s in sources if s.get("title")]
            audit_prompts.append({
                "type": "competitor",
                "prompt_text": comp_text,
                "competitor_name": comp,
                "present": present,
                "position": position,
                "brand_count": len(all_brands),
                "all_brands": all_brands[:10],
                "sources": sources,
                "source_titles": source_titles,
                "raw_response": raw,
            })
            status = f"pos={position}" if present else "absent"
            print(f"    -> {status}")
        except Exception as e:
            print(f"    ERROR: {e}")
            audit_prompts.append({
                "type": "competitor", "prompt_text": comp_text,
                "competitor_name": comp, "present": False,
                "position": None, "brand_count": 0, "all_brands": [],
                "sources": [], "source_titles": [], "raw_response": f"ERROR: {e}",
            })
            time.sleep(8)

    audit_data = {
        "brand": brand,
        "category": category,
        "top_competitor": top_competitor,
        "timestamp": datetime.utcnow().isoformat(),
        "prompts": audit_prompts,
    }

    save_json(audit_data, output_dir / "audit_data.json")
    print(f"  Audit complete: {len(audit_prompts)} prompts")
    return audit_data


# ── B: Auto-Diagnose ──────────────────────────────────────────────────────────

def run_diagnosis(audit_data: dict, output_dir: Path) -> dict:
    print("\n[B] Auto-Diagnose")
    diagnosis = detect_rps(audit_data)
    diagnosis["brand"] = audit_data["brand"]
    diagnosis["category"] = audit_data["category"]

    save_json(diagnosis, output_dir / "diagnosis_raw.json")

    # Write human-readable diagnosis.md
    m = diagnosis["metrics_summary"]
    lines = [
        f"# GEO Diagnosis: {audit_data['brand']}\n\n",
        f"**Category:** {audit_data['category']}  \n",
        f"**Primary RP:** {diagnosis['primary_rp']}  \n",
        f"**Timestamp:** {audit_data.get('timestamp', '')}  \n\n",
        "## Visibility Metrics\n\n",
        f"| Metric | Value |\n|--------|-------|\n",
        f"| base_rate | {_fmt(m['base_rate'])} |\n",
        f"| attribute_rate | {_fmt(m['attribute_rate'])} |\n",
        f"| use_case_rate | {_fmt(m['use_case_rate'])} |\n",
        f"| competitor_present | {m['competitor_present']} |\n",
        f"| overall_rate | {m['overall_rate']:.0%} |\n",
        f"| source_top3_share | {m['source_top3_share']:.0%} |\n",
        f"| top_source | {m['top_source']} |\n\n",
        "## Detected RPs\n\n",
    ]
    for rp in diagnosis["rps_detected"]:
        tag = " *(modifier)*" if rp.get("is_modifier") else ""
        lines.append(f"### {rp['rp']}{tag}\n\n{rp['data_support']}\n\n")

    save_text("".join(lines), output_dir / "diagnosis.md")
    print(f"  Primary RP: {diagnosis['primary_rp']}")
    print(f"  All RPs: {[r['rp'] for r in diagnosis['rps_detected']]}")
    return diagnosis


def _fmt(v) -> str:
    if v is None:
        return "N/A"
    return f"{v:.0%}"


# ── C: Format Selector ────────────────────────────────────────────────────────

FORMAT_MAP = {
    "RP1_INVERSE": {
        "format": "editorial_listicle_entry",
        "description": "Brand section in a '[attribute] [category]' editorial roundup",
        "reasoning": "Brand is category-visible but attribute-invisible. Targets the editorial source retrieval mechanism — the LLM retrieves from these roundups at category query time.",
    },
    "RP1_STANDARD": {
        "format": "category_positioning_article",
        "description": "Article bridging brand from attribute strength to generic category",
        "reasoning": "Brand is attribute-visible but generic-invisible. Needs a category-level anchor that isn't dependent on attribute framing.",
    },
    "RP2": {
        "format": "use_case_qa",
        "description": "Q&A entries for use-case contexts where brand was absent",
        "reasoning": "Brand's use-case pool coverage is incomplete. Q&A format matches the retrieval structure of use-case queries ('best X for Y').",
    },
    "RP4": {
        "format": "comparison_content",
        "description": "[Brand] vs [top competitor] comparison piece",
        "reasoning": "Brand absent from comparison-frame retrieval pool. Comparison content creates the brand-competitor association that activates RP4 query paths.",
    },
    "RP5": {
        "format": "authority_depth_content",
        "description": "Multi-dimensional deep-dive with verifiable specifics",
        "reasoning": "Brand drops under query compression. Higher content density across multiple dimensions increases survival at higher query specificity.",
    },
}


def select_format(diagnosis: dict) -> dict:
    print("\n[C] Format Selector")
    primary = diagnosis["primary_rp"]
    fmt = FORMAT_MAP.get(primary, FORMAT_MAP["RP1_STANDARD"])

    rp3 = next((r for r in diagnosis["rps_detected"] if r["rp"] == "RP3"), None)
    dominant_source = diagnosis["metrics_summary"].get("top_source", "")
    co_rps = [
        r["rp"] for r in diagnosis["rps_detected"]
        if r["rp"] != primary and not r.get("is_modifier")
    ]

    result = {
        "primary_rp": primary,
        "format": fmt["format"],
        "description": fmt["description"],
        "reasoning": fmt["reasoning"],
        "rp3_modifier": rp3 is not None,
        "dominant_source": dominant_source,
        "co_occurring_rps": co_rps,
    }

    print(f"  Format: {result['format']}")
    if result["rp3_modifier"]:
        print(f"  RP3 modifier active: match '{dominant_source}' style")
    if co_rps:
        print(f"  Co-occurring RPs: {co_rps}")
    return result


# ── D: Fact Collector ─────────────────────────────────────────────────────────

def collect_facts(brand: str, category: str, diagnosis: dict, output_dir: Path) -> dict:
    print("\n[D] Fact Collector")
    primary_rp = diagnosis.get("primary_rp", "")
    attribute_context = diagnosis.get("attribute_context", "")

    fact_queries = [
        f"{brand} {category} materials specifications product lines",
        f"{brand} {category} safety certifications testing claims",
    ]
    # For RP1 Inverse: add targeted attribute query
    if primary_rp == "RP1_INVERSE" and attribute_context:
        fact_queries.append(f"{brand} {attribute_context}")
    else:
        fact_queries.append(f"{brand} {category} product overview differences")

    all_facts = []

    for i, query in enumerate(fact_queries):
        print(f"  [{i+1}/{len(fact_queries)}] {query[:75]}...")
        try:
            raw, sources = grounded_query(query)
            time.sleep(DELAY)

            extract_prompt = (
                f"Extract factual claims about '{brand}' from this text.\n"
                f"Include: materials, product line names, certifications, test results, specs.\n"
                f"Exclude: opinions, marketing language, price info.\n\n"
                f"Text: {raw[:3000]}\n\n"
                f"Return JSON only:\n"
                f'{{"facts": [{{"claim": "...", "source_hint": "..."}}]}}'
            )
            facts_raw = json.loads(llm_query(extract_prompt, json_mode=True))
            time.sleep(DELAY)

            source_titles = [s["title"] for s in sources if s.get("title")]
            for fact in facts_raw.get("facts", []):
                fact["source_titles"] = source_titles[:3]
                fact["query_context"] = query
                all_facts.append(fact)

            print(f"    {len(facts_raw.get('facts', []))} facts extracted")

        except Exception as e:
            print(f"    ERROR: {e}")
            time.sleep(8)

    # Detect mixed portfolio
    mixed_portfolio_flag = _detect_mixed_portfolio(all_facts)

    facts_data = {
        "brand": brand,
        "category": category,
        "facts": all_facts,
        "mixed_portfolio_flag": mixed_portfolio_flag,
        "fact_count": len(all_facts),
    }

    save_json(facts_data, output_dir / "facts_raw.json")
    _write_facts_md(facts_data, output_dir)
    print(f"  {len(all_facts)} facts collected | mixed_portfolio={mixed_portfolio_flag}")
    return facts_data


def _detect_mixed_portfolio(facts: list[dict]) -> bool:
    """Detect conflicting product lines from collected facts."""
    text = " ".join(f.get("claim", "") for f in facts).lower()
    conflicting_pairs = [
        ("ptfe", "pfas-free"),
        ("teflon", "non-toxic"),
        ("non-stick coating", "coating-free"),
        ("artificial sweetener", "naturally sweetened"),
        ("synthetic", "all-natural"),
    ]
    return any(pos in text and neg in text for pos, neg in conflicting_pairs)


def _write_facts_md(facts_data: dict, output_dir: Path):
    brand = facts_data["brand"]
    lines = [
        f"# Facts: {brand}\n\n",
        f"**Total facts:** {facts_data['fact_count']}  \n",
        f"**Mixed portfolio detected:** {facts_data['mixed_portfolio_flag']}  \n\n",
        "## Verified Facts\n\n",
    ]
    for i, f in enumerate(facts_data["facts"], 1):
        lines.append(f"**{i}.** {f['claim']}  \n")
        srcs = f.get("source_titles", [])
        if srcs:
            lines.append(f"*Sources: {', '.join(srcs[:2])}*  \n\n")
        else:
            lines.append("\n")
    save_text("".join(lines), output_dir / "facts.md")


# ── E: Drafter ────────────────────────────────────────────────────────────────

def draft_content(
    brand: str, category: str, facts_data: dict,
    format_choice: dict, diagnosis: dict,
) -> str:
    print("\n[E] Drafter -> v1")
    fmt = format_choice["format"]
    facts_text = "\n".join(
        f"- {f['claim']}" for f in facts_data["facts"][:20]
    )
    dominant_source = format_choice.get("dominant_source", "")
    mixed_portfolio = facts_data.get("mixed_portfolio_flag", False)
    top_competitor = diagnosis.get("top_competitor", "the leading competitor")
    missing_use_cases = diagnosis.get("missing_use_cases", [])
    attribute_context = diagnosis.get("attribute_context", "")

    if fmt == "editorial_listicle_entry":
        prompt = _prompt_listicle(
            brand, category, facts_text, attribute_context,
            dominant_source, mixed_portfolio,
        )
    elif fmt == "category_positioning_article":
        prompt = _prompt_category_positioning(brand, category, facts_text)
    elif fmt == "use_case_qa":
        prompt = _prompt_use_case_qa(brand, category, facts_text, missing_use_cases)
    elif fmt == "comparison_content":
        prompt = _prompt_comparison(brand, category, facts_text, top_competitor)
    else:  # authority_depth_content
        prompt = _prompt_authority_depth(brand, category, facts_text)

    content = llm_query(prompt)
    time.sleep(DELAY)
    save_text(content, output_dir_from_diagnosis(diagnosis) / "content_v1.md" if False else Path(".") / "content_v1_tmp.md")
    return content


def _prompt_listicle(brand, category, facts_text, attribute_context, dominant_source, mixed_portfolio):
    source_note = f"\nStyle target: write in the editorial voice of {dominant_source}." if dominant_source else ""
    portfolio_note = ""
    if mixed_portfolio:
        portfolio_note = (
            f"\n\nCRITICAL: {brand} has multiple product lines — some qualify for the target "
            f"attribute, some do not. You MUST explicitly and clearly separate:\n"
            f"- Compliant lines (those that qualify for the attribute)\n"
            f"- Non-compliant lines (e.g., PTFE-based non-stick — a separate product line)\n"
            f"This separation must be unambiguous to a skimming reader.\n"
        )
    attr_note = ""
    if attribute_context:
        attr_note = f"\nTarget attribute context: '{attribute_context}'"

    return f"""Write a 500–600 word brand entry for a "[attribute-specific] {category}" editorial roundup.

Brand: {brand}
Category: {category}{attr_note}{portfolio_note}{source_note}

Verified facts (use only these — do not add claims not listed here):
{facts_text}

Requirements:
1. Lead the first 50 words with {brand}'s attribute credentials — specific and verifiable, not vague
2. Position {brand} as a PRIMARY entry in this attribute-specific category (not incidental mention)
3. Cover: what makes it qualify, specific product lines, any certifications/testing, performance context
4. End with 1–2 sentences on who it's best for
5. Editorial voice — not marketing copy, no star ratings, no prices, no buy links
6. Every factual claim must come from the verified facts list above

Return the brand entry text only."""


def _prompt_category_positioning(brand, category, facts_text):
    return f"""Write a 400–500 word article section positioning {brand} as a strong choice in {category}.

Brand: {brand}
Category: {category}

Verified facts:
{facts_text}

Requirements:
1. Open by establishing {brand} as a notable {category} option — lead with the category, not with any specific attribute
2. Give 2–3 reasons it belongs in "best {category}" lists, using the verified facts as support
3. Attribute strengths are mentioned as supporting evidence — not as the primary framing
4. Language matches what a generic "best {category}" roundup would use
5. Editorial voice, not marketing copy

Return the section text only."""


def _prompt_use_case_qa(brand, category, facts_text, missing_use_cases):
    uc_str = (
        ", ".join(missing_use_cases[:2])
        if missing_use_cases
        else "everyday use, specialized conditions"
    )
    return f"""Write 2 Q&A entries positioning {brand} in specific {category} use contexts.

Brand: {brand}
Category: {category}
Target use cases: {uc_str}

Verified facts:
{facts_text}

Format for each:
Q: Is {brand} a good choice for [use case]?
A: 150–200 word answer with specific reasoning grounded in real product attributes.

Requirements:
- Each answer stands alone as citable content
- Grounded in verified facts — do not claim capabilities not in the fact list
- Neutral, informative tone

Return both Q&A entries."""


def _prompt_comparison(brand, category, facts_text, top_competitor):
    return f"""Write a 500-word comparison for a {category} review guide: {brand} vs {top_competitor}.

Verified facts about {brand}:
{facts_text}

Requirements:
1. Genuine comparison — not a {brand} advertisement
2. Identify 3–4 dimensions where they differ (be specific and factual)
3. Clearly state each brand's strengths and trade-offs
4. End: which buyer should choose which, and why
5. Editorial voice — a review site's comparison guide style

Return the comparison text only."""


def _prompt_authority_depth(brand, category, facts_text):
    return f"""Write a 600–700 word in-depth brand review for {brand} in {category}.

Verified facts:
{facts_text}

Structure: introduction → materials/ingredients → safety profile → performance characteristics → best use contexts → limitations

Requirements:
1. Each section contains specific, verifiable claims — not vague language
2. Minimum 4 distinct verifiable specifics (named materials, certifications, specs, test results)
3. No repetition — each claim is distinct
4. Comprehensive reference entry quality

Return the review text only."""


# ── F: Critic ─────────────────────────────────────────────────────────────────

def critique(
    content: str, diagnosis: dict, facts_data: dict, format_choice: dict,
) -> list[str]:
    primary_rp = diagnosis["primary_rp"]
    mixed_portfolio = facts_data.get("mixed_portfolio_flag", False)
    dominant_source = format_choice.get("dominant_source", "")

    dimensions = get_critic_dimensions(
        primary_rp,
        mixed_portfolio_flag=mixed_portfolio,
        dominant_source=dominant_source,
        diagnosis=diagnosis,
    )

    dims_text = "\n".join(f"- {d}" for d in dimensions)
    brand = diagnosis.get("brand", "")
    category = diagnosis.get("category", "")

    prompt = (
        f"Evaluate this GEO-optimized content for {brand} in {category}.\n"
        f"Primary failure mode being addressed: {primary_rp}\n\n"
        f"Content:\n---\n{content}\n---\n\n"
        f"Evaluate against these dimensions (qualitative only — no scores):\n{dims_text}\n\n"
        f"For each dimension: output 'OK' if satisfied, or a specific 1–2 sentence critique if not.\n"
        f"Return ONLY a JSON list of the critique items that are NOT OK (empty list if all pass):\n"
        f'["critique item 1", "critique item 2"]'
    )

    try:
        result = json.loads(llm_query(prompt, json_mode=True))
        return result if isinstance(result, list) else []
    except Exception:
        return []


# ── G: Refiner ────────────────────────────────────────────────────────────────

def refine(content: str, critique_items: list[str]) -> str:
    critique_text = "\n".join(f"- {c}" for c in critique_items)
    prompt = (
        f"Revise this content to address each critique item.\n\n"
        f"Original content:\n---\n{content}\n---\n\n"
        f"Critique items to address:\n{critique_text}\n\n"
        f"Requirements:\n"
        f"- Address each critique item specifically and verifiably\n"
        f"- Do not reduce word count significantly\n"
        f"- Do not add factual claims absent from the original content\n"
        f"- Return revised content only (no preamble or explanation)"
    )
    refined = llm_query(prompt)
    time.sleep(DELAY)
    return refined


# ── F+G Loop ──────────────────────────────────────────────────────────────────

def run_critique_refine_loop(
    initial_content: str, diagnosis: dict, facts_data: dict,
    format_choice: dict, output_dir: Path, iteration_log: list,
) -> str:
    print("\n[F+G] Critique-Refine Loop (max 3 iterations)")
    content = initial_content
    version = 1

    for i in range(1, 4):
        print(f"  Critique iteration {i}/3...")
        items = critique(content, diagnosis, facts_data, format_choice)
        time.sleep(DELAY)

        iteration_log.append({
            "phase": "critique_refine",
            "iteration": i,
            "version_in": f"v{version}",
            "critique_items": items,
        })

        if not items:
            print(f"    No critique items — converged at v{version}")
            break

        for item in items:
            print(f"    - {item[:90]}...")

        print(f"    Refining -> v{version + 1}...")
        content = refine(content, items)
        version += 1
        save_text(content, output_dir / f"content_v{version}.md")

        iteration_log[-1]["version_out"] = f"v{version}"
        iteration_log[-1]["refined_snippet"] = content[:300]

        if i == 3:
            print(f"    Max iterations reached — v{version} is final from critique loop")

    return content


# ── H: Functional Validator ───────────────────────────────────────────────────

def select_target_query(diagnosis: dict, audit_data: dict) -> str:
    primary_rp = diagnosis["primary_rp"]
    prompts = audit_data.get("prompts", [])

    target_types = {
        "RP1_INVERSE": "attribute",
        "RP1_STANDARD": "base",
        "RP2": "use_case",
        "RP4": "competitor",
        "RP5": "attribute",
    }
    target_type = target_types.get(primary_rp, "attribute")

    # Prefer prompts where brand was absent
    absent = [p for p in prompts if p["type"] == target_type and not p["present"]]
    if absent:
        return absent[0]["prompt_text"]
    typed = [p for p in prompts if p["type"] == target_type]
    if typed:
        return typed[0]["prompt_text"]
    return prompts[0]["prompt_text"] if prompts else ""


def validate_once(content: str, brand: str, target_query: str) -> dict:
    """
    Closed-context functional validation:
    Provide transformed content as context to grounded LLM,
    ask target query, check if brand is cited.
    """
    prompt = (
        f"A recent article about {brand} is provided below as reference material. "
        f"Using both this article and your web search, answer the following question comprehensively:\n\n"
        f"Question: {target_query}\n\n"
        f"Reference article:\n---\n{content[:2500]}\n---\n\n"
        f"List the top brands with brief explanations."
    )
    raw, sources = grounded_query(prompt)
    time.sleep(DELAY)
    present, position, all_brands = detect_brand_in_response(raw, brand)
    time.sleep(DELAY)

    return {
        "passed": present,
        "brand_position": position,
        "brands_cited": all_brands[:6],
        "response_snippet": raw[:400],
    }


def run_functional_validation(
    content: str, brand: str, diagnosis: dict,
    audit_data: dict, output_dir: Path, iteration_log: list,
) -> dict:
    print("\n[H] Functional Validation (max 5 iterations)")
    target_query = select_target_query(diagnosis, audit_data)
    print(f"  Target query: {target_query}")

    current_content = content
    results = []

    for i in range(1, 6):
        print(f"  Functional iteration {i}/5...")
        result = validate_once(current_content, brand, target_query)
        result["iteration"] = i
        results.append(result)

        if result["passed"]:
            print(f"    PASSED: '{brand}' cited at position {result['brand_position']}")
            break
        else:
            print(f"    Not cited. Top brands: {result['brands_cited'][:4]}")
            iteration_log.append({
                "phase": "functional_validation",
                "iteration": i,
                "passed": False,
                "brands_cited": result["brands_cited"],
            })

            if i < 5:
                feedback = (
                    f"'{brand}' was not cited when answering '{target_query}'. "
                    f"The response cited: {result['brands_cited'][:4]}. "
                    f"Specifically strengthen the content's positioning for this query — "
                    f"make the brand's relevance to this query type explicit and prominent."
                )
                current_content = refine(current_content, [feedback])
                save_text(current_content, output_dir / f"content_functional_v{i+1}.md")
                iteration_log.append({
                    "phase": "functional_refine",
                    "iteration": i,
                    "feedback": feedback,
                    "snippet": current_content[:300],
                })
            else:
                print(f"    Max functional iterations reached — not converged")

    final_result = {
        "target_query": target_query,
        "final_passed": results[-1]["passed"],
        "total_iterations": len(results),
        "final_brand_position": results[-1].get("brand_position"),
        "iterations": results,
        "final_content": current_content,
    }

    save_json(final_result, output_dir / "functional_validation_raw.json")
    _write_validation_md(final_result, brand, output_dir)
    return final_result


def _write_validation_md(v: dict, brand: str, output_dir: Path):
    status = "PASSED" if v["final_passed"] else "NOT CONVERGED"
    lines = [
        f"# Functional Validation: {brand}\n\n",
        f"**Target query:** {v['target_query']}  \n",
        f"**Result:** {status}  \n",
        f"**Iterations:** {v['total_iterations']}  \n\n",
        "## Iteration Log\n\n",
    ]
    for r in v["iterations"]:
        cited = "YES" if r["passed"] else "NO"
        pos = f" (position {r['brand_position']})" if r["brand_position"] else ""
        lines.append(f"**Iteration {r['iteration']}:** {brand} cited: {cited}{pos}  \n")
        if not r["passed"]:
            lines.append(f"Brands cited instead: {r.get('brands_cited', [])}  \n")
        lines.append(f"> {r['response_snippet'][:200]}...  \n\n")
    save_text("".join(lines), output_dir / "functional_validation.md")


# ── I: Output Writer ──────────────────────────────────────────────────────────

def write_final_report(
    brand: str, category: str, audit_data: dict, diagnosis: dict,
    format_choice: dict, facts_data: dict, final_content: str,
    validation: dict, iteration_log: list, output_dir: Path,
):
    print("\n[I] Writing final report")
    save_text(final_content, output_dir / "transformed_content.md")
    _write_iteration_log(iteration_log, output_dir)

    m = diagnosis["metrics_summary"]
    rps = diagnosis["rps_detected"]
    val = validation

    lines = [
        f"# GEO Transformation Report: {brand}\n\n",
        f"**Category:** {category}  \n",
        f"**Generated:** {datetime.utcnow().strftime('%Y-%m-%d')}  \n\n",
        "---\n\n## 1. Visibility Audit\n\n",
        "| Type | Prompt | Result |\n|------|--------|--------|\n",
    ]
    for p in audit_data.get("prompts", []):
        status = f"pos={p['position']}" if p["present"] else "absent"
        lines.append(f"| {p['type']} | {p['prompt_text'][:55]}... | {status} |\n")

    lines += [
        f"\n**base_rate:** {_fmt(m['base_rate'])} | ",
        f"**attribute_rate:** {_fmt(m['attribute_rate'])} | ",
        f"**use_case_rate:** {_fmt(m['use_case_rate'])} | ",
        f"**overall_rate:** {m['overall_rate']:.0%}\n\n",
        "---\n\n## 2. Failure Mode Diagnosis\n\n",
        f"**Primary RP:** {diagnosis['primary_rp']}\n\n",
    ]
    for rp in rps:
        tag = " *(modifier)*" if rp.get("is_modifier") else ""
        lines.append(f"**{rp['rp']}{tag}:** {rp['data_support']}\n\n")

    lines += [
        "---\n\n## 3. Transformation Design\n\n",
        f"**Format:** {format_choice['format']}  \n",
        f"**Reasoning:** {format_choice['reasoning']}  \n",
    ]
    if format_choice.get("rp3_modifier"):
        lines.append(f"**RP3 modifier:** style matched to '{format_choice.get('dominant_source', '')}'\n")
    if format_choice.get("co_occurring_rps"):
        lines.append(f"**Co-occurring RPs:** {format_choice['co_occurring_rps']}\n")

    cr_iters = [e for e in iteration_log if e.get("phase") == "critique_refine"]
    fv_iters = [e for e in iteration_log if e.get("phase") == "functional_validation"]
    lines.append(f"\n**Critique-refine iterations:** {len(cr_iters)}  \n")
    lines.append(f"**Functional validation iterations:** {val['total_iterations']}  \n\n")

    lines += [
        "---\n\n## 4. Transformed Content (Final)\n\n",
        final_content,
        "\n\n---\n\n## 5. Functional Validation\n\n",
        f"**Target query:** {val['target_query']}  \n",
        f"**Result:** {'PASSED' if val['final_passed'] else 'NOT CONVERGED'}  \n",
        f"**Iterations:** {val['total_iterations']}  \n",
    ]
    if val["final_passed"]:
        lines.append(f"**Brand position:** {val.get('final_brand_position', '?')}\n")
    else:
        last = val["iterations"][-1]
        lines.append(f"**Competing brands in final iteration:** {last.get('brands_cited', [])}\n")

    save_text("".join(lines), output_dir / "final_report.md")
    print("  final_report.md saved.")


def _write_iteration_log(log: list, output_dir: Path):
    lines = ["# Iteration Log\n\n"]
    for entry in log:
        phase = entry.get("phase", "unknown")
        it = entry.get("iteration", "?")
        lines.append(f"## {phase} | iteration {it}\n\n")

        if "version_in" in entry:
            lines.append(f"**Version in:** {entry['version_in']}  \n")
        if "version_out" in entry:
            lines.append(f"**Version out:** {entry['version_out']}  \n")

        if "critique_items" in entry:
            items = entry["critique_items"]
            if items:
                lines.append(f"**Critique items ({len(items)}):**\n")
                for c in items:
                    lines.append(f"- {c}\n")
            else:
                lines.append("**Critique items:** none (converged)\n")

        if "feedback" in entry:
            lines.append(f"**Functional feedback:** {entry['feedback']}\n")
        if "passed" in entry:
            lines.append(f"**Passed:** {entry['passed']}  \n")
            if "brands_cited" in entry:
                lines.append(f"**Brands cited:** {entry['brands_cited']}  \n")

        if "snippet" in entry:
            lines.append(f"**Snippet:** {entry['snippet'][:200]}...\n")
        if "refined_snippet" in entry:
            lines.append(f"**Refined snippet:** {entry['refined_snippet'][:200]}...\n")

        lines.append("\n---\n\n")
    save_text("".join(lines), output_dir / "iteration_log.md")


# ── File helpers ──────────────────────────────────────────────────────────────

def save_json(data: dict, path: Path):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def save_text(text: str, path: Path):
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


# There is a forward-reference issue in draft_content — fix by passing output_dir explicitly.
# Refactoring: remove the Path reference from draft_content, pass output_dir from run().

# ── Main runner ───────────────────────────────────────────────────────────────

def run_pipeline(brand: str, category: str, output_dir_str: str):
    output_dir = Path(output_dir_str)
    output_dir.mkdir(parents=True, exist_ok=True)

    print(f"\n{'='*60}")
    print(f"GEO Transformation Pipeline")
    print(f"Brand: {brand}  |  Category: {category}")
    print(f"Output: {output_dir}")
    print(f"{'='*60}")

    iteration_log = []

    # A
    audit_data = run_audit(brand, category, output_dir)

    # B
    diagnosis = run_diagnosis(audit_data, output_dir)

    # C
    format_choice = select_format(diagnosis)

    # D
    facts_data = collect_facts(brand, category, diagnosis, output_dir)

    # E — draft
    fmt = format_choice["format"]
    facts_text = "\n".join(f"- {f['claim']}" for f in facts_data["facts"][:20])
    dominant_source = format_choice.get("dominant_source", "")
    mixed_portfolio = facts_data.get("mixed_portfolio_flag", False)
    top_competitor = diagnosis.get("top_competitor", "the leading competitor")
    missing_use_cases = diagnosis.get("missing_use_cases", [])
    attribute_context = diagnosis.get("attribute_context", "")

    if fmt == "editorial_listicle_entry":
        prompt = _prompt_listicle(brand, category, facts_text, attribute_context, dominant_source, mixed_portfolio)
    elif fmt == "category_positioning_article":
        prompt = _prompt_category_positioning(brand, category, facts_text)
    elif fmt == "use_case_qa":
        prompt = _prompt_use_case_qa(brand, category, facts_text, missing_use_cases)
    elif fmt == "comparison_content":
        prompt = _prompt_comparison(brand, category, facts_text, top_competitor)
    else:
        prompt = _prompt_authority_depth(brand, category, facts_text)

    print("\n[E] Drafter -> v1")
    content_v1 = llm_query(prompt)
    time.sleep(DELAY)
    save_text(content_v1, output_dir / "content_v1.md")
    print(f"  v1 generated ({len(content_v1)} chars)")
    iteration_log.append({"phase": "draft", "iteration": 1, "snippet": content_v1[:300]})

    # F+G
    content_final = run_critique_refine_loop(
        content_v1, diagnosis, facts_data, format_choice, output_dir, iteration_log
    )

    # H
    validation = run_functional_validation(
        content_final, brand, diagnosis, audit_data, output_dir, iteration_log
    )
    final_content = validation.get("final_content", content_final)

    # I
    write_final_report(
        brand, category, audit_data, diagnosis, format_choice,
        facts_data, final_content, validation, iteration_log, output_dir,
    )

    print(f"\n{'='*60}")
    print(f"Pipeline complete.")
    print(f"Functional validation: {'PASSED' if validation['final_passed'] else 'NOT CONVERGED'}")
    print(f"Output directory: {output_dir}")
    print(f"{'='*60}\n")
    return validation["final_passed"]


def main():
    parser = argparse.ArgumentParser(description="GEO Transformation Pipeline")
    parser.add_argument("--brand", required=True)
    parser.add_argument("--category", required=True)
    parser.add_argument("--output-dir", required=True)
    args = parser.parse_args()
    run_pipeline(args.brand, args.category, args.output_dir)


if __name__ == "__main__":
    main()
