---
name: reference-linkedin-sweep-mechanics
description: "Hard-won operational details for running the LinkedIn 24h sweep (rate limits, screen gaps, filter defects found on the 2026-09-10 and 2026-09-11 runs)"
metadata: 
  node_type: memory
  type: reference
  originSessionId: e01815c6-56a1-4f80-9c0c-4b27249428c1
  modified: 2026-09-14T15:33:49.643Z
---

Running the sweep in [[feedback-cv-tailoring-rules]] context, learned on the 2026-09-10 run:

**Rate limiting.** The `jobs-guest/jobs/api/jobPosting/<id>` endpoint rate-limits hard. Parallel
workers make it *slower*, not faster (4 workers gave ~80% HTTP 429 and ~25 JDs/min). A single
globally serialized request chain with a **1400 ms minimum gap** gives zero 429s and ~35 JDs/min.
Budget roughly 45 minutes for 1,500 JDs. Poll progress with a 170 s in-page wait loop per tool call.

**Title-screen gap.** A relevance regex requiring an AI/ML/data/SWE token in the title silently drops
plain **"Forward Deployed Engineer"**, "Vision Engineer", "Prompt Engineer", "Agentic Data Specialist".
Add these as explicit AI-adjacent terms, otherwise ~27 postings per run never get their JD read.

**Language detector gaps.** Stopword-frequency detection over Latin-script words misses Cyrillic
(a Russian JD scored as English) and mixed Swedish/English bodies. Add a Cyrillic character check.

**Years parsing.** Scoping the "nice to have" suppressor to a bounded window around the years match is
essential: a distant "PhD a plus" or "ideally in insurance" otherwise cancels a real "5 years minimum"
or "minimum 3 years". Clamp the sentence to ~150 chars either side of the match.

**Years parsing, second failure mode (2026-09-14).** Even inside the same sentence, a soft-word can
modify the wrong clause: "At least 3+ years of software development experience, ideally in backend or
software engineering" (Boyum IT, Denmark) has "ideally" right next to the years figure, so the
suppressor cancels a real 3-year bar — but "ideally" there softens *which specialisation* counts, not
whether 3 years is required. Matching a soft-word anywhere nearby isn't enough; it has to attach to the
years clause specifically, which plain regex proximity can't tell. This one slipped past the hard filter,
the shortlist screen, and the first read — only caught by pulling the full JD text before writing the
letter. See [[reference-linkedin-sweep-mechanics]] pitfall list in
`LINKEDIN_SWEEP_INSTRUCTIONS.md` section 9, item 7, for the fuller writeup.

**Pagination cap (critical).** Sweep each country/keyword to a **40-page** cap, not 12. A 12-page cap
silently truncates at 120 results and loses thousands of postings in big markets (Germany, UK, France,
Canada each roughly doubled when re-run deeper).

**Keyword set.** Use 14 keywords, not 7: the original AI Engineer / Machine Learning Engineer / Data
Scientist / Data Engineer / Computer Vision Engineer / LLM Engineer / MLOps Engineer, plus Agentic AI,
Artificial Intelligence Engineer, NLP Engineer, Deep Learning Engineer, GenAI Engineer, Applied
Scientist, Software Engineer Machine Learning.

**MCP tool timeout.** A single `browser_evaluate` that awaits a multi-country sweep will abort at the
MCP idle timeout (1800s) even though the page keeps running. Always kick long loops off
fire-and-forget (`window.__run()` without await) and poll with short waits.

**Dedupe across days.** Because `f_TPR=r86400` overlaps between consecutive daily runs, diff today's
ids against every id touched the previous day before fetching, then inject only the small *skip* list
into the browser rather than the large keep list.

**ATS keyword matching.** `ats.py` in the scratchpad holds a bank of Othmane's real skills mapped to
their common JD phrasings; it scans each JD and orders the CV skills block so the JD's own terms appear
verbatim and first, weighting sections by mention frequency. Never add a skill because a JD asks for it.

**Filter defects still open (found on the 2026-09-11 evening run, not yet fixed in filter.py):**

1. *Relevance regex.* Never wrap the whole alternation in `(...)`. The trailing boundary kills
   every prefix pattern: `data scien` stops matching "Data Scientist", `robotic` stops matching
   "Robotics Engineer", `autonom` stops matching "Autonomous". Put boundaries on individual
   alternatives only. This silently dropped 9 relevant roles before I caught it by reading the
   *dropped* list rather than trusting the count. Always audit the drop list.
2. *Years suppressor.* The +/-150 char clamp still lets an adjacent parenthetical defeat a real
   requirement: "(PhD is a plus).5+ years of experience" cancelled a 5-year bar (Stellantis). The
   clamp needs to stop at a sentence boundary, not just a character count.
3. *Years written as words.* "approximately three to five years" and "~3-6 years" both pass the
   numeric YEARS regex untouched.
4. *Internship detection reads the wrong field.* It checks `Employment type`, but LinkedIn sometimes
   puts it in `Seniority level` instead (Hatch Sydney: type Contract, seniority Internship).
5. *CITYLESS does not know regions or provinces.* It rejects "Germany" but passes "Ile-de-France",
   "North Holland", "Ontario, Canada", "England, United Kingdom".

**Remote filtering (added 2026-09-11 on request).** Two regexes: one over the body (fully remote,
100% remote, work from anywhere, remote-first, remote position/role, work remotely, telecommute,
anywhere in the EU/Europe/world) and one over the *location line* (remote, work from home,
home-based), which is where LinkedIn usually marks it ("Germany (Remote)"). Hybrid roles with a
named office are kept. Some JDs only reveal remote deep in the body, so reading still catches a few.

**Getting large results out of the browser.** `browser_evaluate` returns go through context, so a
5-6 MB jds payload cannot come back that way. `browser_run_code_unsafe` has no `fs` (no `require`,
no dynamic import). The working route is a page-side Blob + `<a download>` click, caught with
`page.waitForEvent('download')` and `download.saveAs(path)`.

**LaTeX escaping in generated letters.** Bare `&`, `#`, `%` and `_` in prose break pdflatex
("Misplaced alignment tab", "You can't use macro parameter character #"). gen4.py now escapes all
four at load time with a negative lookbehind for an existing backslash. Also: pdflatex hard-wraps
log lines at ~79 chars, so "(2 pages" can split across a newline. Flatten the log before matching
the page count or long filenames report `pages=None`.

**Fetchers survive session breaks (2026-10-15).** A `fetch_jds.py` started in a previous session kept
running after the session ended. Restarting it put two processes on LinkedIn at once, and both wrote
`pm/jds.json`, overwriting each other. Before restarting any fetch or collect, list python processes
(PowerShell `Get-CimInstance Win32_Process -Filter "Name like 'python%'"`) and let a surviving one finish.
