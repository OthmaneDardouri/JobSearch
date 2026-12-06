---
name: feedback-always-checkpoint
description: Every long sweep step must checkpoint to disk so work survives the user turning the PC off; keep SWEEP_RUN_STATE.md current
metadata:
  node_type: memory
  type: feedback
  originSessionId: 604f550d-37d6-4b4b-b33f-30ca2a81deca
  modified: 2026-12-06T21:20:34.820Z
---

Always keep checkpoints so a run can be recovered if the PC is turned off (user, 2026-12-06). Also deliver in batches rather than one big file at the end.

**Why:** the user switches the PC off between sessions; LinkedIn throttling makes a big sweep take many hours.

**How to apply:**
- Update `SWEEP_RUN_STATE.md` (project root) after every pipeline step: batch, step, counts, next action.
- collect_week4.py and fetch_jds.py save atomically (temp file + os.replace). The fetcher saves after every JD; the collector saves after every query.
- Never keep run state or helper scripts only in the scratchpad (it was wiped once and brief.py was lost); put them in sweep_toolkit/ or pm/.
- Related: [[project-sweep-toolkit-location]], [[feedback-high-likelihood-only]]
