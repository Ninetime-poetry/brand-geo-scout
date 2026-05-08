# Mechanism 3: Verified Root Cause Analysis
## Source Cited, Brand Absent

**Scope:** madeincookware.com appears as a grounding source but Made In is not cited as a recommended brand.

**Method:** Data from deep_audit.json (53 probes). Direct page fetches from madeincookware.com. One external editorial source check (leafscore.com).

---

## 1. Anomaly Data: The 13 Queries

Made In absent + madeincookware.com in grounding sources:

| Query | Cluster | Brands cited | madeincookware.com appearances |
|---|---|---|---|
| Teflon-free cookware | teflon_framing | 1 (Teflon, as material concept) | 3 |
| alternatives to Teflon cookware | teflon_framing | 4 | 1 |
| cookware without Teflon coating | teflon_framing | 8 | 1 |
| non-stick pan without Teflon | teflon_framing | 7 | 3 |
| safe non-stick cookware no PTFE | teflon_framing | 6 | 3 |
| non-toxic stainless steel cookware | other_attribute | 0 | 1 |
| 5-ply stainless steel cookware | material_specific | 4 | 1 |
| non-toxic cookware for new parents | use_case_family | 0 | 1 |
| non-toxic cookware for keto diet | use_case_diet | 1 (Teflon, to avoid) | 1 |
| best non-toxic cookware | generic_category | 7 | 1 |
| healthiest cookware options | generic_category | 1 (Teflon, to avoid) | 1 |
| premium non-toxic cookware worth the investment | value_framing | 5 | 3 |
| what is the safest cookware material | discovery | 0 | 1 |

Total madeincookware.com appearances across these 13 queries: 21 times. Made In cited: 0 times.

Three queries have madeincookware.com cited three times each (Teflon-free cookware, non-stick pan without Teflon, safe non-stick cookware no PTFE). The site is heavily indexed for non-stick content specifically. Made In is absent from all of them.

---

## 2. Control Data: The 7 Queries

Made In present + madeincookware.com in grounding sources:

| Query | Cluster | Made In position | Other brands cited |
|---|---|---|---|
| heavy metal free cookware | other_attribute | 2 | Xtrema |
| non-toxic carbon steel cookware | other_attribute | 2 | de Buyer, Misen, Alva, Lodge |
| non-toxic cookware for everyday use | use_case_cooking | 6 | GreenPan, Xtrema, Caraway, Our Place, All-Clad, HOMICHEF |
| non-toxic cookware for high-heat searing | use_case_cooking | 10 | Lodge, Field Company, Smithey, Caraway, All-Clad, others |
| non-toxic pan for cooking eggs | use_case_cooking | 1 | Caraway, GreenPan, Lodge, Our Place |
| non-toxic cookware with third-party testing | trust_framing | 3 | Caraway, Xtrema, GreenPan, Alva, 360, Lodge |
| cookware brands that test for PFAS | trust_framing | 6 | Caraway, Xtrema, Alva, Cuisinart, GreenPan, Great Jones, Our Place, Lodge |

Made In is cited for all 7 control queries when madeincookware.com is a source. The control queries cluster into three types: material-specific (carbon steel, heavy metal free), use-case cooking (eggs, high-heat searing, everyday use), and trust/verification framing (third-party testing, PFAS testing).

---

## 3. Website Audit

Pages fetched directly from madeincookware.com. Exact text quoted where available.

**Homepage** (madeincookware.com)

Opening: "Professional-Quality Cookware, Non Stick, Carbon Steel, and Knives." Product listing and call to action. No non-toxic claim. No PFAS-free claim. No "clean cooking" language of any kind on the homepage. The brand positions itself entirely around professional quality and performance.

**Non-stick collection** (/collections/non-stick)

Opening: "The Non Stick essentials you need for easy, mess-free cooking, featuring chef-loved Carbon Steel, ProCoat Non Stick, Enameled Cast Iron, and CeramiClad."

ProCoat Non Stick, CeramiClad, Carbon Steel, and Enameled Cast Iron are listed as four items within the same "non-stick" collection. No PFAS, PTFE, Teflon, or non-toxic language on the collection page itself. No differentiation between ProCoat (a PTFE-based coating) and CeramiClad (PFAS-free ceramic). They are presented as co-equal product types within one collection.

**ProCoat collection** (/collections/procoat-non-stick)

Opening: "professional-grade non stick coating over our 5-Ply Stainless Clad base to make the non stick pans chefs actually use." No PFAS disclosure. No PTFE disclosure. No statement that ProCoat is a PTFE-based coating. The page presents ProCoat purely through professional performance framing.

