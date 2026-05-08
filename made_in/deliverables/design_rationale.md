# Design Rationale: Deliverable Form Selection

**Three mechanisms. Three different root problems. Three different intervention forms.**

---

## Mechanism 1: Chemical Label Exclusion

### Root problem (precise)

The LLM applies an eligibility test when generating brand recommendation lists for PTFE-free or PFAS-label queries. The test is binary: does this brand qualify as PTFE-free? For Made In, the answer is "partially" because the brand sells both PTFE-free (CeramiClad, Stainless Clad, Carbon Steel) and PTFE-based (ProCoat) products. Partial qualification is resolved as non-qualification. This is not a content volume problem. More content asserting "Made In is PFAS-free" without addressing the portfolio contradiction does not change the eligibility test outcome.

### Form chosen: Sub-entity architecture specification with canonical citable text

The intervention needs to operate at the entity level, not the content level. The fix is to define a named sub-entity (Made In PFAS-Free Lines) that IS unambiguously PTFE-free, with:
- A name that can be used consistently across sources
- A bounded product scope (four specific lines in, ProCoat explicitly out)
- Verifiable properties tied to a named testing lab
- Ready-to-cite canonical statements for third-party editorial use

Once this sub-entity exists and is consistently named across third-party sources, the LLM can retrieve "Made In PFAS-Free Lines" on PFAS-label queries without triggering the mixed-portfolio eligibility conflict.

### Alternatives considered and rejected

**Option: Ready-to-cite content (listicle entry for the parent brand).** The Phase 3 pipeline already generated this. It converged at v1 and PASSED functional validation at position 1 on "PFAS-free cookware sets." The deep audit then showed Made In is still absent on 6/7 other PFAS-label variations. The content exists and works for specific framings; the entity ambiguity remains for chemical-label-first queries. More of the same content form does not address the entity-level problem.

**Option: Schema markup specification.** Schema markup (schema.org/Product with hasCredential or certificationInfo properties) could technically annotate the sub-entity. But schema markup alone does not create the entity: it annotates existing content. The entity architecture comes first; the markup spec would be an implementation layer on top of it. A markup spec without the entity definition is a technical solution without a conceptual anchor. Not selected as primary deliverable; implementation can follow the architecture.

**Option: Disambiguation landing page brief.** A landing page at madeincookware.com/collections/pfas-free would help. But the landing page is one instance of the entity. What matters is that the entity (with its canonical name, properties, and citable text) propagates across third-party sources. A site-only landing page would address Mechanism 3 but not Mechanism 1, which is specifically about eligibility disambiguation in the LLM's entity recognition across multiple sources.

### Expected retrieval change

Deploying the entity architecture (specifically the canonical citable text in Part 3 of the deliverable, placed in third-party editorial sites) should produce:
- Movement from absent to present on: "PFOA-free cookware," "PTFE-free nonstick pans," "cookware without forever chemicals," "no PFAS no PFOA cookware"
- Improved position on "PFAS-free cookware sets" (currently pos=10, expected to move to pos=3-6 range as the sub-entity gains citation density)
- Continued strong performance on trust-framing queries (pos=3 on "non-toxic cookware with third-party testing" should be maintained)

Queries unlikely to be affected: teflon_framing cluster, because "Teflon-free" and "alternatives to Teflon" have their own pool dynamics that go beyond entity disambiguation.

---

## Mechanism 2: Pool-Identity Mismatch

### Root problem (precise)

Made In is absent from five complete query clusters: use_case_family, use_case_diet, value_framing, discovery, and most of teflon_framing. For use_case_family and use_case_diet specifically, the absence is pool-based: a distinct editorial pool of health-advocacy, parenting, and nutrition sources supplies the answers to these queries, and Made In has no presence in that pool.

Made In's own site is indexed for some of these queries (madeincookware.com appears as a source in several absent-result queries) but the brand is never cited. That means the pool problem is not a site-indexing problem (already addressed in Mechanism 3). It is a third-party editorial pool membership problem. Made In is not in the sources that nutritionists, parenting bloggers, and pregnancy-health writers use as references.

Creating content on madeincookware.com does not solve a third-party editorial pool problem. The fix must operate outside the brand's own domain.

### Form chosen: Source-targeting outreach brief with one full ready-to-submit pitch entry

The brief identifies which specific sources own which query clusters (the source map), then differentiates pitch approach by source type (evidence-based health advocacy requires different angle than lifestyle wellness blogs). The anchor deliverable is a complete, submission-ready brand entry for wellnessmama.com in the correct register for that audience.

The choice of form was driven by the specificity of the problem. This is not "write about Made In for health-conscious people." This is "get Made In cited in the specific sources that the LLM uses to answer family, pregnancy, and nutrition cookware queries." That requires knowing which sources to target, how to approach each type, and having actual submission-ready content rather than a general content direction.

### Alternatives considered and rejected

