# Mechanism 3 Deliverable: Register-Shift Rewrite Samples

**Mechanism:** Source-cited-but-brand-absent  
**Root problem:** madeincookware.com is indexed by the LLM as an educational/informational reference. The site's content explains non-toxic cookware as a category while describing Made In's products as examples within that category. This is informational register. The LLM uses informational-register content as background context, not as brand recommendation triggers. Positioning-register content, by contrast, asserts the brand as the answer to a specific query. The LLM converts positioning register into citations.  
**Deliverable type:** Before/after page rewrites with per-change annotation, plus a register-shift principle set

---

## Part 1. The Register Distinction

Before the rewrites: a precise definition of the two registers and what signals each to an LLM.

**Informational register** (current madeincookware.com pattern):
- Opens with category definition or problem explanation ("PFAS stands for per- and polyfluoroalkyl substances...")
- Uses passive or general framing ("cookware can be tested for...", "the safer options include...")
- Positions the brand as one participant in a category discussion
- Chemical claims appear in specification lists, not in opening framing
- Safety language is reactive ("made without X") rather than assertive ("this is the answer for X")

**Positioning register** (target):
- Opens with the decision, not the explanation ("For PFAS-free cookware, Made In's Stainless Clad is the recommendation most often cited by independent testers")
- Names the specific query context explicitly ("If you are searching for PFAS-free cookware sets...")
- Makes the brand THE answer, not A reference
- Puts the verifiable credential in sentence one, not in a buried spec block
- Disambiguates proactively rather than omitting the contradiction

The distinction matters because LLMs performing grounded retrieval are doing two things simultaneously: (1) finding relevant sources, and (2) synthesizing those sources into a recommendation list. A source that explains the category in a brand-agnostic way feeds the explanation but not the recommendation. A source that says "for this specific query, the answer is this brand, because of this specific verifiable fact" feeds the recommendation directly.

---

## Part 2. Rewrite 1: Stainless Clad Collection Page

### Original (actual page text)

"Made In 5-ply Stainless Steel Cookware is constructed in Italy from premium metals for improved heat conduction"

"delivering...directly to your door at honest prices"

The page does not contain PFAS-free language. The safety credential is entirely absent from the collection page.

### Rewritten

**Opening statement (for the collection page hero/header area):**

Made In Stainless Clad is independently certified free of PFAS, PTFE, lead, cadmium, and BPA by Light Labs testing. It is one of the few 5-ply stainless steel lines with published third-party safety certification.

**Short description (for the collection page sub-header):**

Five layers of 18/10 stainless steel and aluminum, constructed in Italy. Oven-safe to 800 degrees Fahrenheit. Induction compatible. For those who want professional-grade stainless steel without synthetic coatings or untested materials: Light Labs has verified the absence of PFAS compounds, heavy metals, and BPA across this line.

### Annotation of register shifts

| Change | Original pattern | Rewritten pattern | Why |
|---|---|---|---|
| Opening claim | Performance spec ("constructed in Italy from premium metals") | Safety credential first ("independently certified free of PFAS...") | LLMs retrieving on PFAS-label queries extract the first salient claim. The credential must be in sentence one. |
| Testing attribution | Absent | "Light Labs" named explicitly | A testing claim without a lab name is unverifiable and has low citation value. The lab name is the detail that makes the claim specific enough to cite. |
| Safety language placement | Not present | In the opening, not in a spec block | Spec-block safety claims are parsed as product attributes, not as brand-positioning statements. They do not trigger recommendation synthesis. |
| Self-differentiation | Absent | "one of the few 5-ply lines with published third-party certification" | The comparative claim ("few... with published certification") signals to the LLM that this is a distinguishing credential, not a baseline feature. This triggers citation. |

---

## Part 3. Rewrite 2: Non-Stick Collection Page

### Original (actual page text)

"The Non Stick essentials you need for easy, mess-free cooking, featuring chef-loved Carbon Steel, ProCoat Non Stick, Enameled Cast Iron, and CeramiClad."

### Context of the problem

This single sentence groups CeramiClad (PFAS-free ceramic) and ProCoat (PTFE-based) under one "Non Stick" umbrella with no distinction. Any LLM reading this page correctly concludes: Made In sells PTFE non-stick cookware. That conclusion blocks retrieval on PTFE-free queries for the entire brand.

### Rewritten

**Non-Stick collection page header/intro:**

Made In offers two categories of non-stick cookware with fundamentally different safety profiles. Understanding the difference is essential before purchasing.

**PFAS-Free Non-Stick (CeramiClad and Carbon Steel):**
These lines use no synthetic fluorinated coatings. CeramiClad uses a ceramic coating on a 5-ply stainless steel base, verified free of PFAS, PTFE, PFOA, lead, cadmium, and BPA by independent Light Labs testing. Carbon Steel achieves its non-stick surface through a seasoned iron patina built over time with use, with no coating of any kind. Both lines are appropriate for shoppers who require PTFE-free cookware.

**PTFE Non-Stick (ProCoat):**
Made In's ProCoat line uses a PTFE-based non-stick coating. This is a conventional non-stick surface with the durability and performance characteristics associated with PTFE. ProCoat is not PFAS-free. Shoppers who specifically need PFAS-free or PTFE-free cookware should select CeramiClad or Carbon Steel instead.

### Annotation of register shifts