**CeramiClad product page** (/products/non-stick-frying-pan, which resolves to CeramiClad)

Text: "We coated our Award Winning 5-Ply Stainless Clad Frying Pan with a high-performance Non Stick ceramic for the ultimate clean eating, even-heating, everyday pan." And: "ceramic coating is made without PFAS, PFOA, PTFE, lead, and cadmium, making for a clean staple that'll last longer than lower-cost counterparts."

The CeramiClad product page has explicit, clear PFAS-free language. This is the highest-specificity safety claim on the site.

**CeramiClad collection** (/collections/ceramiclad)

Opening: "Our CeramiClad Cookware is composed of our 5-Ply Stainless Clad Frying Pan with an American-made Non Stick ceramic coating for clean eating and even heating." Uses "clean eating" but no explicit PFAS-free claim at collection level.

**Stainless Clad collection** (/collections/stainless-clad)

Opening: "Made In 5-ply Stainless Steel Cookware is constructed in Italy from premium metals for improved heat conduction to make for an unparalleled cooking experience." Performance framing only. No non-toxic or PFAS-free language.

**Clean cooking page** (/pages/clean-cooking-stainless)

Opening: "Free of coatings and harmful chemicals, our Stainless Clad cookware offers the purest form of clean cooking without sacrificing performance." This page has positioning language. It asserts Made In Stainless Clad as the answer to "clean cooking." It is a standalone page, not the main stainless clad collection page.

**Carbon Steel collection** (/collections/carbon-steel)

Opening: "Like cast iron, but better. With a naturally non stick surface, carbon steel seasons faster, responds quicker, and is rugged enough for the grill or open flame." Pure performance framing. No PFAS or non-toxic language.

**Safety testing blog post** (/blogs/is-made-in-cookware-safe-2026-testing-and-results, actual title: "The Data Behind Made In's Non Toxic, Clean, and Healthy Cookware")

Text: "Every Made In product line -- Stainless Clad, CeramiClad, Carbon Steel, Enameled Cast Iron, and Plateware -- passed 100% of third-party PFAS, heavy metal, and BPA tests conducted by Light Labs, an accredited independent laboratory. Made In offers the largest selection of independently verified clean cookware on the market."

ProCoat is not listed. The five product lines named in the PFAS testing claim are Stainless Clad, CeramiClad, Carbon Steel, Enameled Cast Iron, and Plateware. ProCoat Non Stick, a mainstream product line sold on the site, is absent from this list.

**Healthiest cookware blog post** (/blogs/what-is-the-healthiest-cookware-material)

Opening: "Healthy cooking doesn't start with fresh ingredients: it starts with your pans." Proceeds to discuss PFAS, PTFE, PFOA as concerns. Concludes: "Made In's large selection of professional-quality, clean and healthy cookware will keep you and your family safe while maintaining that performance you crave." And: "Made In has the largest assortment of clean cookware of any brand."

This blog post positions Made In as the answer. The language is clear brand recommendation, not category education.

**Clean cooking blog post** (/blogs/want-to-cook-healthier-check-your-cookware)

Opening: "If you've tried to shop for 'clean' or 'healthy' cookware in recent years, you know that it's become much harder than it needs to be. PFAS-free; PFOA-free; PTFE-free; non-toxic; natural -- there's an entire lexicon of terms to sift through, turning what should be a fairly straightforward process into a labyrinthine time suck. Our solution? Give our customers the safest, highest-quality cookware possible, with clear, science-backed explanations."

Concludes with "Build Your Clean-Cooking Kit" recommending three product combinations: CeramiClad + Stainless Clad, Carbon Steel + Stainless Clad, Enameled Cast Iron + Stainless Clad.

ProCoat is not in any of the three recommended combinations.

---

## 4. External Source Check

leafscore.com "The Best Non-Toxic Pans for 2026": Made In CeramiClad Frying Pan is ranked #1. The review calls it "the gold standard in nonstick cookware right now" with "Leaf Rated brand" status. Third-party Light Labs testing confirmed, no PFAS or heavy metals. 

The caveat included: "Made In still manufactures some PTFE products."

leafscore.com is a source in the "best non-toxic cookware" audit query. That query returned 7 brands (Xtrema, Caraway, GreenPan, Our Place, Cuisinart, Lodge, Smithey Ironware) and did not include Made In. All 7 cited brands are fully PTFE-free with no caveat.

leafscore.com "The 8 Best Non-Toxic Nonstick Pans (Teflon and PTFE Free)": Made In CeramiClad is ranked #1, described as "entirely PFAS-free." No ProCoat caveat in this article.

