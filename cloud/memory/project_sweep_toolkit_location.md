---
name: project-sweep-toolkit-location
description: "The LinkedIn sweep is driven by LINKEDIN_SWEEP_INSTRUCTIONS.md and sweep_toolkit/ in the project root, not by anything in the session scratchpad"
metadata:
  node_type: memory
  type: project
  originSessionId: e01815c6-56a1-4f80-9c0c-4b27249428c1
  modified: 2026-09-12T09:05:59.349Z
---

As of 2026-09-11 the whole LinkedIn sweep is reproducible from the project folder, because the
scratchpad is per-session and disappears.

- **`C:\Users\othma\Documents\JobSearching\LINKEDIN_SWEEP_INSTRUCTIONS.md`** is the single
  source of truth: candidate profile, 19 countries, 14 keywords, the 11 hard filters, the
  no-remote rule, the browser mechanics, the CV and letter rules, and the known pitfalls.
  When Othmane asks for a sweep, read that file first rather than reconstructing the spec.
- **`sweep_toolkit/`** holds the working scripts (`filter.py`, `shortlist_pm.py`, `dump_pm.py`,
  `gen4.py`, `compile_pm.py`, `audit_pm.py`, `make_applications_md.py`, `peek.py`, `ats.py`)
  and the two id files that make dedupe work across runs:
  - `seen_job_ids.json` — **26,049** ids already collected. Diff against this *before* fetching
    JDs, and append the new run's ids afterwards.
  - `applied_job_ids.json` — **104** ids already applied to (32 morning + 72 evening on
    2026-09-11). Never build a second application for one of these.
- `roles_pm1.py` through `roles_pm4.py` in that folder are the 72 worked role entries from the
  evening run: use them as the format reference for new `roles_*.py` files.

`gen4.py` and `compile_pm.py` both hardcode the output folder
(`Applications_24hSweep\2026-09-11-Evening`); change `OUT_ROOT` and `ROOT` to the new date
before generating.

Related: [[reference-linkedin-sweep-mechanics]], [[feedback-cv-master-v2]],
[[feedback-cv-tailoring-rules]], [[user-education-status]], [[user-citizenship]].
