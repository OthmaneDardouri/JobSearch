---
name: feedback-job-search-channels
description: "How to search beyond LinkedIn thoroughly: AcademicTransfer API method, ATS APIs that work, which boards 403, and never call a thin pass thorough or drop a found result"
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 6df5ff92-de1f-4ed9-8bd4-2dda48164564
  modified: 2026-10-01T12:34:00.823Z
---

When searching for PhD or research positions for Othmane, academic aggregators (AcademicPositions, AcademicTransfer, EURAXESS, academics.de, DAAD PhDGermany) are **not sufficient on their own**. Two failure modes to avoid:

1. **Missing national general job boards.** University and especially *hospital* research posts are often advertised only there.
   - Switzerland: **jobs.ch** (this is where the Kinderspital Zürich pediatric-critical-care LLM PhD was listed, invisible to every academic aggregator) and **swissaijob.ch** (AI-specific Swiss aggregator, very high signal).
   - Norway: **finn.no** alongside jobbnorge.no. NTNU's own board is reachable via ntnu.edu/vacancies with the "Show all vacancies" button; it shows deadlines but never posting dates.
   - Sweden: most universities use **Varbi** (kth.varbi.com, lu.varbi.com, umu.varbi.com, chalmers.varbi.com) — go to the university's Varbi instance for exact deadlines.
   - Finland: Aalto's own site plus Varbi instances; also **ellisinstitute.fi**.
   - Belgium: **KU Leuven's own PhD board** (kuleuven.be/personeel/jobsite/jobs/phd?lang=en) lists only ~15 PhD posts, so it is quick and worth always checking.
   - Germany: AI PhDs are largely NOT on job boards. They run through structured programmes (IMPRS-IS, Max Planck ETH CLS, MCML, ELLIS) and individual chair pages.
   - EPFL runs no rolling PhD board at all: cohort admission via doctoral schools, deadlines 15 December and 15 April.

2. **Trusting a portal's keyword search to be complete.** The AcademicTransfer *website* search shows only 10 results and ignores `page=`, so it silently hides positions. **Use its API instead** (method confirmed 2026-10-01): fetch `https://www.academictransfer.com/en/jobs/?q=x`, parse the `__NUXT_DATA__` JSON, take the value of the key containing `atDataApiPublicAccessToken`, then call `https://api.academictransfer.com/vacancies/?search=<kw>&limit=100` with `Authorization: Bearer <token>`, following `next`. Results include `created_datetime` (publish date), `end_date`, and full `translations[0].description/requirements`. 33 keywords gave 546 unique vacancies. Also cross-check against **universitypositions.eu**.
   - **Netherlands company boards:** the public ATS APIs work without blocking: Greenhouse `boards-api.greenhouse.io/v1/boards/<slug>/jobs`, Lever `api.lever.co/v0/postings/<slug>?mode=json`, Ashby `api.ashbyhq.com/posting-api/job-board/<slug>`, Recruitee `<slug>.recruitee.com/api/offers/`, SmartRecruiters `api.smartrecruiters.com/v1/companies/<slug>/postings`. **Indeed NL, StepStone, Nationale Vacaturebank and academicpositions return 403** to scripts. Many Dutch company career pages are JS-rendered and WebFetch sees an empty shell. **FindAPhD and jobvector are Cloudflare-blocked to automation** (403) — tell the user to check those manually. **EURAXESS is low-yield**: its keyword facet does not rank by relevance, it skews heavily Iberian, and it re-syndicates AcademicPositions/NTNU feeds.

3. **Reporting a thin pass as a thorough one.** On 2026-10-01 I answered a "thorough Netherlands search" with ~12 mostly-failed searches and concluded "nothing new worth building"; Othmane asked "are you sure?" and the proper API-based pass found 5 good new roles. Never conclude "nothing found" from a sample, never construct/guess a job URL (use only URLs returned by a tool), and always apply the stated date window.

4. **Silently dropping results that were already found.** Do not cut a position from the final list just because it seems like a weaker fit. List it in a lower tier with an honest fit note. Othmane pushed back specifically because a KU Leuven position (anorexia/wearables, STADIUS) surfaced during the sweep and never made the deliverable.

**Why:** he asked for a *thorough* search and checks the output against postings he already knows about. A shortlist that omits things he can find himself destroys trust in the whole list.

**How to apply:** sweep academic aggregators first for breadth, then national boards per country, then institution boards for the top hits; state explicitly which channels were swept and which were not. Verify degree-field requirements before recommending (an NTNU LLM post required a materials science master's) and check eligibility clauses against [[user-citizenship]].

See also [[feedback-cv-tailoring-rules]].