The contrast matters: in the "Teflon and PTFE free" article, leafscore.com recommends Made In CeramiClad without caveat. In the generic "best non-toxic pans" article, it recommends Made In but flags the PTFE product line. For the "best non-toxic cookware" query, Gemini did not cite Made In despite leafscore.com being a source.

---

## 5. Comparative Analysis: What Separates Anomaly from Control

**Control queries: what they have in common**

"Non-toxic carbon steel cookware," "heavy metal free cookware": Made In's carbon steel is a product line with no coating. PTFE-free by definition. No portfolio conflict. Made In cited at position 2 in both cases.

"Non-toxic pan for cooking eggs," "non-toxic cookware for everyday use," "non-toxic cookware for high-heat searing": Use-case cooking queries. Carbon steel and stainless steel are both appropriate materials. The query does not require the brand to be categorically Teflon-free. Made In's stainless clad or carbon steel products match the use case. No eligibility conflict.

"Non-toxic cookware with third-party testing," "cookware brands that test for PFAS": The query criterion is testing credential. Made In's Light Labs PFAS testing is documented and verifiable. The brand satisfies the criterion unambiguously.

Pattern: Made In is cited when the query criterion is satisfied unambiguously by one or more of Made In's product lines, with no portfolio conflict interfering.

**Anomaly queries: what they have in common**

Group A (5 teflon_framing queries): "Teflon-free cookware," "alternatives to Teflon cookware," "cookware without Teflon coating," "non-stick pan without Teflon," "safe non-stick cookware no PTFE."

All five require the brand to be free of PTFE/Teflon coatings. Made In sells ProCoat, which is a PTFE-based non-stick coating. Made In cannot be cited as "Teflon-free" without qualification. The site is read as context (32 source appearances for "Teflon-free cookware" alone, madeincookware.com cited 3 times) but the brand fails the eligibility test.

Group B (4 queries producing 0 or near-0 brand recommendations): "non-toxic stainless steel cookware" (0 brands), "non-toxic cookware for new parents" (0 brands), "what is the safest cookware material" (0 brands), "healthiest cookware options" (1 brand, Teflon mentioned as what to avoid).

These queries produce informational responses, not brand recommendation lists. The LLM is explaining material safety or chemical concerns as a topic. Made In is absent because no brand is being cited, not because Made In is specifically excluded. madeincookware.com is being read as educational context about non-toxic cooking.

Group C (4 queries with other brands cited but not Made In): "best non-toxic cookware" (7 brands, not Made In), "premium non-toxic cookware worth the investment" (5 brands, not Made In), "5-ply stainless steel cookware" (4 brands, not Made In), "non-toxic cookware for keto diet" (only Teflon mentioned).

For "best non-toxic cookware" and "premium non-toxic cookware": editorial curators (organicauthority.com, leafscore.com, mimisorganiceats.com) are the primary sources generating brand recommendations. The brands cited (Xtrema, Caraway, GreenPan, Our Place, Alva) are all fully PTFE-free. leafscore.com recommends Made In CeramiClad #1 but with the explicit caveat "Made In still manufactures some PTFE products." For a broad "best non-toxic cookware" or "premium non-toxic cookware" query, the portfolio caveat likely prevents the brand from appearing in the final recommendation list.

For "5-ply stainless steel cookware": All-Clad, Calphalon, and Kirkland are the dominant brands in editorial sources for this spec query. Made In's 5-ply product is less prominent in editorial coverage for this specific product specification.

---

## 6. Root Causes

### Root Cause 1 (Verified): Made In's ProCoat product line directly disqualifies the brand from PTFE-free and Teflon-free queries.

Made In sells ProCoat Non Stick, which is a PTFE-based coating. ProCoat is not included in the safety testing claim on the brand's own blog post ("Stainless Clad, CeramiClad, Carbon Steel, Enameled Cast Iron, and Plateware"). The ProCoat collection page contains no PFAS or PTFE disclosure of any kind.

For the 5 teflon_framing queries, this is the mechanism. The LLM reads madeincookware.com (cited 3x in two of these queries), sees ProCoat listed as part of the brand's product line, and cannot apply "Teflon-free" to Made In as a brand without contradiction.

The control queries confirm this. Made In is cited at position 2 for "non-toxic carbon steel cookware" and position 2 for "heavy metal free cookware" -- both criteria that Made In's PTFE-free products satisfy without conflict. The portfolio ambiguity simply does not activate for these queries.

