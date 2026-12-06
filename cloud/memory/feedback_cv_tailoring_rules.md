---
name: feedback-cv-tailoring-rules
description: "Core rules for tailoring CV/cover letters — never lie, no em dashes, 4 projects, 5-paragraph letter incl. value-to-company paragraph, gap phrasing"
metadata: 
  node_type: memory
  type: feedback
  originSessionId: d3634437-4de0-4389-8129-d77cd220c91b
  modified: 2026-10-02T21:03:37.219Z
---

When tailoring a CV or cover letter from the master CV (`CvCompeteLatex.tex`) for a specific job posting:

- Never use em dashes anywhere in generated text.
- Select exactly 4 projects out of the full project list, chosen for best fit to the specific job description.
- Never fabricate or invent skills, tools, projects, or experience not in the master CV. Small wording adjustments and re-emphasis are fine (e.g. reordering skills, trimming words, framing an existing bullet toward the JD's language), but never claim a technology/skill that isn't genuinely there.
- When a real, meaningful gap exists between the JD's core requirements and the master CV (e.g. required C++ production experience vs. Python-only background, required GPU kernel/CUDA work, required nationality/citizenship), do not paper over it. Either ask the user how to handle it, or if proceeding, state the gap plainly and honestly in the cover letter rather than omitting it silently.
- If the JD explicitly says not to include a cover letter (e.g. Novonesis asked for a short motivation blurb in the CV instead), follow that instruction exactly.
- Match cover letter tone to the company's own posting voice: casual/high-energy startups (e.g. Heyra, Klassif.ai) get a casual letter; blunt no-overclaiming cultures (e.g. BJAK) get a letter leaning entirely on concrete evidenced metrics; academic PhD postings get an academic-register letter.
- **Why:** User was explicit up front: "never lie on the cv... just small words if possible and small adjustments but never invent something not true." When asked directly to lie/invent a project (WRM Water & Environment case), refused and explained why, then offered an honest alternative framing — this was the correct call and should be repeated in any similar future request.
- Hard eligibility blockers (e.g. UAE-national-only WSP role) should be flagged to the user before building materials, since no amount of tailoring fixes a citizenship requirement.
- **Gap-disclosure phrasing (2026-09-14 correction):** when a cover letter names something he lacks, never phrase it as "I don't know X" / "I have no experience with X" / "X would be new to me" / "I would be learning that from the ground up". Instead phrase it as **not having applied it professionally**: "I have not applied X professionally", "I have not used X in a professional capacity", "my work with X has been academic/personal rather than professional". Same honest disclosure, same gap named plainly, just framed around professional application rather than implying ignorance of the subject. Applies to every cover letter generated from now on, not just the one being edited at the time.

- **Value-to-company paragraph (2026-10-02, user request):** every cover letter now has 5 paragraphs: fit, evidence with numbers, **what value he adds to this specific company**, honest gaps, eligibility/close. The value paragraph is 2-3 sentences naming something concrete from the JD (their product, problem, stack, stage) and what he would take on and what it gives the team. Only promise what his real experience supports; no invented numbers or forecasts; no generic filler ("hard worker", "passionate about AI"). Rule also written into `LINKEDIN_SWEEP_INSTRUCTIONS.md` section 8 so other models follow it. **Why:** user asked to "add something to show what value can I add to the company" and to remember it for all future letters.
- **Checklist before writing letters** (slipped on 2026-10-02 morning batches): gap lines must use the "not applied professionally" phrasing above, and PhD letters must name the two referees (Lombardi, Boreale) in the closing paragraph per the instructions file.

See also [[user-education-status]] for a recurring factual detail to get right in these documents.
