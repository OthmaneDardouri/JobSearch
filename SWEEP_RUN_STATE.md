# Sweep run state (live checkpoint)

**Read this first after a restart.** Update it after every pipeline step. It records where the current sweep stands so any session can resume after the PC is turned off.

## Current run: 2026-12-06 big sweep

- Window: 30 days (`f_TPR=r2592000` in collect_week4.py; restore r604800 after this run).
- Countries, in order: Switzerland (top priority), Netherlands, Belgium, Germany.
- 28 keywords × 4 countries = 112 queries.
  - Queries 0-27 are Switzerland, 28-55 the Netherlands, 56-83 Belgium, 84-111 Germany.
- Scope: AI/ML plus .NET/backend roles, up to 2 years of experience. No PhDs, stretches or internships.
- Delivery: in checkpoint batches. Each batch is built, zipped and sent before the next.
  - Output: `Applications_24hSweep/2026-12-06/`
  - Roles files: `sweep_toolkit/roles_1206_<batch>.py`

## Batches

| Batch | Covers | Status |
|---|---|---|
| 1 | Switzerland, queries 0-9 (1,125 cards) | IN PROGRESS: fetching JDs (63/276) |
| 2 | Rest of Switzerland and later queries | not started |

## Where the current batch stands

Step: **fetch_jds.py**, paused at 63 of 276 JDs saved in `pm/jds.json` (2026-12-06 22:5x, stopped cleanly to move the run to the cloud). Re-run it to fetch the remaining 213, then go on to `filter.py pm`.

- Title screen: 739 new cards, 533 kept by the title screen, 270 kept by prefetch.
- Plus 6 recovered by hand: AutoForm, Belimo, Coresystems, BearingPoint, and 2 Roche ML Scientist roles.
- That makes 276 in `pm/tofetch.json`.
- Collector paused at `qdone=10`. The state is in `pm/collect_state.json` and the cards in `pm/cards.json`.

## How to resume after a restart

1. Check that no python process is running (`Get-CimInstance Win32_Process -Filter "Name like 'python%'"`).
2. If the current step is a LinkedIn step, re-run the same script. Both resume from disk:
   - collector: `PYTHONIOENCODING=utf-8 python sweep_toolkit/collect_week4.py > pm_collect.log 2>&1`, which resumes at `qdone`.
   - fetcher: `PYTHONIOENCODING=utf-8 python sweep_toolkit/fetch_jds.py > pm_fetch.log 2>&1`, which skips JDs already in jds.json.
3. Never run the two at the same time (LinkedIn rate limit).
4. The later steps are fast and file-based. Re-run them from the step named above, following SWEEP_HANDOFF_PROMPT.md section 5.
5. Batch handover:
   1. Run update_ids.py.
   2. Move pm to `Applications_24hSweep/2026-12-06/pm_run_state_<batch>`.
   3. Make a new pm/ and copy back only `cards.json` and `collect_state.json`, so the collector continues at the next query and the next title screen dedupes against seen ids.