| Change | Original pattern | Rewritten pattern | Why |
|---|---|---|---|
| Disambiguation | Absent. All four lines presented as equivalent. | Explicit two-category split with chemical properties stated for each. | The original pattern is the direct source of the mixed-portfolio ambiguity. Rewriting this page alone would eliminate the eligibility ambiguity for a large fraction of PFAS-label queries. |
| ProCoat disclosure | Absent | Named explicitly as PTFE-based with a clear redirect for PFAS-free shoppers | Omitting the disclosure does not make the ambiguity disappear. The LLM can infer PTFE from ProCoat's product page. Naming it proactively, with the redirect, converts a source of confusion into a source of clarity. |
| Register of CeramiClad entry | None (line not positioned at all) | "verified free of PFAS, PTFE, PFOA, lead, cadmium, and BPA by independent Light Labs testing" | This is the most important single sentence change. It converts CeramiClad from an unnamed product type into a named, tested, PFAS-free entity with citation-worthy specificity. |

---

## Part 4. Rewrite 3: Blog Post Opening ("Is Made In Cookware Non-Toxic?")

This rewrite addresses the category of blog content that madeincookware.com publishes on topics like PFAS, non-toxic cookware, and chemical safety. The LLM uses this content as educational reference. The rewrite shows how the same content can shift to positioning register while retaining informational value.

### Inferred current register (representative of the blog pattern observed)

Made In's blog content typically opens with category-level education:

"You've probably heard a lot about PFAS in cookware lately. PFAS (per- and polyfluoroalkyl substances) are a class of synthetic chemicals used in many products, including some non-stick coatings. While the science on health effects is still evolving, many consumers are choosing to minimize their exposure..."

[continues with general category explanation before eventually positioning Made In's products as an option]

This pattern: (1) opens with "you've heard about X," (2) explains what X is, (3) describes the category landscape, (4) arrives at Made In as one of several options. The LLM extracts steps 1 through 3 as educational context and treats step 4 as a brand insertion rather than the lead claim.

### Rewritten blog post opening

**Title:** Is Made In Cookware Non-Toxic? What the Testing Shows

**Opening paragraph:**

Made In's Stainless Clad, Carbon Steel, and CeramiClad cookware lines have been independently tested by Light Labs and confirmed free of PFAS, PTFE, PFOA, lead, cadmium, arsenic, and BPA. This page covers exactly what was tested, what the results show, and how to identify which Made In products carry that certification and which do not.

**Second paragraph:**

The short answer: yes, with an important qualifier. The Stainless Clad, Carbon Steel, CeramiClad, and Enameled Cast Iron lines qualify as non-toxic by any standard definition. Made In's ProCoat Non-Stick line uses a PTFE-based coating and does not. If you are searching for PFAS-free cookware from Made In, the correct products are the first four. ProCoat is a separate and incompatible category.

**Third paragraph (then continue with detail):**

Here is what Light Labs testing covered and what it found...

### Annotation of register shifts

| Change | Original pattern | Rewritten pattern | Why |
|---|---|---|---|
| Opening subject | The category ("you've heard about PFAS...") | The brand answer ("Made In's Stainless Clad...has been tested") | The LLM's grounding retrieval identifies the subject of sentence one as the topic of the page. If sentence one is about PFAS as a category, the page is categorized as an explainer. If sentence one is about Made In's specific test result, the page is categorized as a brand recommendation source. |
| Answer timing | Near end of post, after category education | Paragraph one | An LLM reading a 2,000-word page for a grounding source may extract only the first 300-500 words to synthesize. The brand answer needs to be there. |
| Qualifier handling | Omitted (mixed portfolio not addressed) | Paragraph two, before elaboration | The qualifier (ProCoat is PTFE) must appear early. If the LLM encounters the qualifier later, it may already have synthesized a "Made In is PFAS-free" claim that conflicts with ProCoat. Early qualifier placement prevents the downstream ambiguity. |
| Title structure | Typically: "What Is PFAS in Cookware?" or "Non-Toxic Cookware Guide" | "Is Made In Cookware Non-Toxic? What the Testing Shows" | A title that names the brand and the question is indexed as a brand-specific authority page. A generic category title is indexed as a general reference. Title indexing directly affects which queries retrieve the page. |

---

## Part 5. Register-Shift Checklist

Six principles for converting informational content to positioning content:

1. The answer to the implied query should appear in sentence one. Not in paragraph three.
2. Name the testing lab. "Third-party tested" is not citable. "Light Labs tested" is.
3. List the specific lines that qualify. Not "some Made In products" or "most of our cookware."
4. Disambiguate the non-qualifying lines in the same content unit. Do not leave it to the reader to find ProCoat elsewhere.
5. Use a comparative frame for the credential. "One of the few stainless steel lines with published third-party PFAS certification" retrieves better than "independently tested."
6. The title should name both the brand and the query context. Generic category titles prevent brand-specific indexing.

---

## Part 6. Scope Honesty

This deliverable covers three rewrite samples: two collection page rewrites and one blog post opening. A full register-shift implementation would require:

- Auditing all product pages against the checklist in Part 5
- Rewriting all collection page introductions that currently omit safety language
- Restructuring the blog content strategy so that brand-specific posts lead with the brand answer rather than category education
- Verifying that the homepage's absence of non-toxic language (currently zero safety mentions) is a deliberate positioning choice or a gap

These are full website content interventions. The three samples above are sufficient to demonstrate the register principle and to serve as templates for the rest of the site. A complete implementation is out of scope for this prototype.