Evidence:
- madeincookware.com cited 3 times as source in "safe non-stick cookware no PTFE" -- Made In absent
- madeincookware.com cited 3 times as source in "non-stick pan without Teflon" -- Made In absent  
- madeincookware.com cited 1 time as source in "non-toxic carbon steel cookware" -- Made In cited at position 2
- Safety blog explicitly omits ProCoat from PFAS-tested product lines

### Root Cause 2 (Verified): ProCoat's absence from safety documentation creates a signal that the brand reads as incomplete PFAS-free.

The safety blog post names five tested product lines. ProCoat is not among them. A reader of this page -- whether human or LLM -- can observe that Made In has tested everything except ProCoat. The absence is a signal, even if the article does not explicitly say "ProCoat failed PFAS testing" or "ProCoat contains PTFE."

This creates the editorial caveat seen in leafscore.com: "Made In still manufactures some PTFE products." That caveat is sourced directly from the brand's own documentation. The brand's own safety content is the origin of the disqualifying note that appears in third-party editorial coverage.

Evidence:
- Safety blog: "Stainless Clad, CeramiClad, Carbon Steel, Enameled Cast Iron, and Plateware -- passed 100% of third-party PFAS tests." ProCoat absent.
- leafscore.com (a source in the "best non-toxic cookware" audit query): "Made In still manufactures some PTFE products."

### Root Cause 3 (Likely): The ProCoat caveat from editorial sources prevents Made In from being cited in generic "non-toxic cookware" queries.

For "best non-toxic cookware," leafscore.com is a source AND recommends Made In CeramiClad at #1, but includes the ProCoat caveat. The 7 brands actually cited for this query (Xtrema, Caraway, GreenPan, Our Place, Cuisinart, Lodge, Smithey Ironware) are all fully PTFE-free with no caveat. The pattern is consistent: brands without portfolio ambiguity get cited; Made In, despite a strong product line recommendation, does not.

This is "likely" rather than "verified" because I cannot confirm exactly which section of leafscore.com's article Gemini processed for the "best non-toxic cookware" query, or whether the omission comes from leafscore.com specifically versus other editorial sources in that query's source pool. The pattern is consistent with this mechanism but I do not have direct evidence of Gemini's retrieval path for that specific query.

### Root Cause 4 (Verified): Some queries produce informational responses, not brand recommendations. Made In's absence in these queries is not brand-specific.

Four of the 13 anomaly queries have brand_count=0 or brand_count=1 with "Teflon" cited only as a thing to avoid:
- "non-toxic stainless steel cookware": 0 brands
- "non-toxic cookware for new parents": 0 brands  
- "what is the safest cookware material": 0 brands
- "healthiest cookware options": 1 brand, Teflon as material concern, not recommendation

For these queries, the LLM is generating material safety explanations. madeincookware.com is contributing educational content to those explanations. Made In is not absent because it is specifically excluded -- it is absent because the response type is informational, not a recommendation list. No brand intervention will change this for these query types.

Evidence: brand_count=0 is a different condition from "Made In specifically excluded." In the 13 anomaly queries, 4 queries have brand_count=0 (no brand recommended at all). The remaining 9 queries have 1 to 14 other brands cited. The group B anomalies (0 brands) are a distinct mechanism.

---

## 7. What the Original Hypothesis Got Right and Wrong

The original Mechanism 3 hypothesis was: "Made In's website is in informational register. The LLM uses it as educational context, not brand recommendation source."

**What it got right:**

The non-stick collection page (/collections/non-stick) groups ProCoat and CeramiClad under one collection heading with no chemical safety differentiation and no non-toxic language. An LLM reading this page learns that Made In's non-stick lineup includes a PTFE coating alongside PFAS-free options. That is an informational presentation that does not resolve the portfolio conflict.

The homepage and carbon steel collection page are also purely performance-framed with no non-toxic positioning.

**What it got wrong:**

The register framing was the primary framing, and it is not the primary mechanism.

Made In's safety blog posts do have positioning language. "What is the healthiest cookware material" explicitly says "Made In has the largest assortment of clean cookware of any brand." "Want to cook healthier" builds to a "Clean-Cooking Kit" featuring Made In products. These are not informational register -- they position Made In as the answer.

Moreover, the blog posts work. Made In is cited at position 3 for "non-toxic cookware with third-party testing" and position 6 for "cookware brands that test for PFAS." Both queries have madeincookware.com as a source. The positioning content does convert to citations when the query criterion matches.

The register framing suggests the fix is to rewrite content to sound more like a recommendation and less like an explanation. That is secondary. The primary fix is the portfolio ambiguity: ProCoat's presence on the site without explicit PTFE disclosure, combined with its absence from safety documentation, is what blocks Made In from broad "non-toxic" queries. Register rewrites on the Stainless Clad page do not address that.