**Option: Health-framing ready-to-cite content (a new piece of content about Made In for families).** This was a serious consideration. The problem: content about Made In for families on madeincookware.com would only help if madeincookware.com was the source the LLM pulls for family queries. But the deep audit shows the LLM pulls bcpp.org, wellnessmama.com, naturalbabymama.com for those queries. Made In's own site does not appear in those query result sources, and adding health-framing content there would likely reinforce the informational register that Mechanism 3 addresses. The right form is content for the sources that already own those queries, not for Made In's own site.

**Option: Guest post content strategy.** Too vague. Different sources in the health-advocacy pool require fundamentally different pitch approaches (bcpp.org does not accept guest posts; wellnessmama.com does; nutritiontwins.com requires clinical evidence framing). A general "write guest posts for health sites" brief would produce content that gets rejected by the sites that matter most (advocacy and clinical sources) and placed only in the softer lifestyle blogs that the LLM weights less.

**Option: PR brief for media outreach.** Possible but exceeds prototype scope. This brief deliberately focuses on editorial web content because LLM grounding pulls indexed web pages, not press coverage per se. A PR brief aimed at print/broadcast media would not address the retrieval mechanism directly.

### Expected retrieval change

If Made In content appears in wellnessmama.com and two to three other parenting/health sources:
- Use_case_family queries should move from 0/4 to 2-3/4 presence
- "Non-toxic cookware for new parents," "safe cookware for families with young children," "best pots and pans for pregnancy-safe cooking" are the most likely to gain presence first, as wellnessmama.com directly owns those query contexts

Nutritionist and clean-eating queries (use_case_diet) would require separate placement in nutritiontwins.com or amymyersmd.com type sources; the wellnessmama.com entry alone is unlikely to reach that pool.

---

## Mechanism 3 Investigation: Collapsed

### What was hypothesized

The original hypothesis was that madeincookware.com appeared as a grounding source in 13 queries where Made In was absent because the site's content is in informational register. The proposed fix was page rewrites to shift key pages from educational-register to positioning-register.

### What verification found

Direct page fetches from madeincookware.com and a spot-check of leafscore.com (a grounding source in the "best non-toxic cookware" audit query) produced a different finding. Full analysis is in made_in/mechanism_3_verified.md.

Key facts from the verification:

1. Made In's safety blog posts do have positioning language. "What is the healthiest cookware material" explicitly says "Made In has the largest assortment of clean cookware of any brand." The register hypothesis was wrong for the blog content.

2. The safety blog post names five PFAS-tested product lines (Stainless Clad, CeramiClad, Carbon Steel, Enameled Cast Iron, Plateware). ProCoat is absent. The brand's own safety documentation signals that ProCoat is not in the PFAS-free category.

3. leafscore.com recommends Made In CeramiClad at position 1 for best non-toxic pans but includes the caveat "Made In still manufactures some PTFE products." All seven brands Gemini cited for "best non-toxic cookware" are fully PTFE-free with no caveat.

### Conclusion

The "source cited, brand absent" pattern is Mechanism 1 manifesting at the source layer. The causal chain: Made In sells ProCoat (PTFE) → safety documentation omits ProCoat from PFAS-free claims → editorial coverage adds a PTFE caveat → LLM filters Made In from generic non-toxic recommendations.

The original deliverable (archive/mechanism_3_deliverable.md) is superseded. The one component with verified mechanism support is Rewrite 2 (non-stick collection page), which is a Mechanism 1 site-level fix, not a Mechanism 3 fix. It is incorporated into the Mechanism 1 deliverable's implementation guidance.

---

## Self-Assessment

### Are the two forms genuinely different?

Mechanism 1: entity architecture specification with canonical citable text. Not a content piece. An entity definition document that enables consistent cross-source citation of a named PFAS-free sub-entity, plus a site-level supplement to remove the mixed-portfolio signal from the non-stick collection page.

Mechanism 2: source-targeting brief with submission-ready pitch content. Not a content piece for Made In's own site. A map of which third-party sources to approach and a complete, submission-ready entry for the most important target.

The two forms are: entity architecture plus portfolio disambiguation (structural fix) and third-party editorial pool placement (pool-entry fix). They do not overlap. They operate on different parts of the retrieval chain.

### Do the two deliverables collectively cover the two verified mechanisms?

Mechanism 1 (chemical label exclusion, including portfolio signal on own site) is addressed by the entity architecture, canonical text, and non-stick collection page rewrite. Mechanism 2 (pool-identity mismatch) is addressed by the source-targeting brief.

### Is any form choice wrong?

The Mechanism 2 form was the closest call. An alternative would have been a ready-to-cite health-framing article for madeincookware.com. The argument against: content on Made In's site does not solve a third-party editorial pool membership problem. The brief-plus-pitch form is correct because it targets the right intervention point.

### Is any deliverable covering for a problem that cannot be solved in prototype scope?

Mechanism 1's entity architecture requires real-world adoption to produce retrieval change: the canonical citable text needs to appear on third-party sites, which requires outreach. Within prototype scope, the architecture itself is the correct deliverable. The outreach work is partially covered by Mechanism 2's brief.

Mechanism 2's ready-to-submit pitch entry is a genuine deliverable: the wellnessmama.com brand entry can be submitted as-is. The broader source-targeting requires real-world implementation.