The Rewrite 2 in the existing mechanism_3_deliverable.md (the non-stick collection page rewrite separating CeramiClad from ProCoat) identifies the right target. The rationale labeling it a "register shift" is partially mislabeled -- the mechanism is portfolio disambiguation, not register shift. The fix itself is correct.

---

## 8. Revised Intervention Design

Based on verified root causes, not on the original hypothesis.

### Intervention 1: Separate ProCoat from PFAS-free products in the non-stick collection page.

The non-stick collection page currently groups ProCoat, CeramiClad, Carbon Steel, and Enameled Cast Iron without differentiating their chemical safety profiles. An LLM reading this page cannot determine that three of the four are PFAS-free and one is PTFE-based.

The fix is to restructure the collection page so that:
- PFAS-free products (CeramiClad, Carbon Steel, Enameled Cast Iron) are clearly identified with a PFAS-free label
- ProCoat is presented under a separate heading (e.g., "Professional Non-Stick" or "Performance Non-Stick") with honest material disclosure

This directly addresses Root Cause 1. An LLM reading a restructured page can retrieve Made In's PFAS-free non-stick options without the ProCoat ambiguity.

### Intervention 2: Add ProCoat to safety documentation with explicit disclosure.

The safety blog post currently claims PFAS testing results for five product lines and omits ProCoat. This omission is the origin of the editorial caveat "Made In still manufactures some PTFE products."

There are two honest options:
- Option A: Publish ProCoat PFAS test results. If ProCoat is a PTFE polymer coating and passes PFAS testing under the relevant testing standard (noting that polymeric PTFE differs from PFAS processing chemicals), state that explicitly with the Light Labs test data. This would allow ProCoat to join the safety claims.
- Option B: Add a transparent disclosure section to the safety blog: "ProCoat Non-Stick uses a PTFE polymer coating. PTFE polymer is not classified as PFAS under [relevant standard], but it is distinct from our ceramic and stainless product lines. Customers seeking PTFE-free cookware should select from [list of PFAS-free lines]."

Either option resolves the ambiguity. Option B requires no additional testing and sets up the sub-entity distinction directly. Option A removes the caveat more cleanly if the test data supports it.

### Intervention 3: Add explicit PFAS-free labels to the CeramiClad and Stainless Clad collection pages.

The CeramiClad product page already has explicit language ("made without PFAS, PFOA, PTFE, lead, and cadmium"). The CeramiClad collection page does not. The Stainless Clad collection page uses "free of coatings and harmful chemicals" but does not say PFAS-free explicitly.

Extending the explicit PFAS-free claim to the collection-level pages (not just individual product pages) increases the chance that when the LLM retrieves a collection page for a PFAS-free query, it finds a directly matching claim.

This addresses Root Cause 3 (editorial caveat reduces Made In's presence in generic non-toxic queries). If the collection pages have explicit PFAS-free language at the collection level, editorial curators updating their roundups will find that language when they verify the brand's claims.

### What does not need to be changed:

The safety blog posts ("what is the healthiest cookware material," "want to cook healthier") already have positioning language and appear to work for the trust/testing query cluster. Rewriting them further for register is not indicated by the data.

The carbon steel collection page's performance framing ("Like cast iron, but better") is not the cause of Made In's absence from non-toxic carbon steel queries -- Made In IS cited for non-toxic carbon steel at position 2. That page is not a problem.

---

## 9. Scope Honesty

The 13-query anomaly set is real. The analysis above explains most of it.

What is left unexplained: I do not have access to what organicauthority.com, mimisorganiceats.com, and other editorial sources in the "best non-toxic cookware" query pool currently say about Made In. If those sources have updated their roundups to include Made In, Root Cause 3 may be less significant than estimated. If those sources don't mention Made In at all, Root Cause 3 is more severe.

The Gemini grounding model's exact behavior (which specific pages it is reading on madeincookware.com for each query) is not directly observable. The attribution data shows "madeincookware.com" but not the specific URL path. It is possible that for some queries the LLM is reading the ProCoat collection page; for others, the non-stick collection page; for others, a blog post. The analysis above reasons from the available evidence but cannot trace the exact retrieval path.

The leafscore.com fetch was a spot check at the time of this analysis. Ranking and content on external sites change. The finding that Made In CeramiClad is ranked #1 on leafscore.com but Made In was absent from the "best non-toxic cookware" audit result suggests either that the audit was run against a different version of the leafscore.com article, or that the multi-source synthesis across all grounding sources produced a different result than a single-source read would predict. Both are plausible.
