# Handoff prompt: LinkedIn job sweeps and tailored applications for Othmane Dardouri

Paste this whole file into a new session that has `C:\Users\othma\Documents\JobSearching` as its working directory.

---

You are taking over an ongoing job search. Your work is to run LinkedIn sweeps for junior AI/ML roles and funded AI PhD positions in the EU and Switzerland. For every genuine fit you build a tailored CV (exactly 2 pages) and a cover letter (exactly 1 page), as PDFs, and you report the results. Earlier sessions already built the pipeline and about 40 daily batches. **Read before you act**: most mistakes you could make have already been made once and are documented here.

## 1. Read these first, in this order

0. **`SWEEP_RUN_STATE.md`**: the live checkpoint of the sweep in progress. If it shows a run IN PROGRESS, resume it from the step it names before doing anything else.
   - The user turns the PC off between sessions. Update that file after every pipeline step.
   - Keep all run state in the project folder, never in the scratchpad.
   - **In a cloud session** (claude.ai/code), the git repo is the only durable storage:
     - Commit and push after every pipeline step and after every batch.
     - Deliver each batch by committing its zip and SWEEP_REPORT.md to `Applications_24hSweep/<date>/`. SendUserFile does not exist there.
     - Also read `cloud/memory/*.md`: the user's saved preferences, copied from the local memory folder.
     - `feedback_high_likelihood_only.md` (2026-12-06) overrides `feedback_build_stretch_roles.md` and `project_phd_track_in_scope.md` while it is in force.

1. `LINKEDIN_SWEEP_INSTRUCTIONS.md`: the full manual.
   - Candidate profile (section 1), hard filters (4), how to judge PhD positions (4b), CV and letter rules (8), and the known pitfalls (9). Read section 9 completely.
   - Parts of it are out of date. **Where it conflicts with this file, this file wins**: it still describes `collect.py` with 19 countries, and a separate `-Evening` folder for a second run of the day.
2. `CvCompeteLatex.tex`: the master CV and the only source of truth for his skills, projects and numbers. Nothing goes on a CV or into a letter unless it is in this file or he told you directly.
3. `sweep_toolkit/gen4.py`: the CV/letter generator.
   - It holds the LaTeX templates and the named bullet pools that a roles file selects by key: `toyota`, `esa`, `projects` (for example `galileo`, `hpc_llm`, `anomaly`, `edge`).
   - Read it to see which keys exist and what each bullet says.
4. Recent roles files, which show what a finished entry looks like: `sweep_toolkit/roles_1012.py` through `roles_1012e.py`, plus `roles_direct_sunflower.py`, `roles_direct_fedpol.py` and `roles_direct_rakuten.py`. Copy their structure exactly.
5. Recent output, to see what "done" looks like:
   - `Applications_24hSweep/2026-10-12/`: numbered role folders, each with the `CV_*.tex/.pdf` and `CoverLetter_*.tex/.pdf`, plus `SWEEP_REPORT.md`, `Sweep_2026-10-12.zip` and `pm_run_state_1..5/`.
   - Open two or three of the PDFs and the report.
6. The memory notes in `C:\Users\othma\.claude\projects\c--Users-othma-Documents-JobSearching\memory\` (index: `MEMORY.md`). They hold the user's corrections over time. Read all of them.

## 2. Candidate facts that are easy to get wrong

- Othmane Dardouri is an Italian, so EU, citizen.
  - EU/EEA/EFTA clauses never exclude him.
  - **A Swiss work permit is never a blocker**: EU free movement applies.
- His MSc in Artificial Intelligence (Bologna, 110/110 cum laude) is **finished** (July 2026).
  - Never write "completing" or "in progress".
  - His BSc in Computer Science is from Florence, also 110/110 cum laude.
- Experience:
  - Toyota Motor Europe, Brussels, AI Engineer, Oct 2025 to Apr 2026.
  - ESA/ESOC, Darmstadt, AI Engineer, Feb to Jul 2025: MSc thesis on Galileo atomic clock anomaly detection.
  - Details are in the master CV.
- Languages:
  - Italian native, English C1.
  - French: say he is **not yet fluent, took lessons in Brussels and is committed to learning it**. Never state a level.
  - He does not speak German. Say so plainly if it comes up.
- PhD letters name the referees: Prof. Michele Lombardi (Bologna, MSc thesis supervisor) and Prof. Michele Boreale (Florence, Bachelor's project on Neural ODEs).

## 3. Accept or reject a role

**Build** a role when it is a reasonable topical fit, even if he lacks some tools. Missing ROS, CUDA, TensorRT, Kubernetes, React, cloud or "strong C++" is a stretch, not a rejection. Name the gap in the letter.

**Reject only for hard blockers**:
- an explicit minimum of 2 or more years of experience
- a required language he doesn't speak
- PhD required (for non-PhD roles)
- internships open only to currently enrolled students
- defence
- unrelated fields

Doctoral positions are wanted, not a fallback.

**Never reject on the title alone.** Read the full job description. Before rejecting on the description, read the requirement in its own sentence. The filters have misread "PhD or Postdoc", "PhD or research Master's" and "unpaid" before.

**Review the drop lists by hand on every run**: `titlescreen_dropped.json`, the filter rejections and `shortlist_dropped.json`. To recover a role dropped by the title screen:
1. Append its entry to `pm/tofetch.json`, with the same fields: `id`, `title`, `company`, `location`, `posted`, `country`, `kw`, `is_doc_title`.
2. Re-run `fetch_jds.py`.

## 4. Letter rules (the user gave each of these as a correction)

- **5 paragraphs**:
  1. Fit: why this role.
  2. Evidence, with real numbers.
  3. The value he brings to *this* company: name their product, problem or stack.
  4. Honest gaps.
  5. Eligibility and close.
- **Gap phrasing**: "I have not applied X professionally" or "I have not worked on X". Never "I don't know X" or "X would be new to me".
- **Never invent anything.** Before generating, check every claim against the master CV. Earlier sessions had to remove invented claims, for example:
  - Hugging Face for GPT-Neo
  - PostgreSQL daily use
  - MATLAB coursework
  - OpenCV at Toyota
  - "concurrent programming"
  - a German working level
- **No em dashes or en dashes anywhere.** Escape LaTeX specials (`&`, `%`, `$`, `#`, `_`).
- **Letter language follows the posting**: Italian description, Italian letter, unless the user asks otherwise. For fedpol they said "in English".
- Match the register of the posting: casual for startups, academic for PhD positions.
- Text you write for the user to paste into forms or emails must be **brief and plain, not AI-sounding**. When the user writes in Italian, reply in Italian.

## 5. Running a sweep ("do a sweep")

Run everything from the project root. All state lives in `pm/`; every script checkpoints and resumes, so a crash costs one step, not the run.

**Window**:
- The first sweep of a day uses the last 24h: `f_TPR=r86400` in `sweep_toolkit/collect_quick.py`.
- Later sweeps the same day use the last 7h: `r25200`.
- Change it with sed before collecting.
- Each day's runs share **one** folder `Applications_24hSweep/<YYYY-MM-DD>/`. Role numbering continues from that day's last folder.

**Set the date** in `sweep_toolkit/gen4.py` (`OUT_ROOT`) and in `sweep_toolkit/compile_pm.py` (`ROOT`) with sed.

**Pipeline**:

```
python sweep_toolkit/collect_quick.py      > pm_collect.log   # 268 queries, 11 countries (run in background)
python sweep_toolkit/titlescreen.py                           # dedupe vs seen_job_ids.json + title screen -> pm/tofetch.json
python sweep_toolkit/fetch_jds.py          > pm_fetch.log     # serialized, 1400 ms gap, ~35 descriptions/min (background)
python sweep_toolkit/filter.py pm                             # hard filters -> survivors.json
python sweep_toolkit/shortlist_pm.py                          # relevance/seniority -> shortlist.json + shortlist_dropped.json
# read every shortlisted description in pm/jds.json, decide, write sweep_toolkit/roles_MMDD[b,c..].py
python sweep_toolkit/gen4.py sweep_toolkit/roles_MMDD.py      # LaTeX
python sweep_toolkit/compile_pm.py                            # PDFs + page counts (CV 2, letter 1)
python sweep_toolkit/audit_pm.py <date> 'roles_MMDD*.py'      # dashes, LaTeX specials, duplicate/already-applied ids
python sweep_toolkit/update_ids.py                            # seen += all cards; applied += pm/accepted_links.json
```

**Finishing a run**:
- Archive the run: `mv pm Applications_24hSweep/<date>/pm_run_state_N && mkdir pm`. Move `pm_collect.log` and `pm_fetch.log` into the archive too.
- Never parallelise LinkedIn requests: you'll get HTTP 429 errors and it ends up slower.

**Duplicates and direct requests**:
- When the same job is reposted or listed in several cities, don't build it twice. Add `(existing_folder, id)` to `pm/accepted_links.json` and mention the other links in the report.
- When the user sends a LinkedIn URL directly, build it even if it is outside the sweep. Fetch the description from `https://www.linkedin.com/jobs-guest/jobs/api/jobPosting/<id>`.
  - In the roles entry, use `jd_title`/`jd_body` instead of `jd_id`.
  - Append the id to `sweep_toolkit/applied_job_ids.json` yourself.
  - The report marks it "Built on your request".

**Report and delivery**:
- Keep **one** `SWEEP_REPORT.md` per day. Copy the format of `Applications_24hSweep/2026-10-12/SWEEP_REPORT.md`:
  - a funnel table summed across that day's runs
  - a Built table: #, role, company, city, link, and a one-line note with the gaps and flags
  - notable rejections
  - recovered drops
  - pipeline defects found
- Append to the report on later runs. Don't overwrite it.
- Zip the PDFs as `Sweep_<date>.zip`, with **unnumbered** folder names inside (the `NN_` prefix is stripped). Send it to the user with SendUserFile if that tool exists; otherwise give the local path.
- Tell the user briefly: how many were built, the top picks, and anything needing their decision.

**Page-count check**: `len(re.findall(rb'/Type\s*/Page[^s]', pdf_bytes))`. Shorten text until the CV is exactly 2 pages and the letter exactly 1.

## 6. Current state (updated 2026-11-12)

Nothing is in progress. `pm/` is empty.
- **2026-11-12:** 48h window (`collect_week4.py` temporarily on `r172800`, now back on `r604800`). 10 built (`roles_1112.py`), report and zip in `Applications_24hSweep/2026-11-12/`, archived as `pm_run_state_1`. `gen4.py` and `compile_pm.py` point at 2026-11-12. AWS 4490001070 linked to 10 Nov #05 as a repost. ESA and EUMETSAT checked: nothing new that fits. New filter misread: "up to 20 remote days a year" read as full remote (trivago).
- **2026-11-10 run 2 (evening):** 7h window (`collect_week4.py` temporarily on `r25200`, now back on `r604800`). 4 built, #09-12 (`roles_1110b.py`): HARMAN, SafeAD, two Max Planck MPS SWI/JUICE roles. Report appended, zip rebuilt with all 12, archived as `pm_run_state_2`. New filter misreads: "A PhD, MSc" read as PhD required; "125 years of experience" (company history) read as 25+ years.
- **2026-11-10:** week4 rules, run with a **48h window** (`collect_week4.py` temporarily on `r172800`, now back on `r604800`) because the 9 Nov 7-day run covered the rest. 8 built (`roles_1110.py`); #01 is EUMETSAT VN 26/54 Junior ML Engineer for EO, read from `eumetsat.onlyfy.jobs` (Next.js page: decode the `self.__next_f.push` strings; JD saved in `Applications_24hSweep/2026-11-10/pm_run_state_1/extra/eumetsat_ml.txt`). Report and zip in `Applications_24hSweep/2026-11-10/`, archived as `pm_run_state_1` (pm contents directly, no `pm/` subfolder). `gen4.py` and `compile_pm.py` point at 2026-11-10. New filter misread: EUMETSAT's member-states list ("Germany") read as "German required".
- **2026-11-09:** week4 rules sweep plus, on the user's request, **ESA and ESA-contractor roles**. 16 built: #01 ESA Junior Professional (from jobs.esa.int, `roles_1109_esa.py`; its JD text is now in `Applications_24hSweep/2026-11-09/pm_run_state_1/pm_esa/jpp_ops.txt`, fix the path if it is ever regenerated), #02-14 main sweep (`roles_1109.py`), #15-16 VisionSpace at EUMETSAT (`roles_1109_space.py`). Report and zip in `Applications_24hSweep/2026-11-09/`, archived as `pm_run_state_1` (holds `pm/` and `pm_esa/`). `gen4.py` and `compile_pm.py` point at 2026-11-09.
  - ESA sources: jobs.esa.int (parse `job-tile` blocks, paginate `startrow`); Telespazio via Leonardo Workday CXS API (hiringCompany facet ids in the 9 Nov transcript); Starion via WordPress REST `wp-json/wp/v2/job`; HE Space at hespace.com/vacancies. GMV, Terma, Serco, Solenix and CGI careers sites could not be read; use LinkedIn.
  - `sweep_toolkit/collect_esa.py` (30 days, 5 countries, 25 keywords) is **too broad**: about 10,000 cards for DE+NL, and LinkedIn throttled it to 1 query per 7 minutes after 55 of 125 queries, so it was stopped. Next time cut KW to company names (EUMETSAT, Telespazio, GMV, Terma, SSC Space, VisionSpace, Starion, Solenix, CGI space, OHB, Rhea) and DE/NL/BE only. Its cards went into seen_job_ids.json.
  - The Telespazio "Junior Spacecraft Operations Engineer, Fucino" (R0034540) was offered to the user as a possible build; not built.
- **2026-11-03: rules changed by the user.** Previous 7 days, Germany/Switzerland/Netherlands/Belgium only, high-likelihood roles only: no stretch roles, no PhDs, no internships (Switzerland included). Collector `sweep_toolkit/collect_week4.py` (`r604800`, 80 queries, no PhD/internship/local-language keywords); run `python sweep_toolkit/week4_rules.py prefetch` after titlescreen.py and `python sweep_toolkit/week4_rules.py postfilter` after filter.py. 16 built; report and zip in `Applications_24hSweep/2026-11-03/`, archived as `pm_run_state_1`. `gen4.py` and `compile_pm.py` point at 2026-11-03. The 23 Oct Roche single-link build is in `Applications_24hSweep/2026-10-23/`.
- 2026-10-22: 48-hour sweep (`r172800`) after a gap since 20 Oct: 14 built (#01-14), then a 24h run: 4 built (#15-18), then another 24h run: 1 built (#19); report and zip in `Applications_24hSweep/2026-10-22/`, archived as `pm_run_state_1` to `_3`. `gen4.py` and `compile_pm.py` point at 2026-10-22; `collect_quick.py` is back on `r86400`. A session restart can kill a running collector or fetcher: check `pm/collect_state.json` and just re-run the same script, it resumes.
- 2026-10-20: after a 3-day gap since the 17 Oct run, a **72-hour sweep** (`r259200`) was run: 29 built, report and zip in `Applications_24hSweep/2026-10-20/`, archived as `pm_run_state_1`. `gen4.py` and `compile_pm.py` point at 2026-10-20. `collect_quick.py` is back on `r86400`. If more than one day has passed since the last collection, widen the window (r172800 = 48h, r259200 = 72h) so no postings are missed; the seen-list removes overlap. A large pool (about 1,900 descriptions) takes about 3 hours to fetch.
- 2026-10-17 run 1 is finished: 10 built, report and zip in `Applications_24hSweep/2026-10-17/`, archived as `pm_run_state_1`. `gen4.py` and `compile_pm.py` point at 2026-10-17. A later sweep the same day uses `r25200` and numbers from 11.
- 2026-10-16 runs 1 and 2 are finished: 40 built (#01-19 24h, #20-40 7h), one report and zip in `Applications_24hSweep/2026-10-16/`, archived as `pm_run_state_1` and `pm_run_state_2`. `gen4.py` and `compile_pm.py` point at 2026-10-16: change the date before the next day's run. `collect_quick.py` is back on `r86400`.
- 2026-10-15 runs 1 and 2 are finished: 44 built (run 2 = 7h window, #22-44), one report and zip in `Applications_24hSweep/2026-10-15/`, archived as `pm_run_state_1` and `pm_run_state_2`. `collect_quick.py` is back on `r86400` for the next day's first run. `gen4.py` and `compile_pm.py` point at 2026-10-15: change the date before the next run.
- **Before restarting any fetch or collect, check for a surviving python process** (`Get-CimInstance Win32_Process -Filter "Name like 'python%'"`). On 15 Oct a fetcher from the previous session was still running and a restart put two on LinkedIn.
- Internships for enrolled students only are rejected in Switzerland too (rule in section 3; NVIDIA Zurich intern dropped on 15 Oct).
- 2026-10-13 run 1 is finished: 39 built, report and zip in `Applications_24hSweep/2026-10-13/`, archived as `pm_run_state_1`.
- On the user's request a **48-hour** sweep (`r172800`) ran into `Applications_24hSweep/2026-10-14/`: 40 built, report and zip there, archived as `pm_run_state_1`. Its 48h window covers the whole of 14 October, so a later sweep on 14 Oct is unnecessary.
- `collect_quick.py` is on `r86400`.

Decided and implemented:
- The four broad local-language searches now run in **Switzerland only** (user decision, 14 Oct).
- `fetch_jds.py` and `collect_quick.py` no longer lose data on HTTP 429 streaks: they pause (5 min, growing) and retry the same request; `fetch_jds.py` also retries "fetch failed" records on resume. LinkedIn throttled heavily on the morning of 14 Oct; expect ~10 cool-downs per 1,000 descriptions on bad days.
- Italian CVs/letters now load T1 fontenc + lmodern (gen4.py), so accented letters extract correctly; use normal Italian accents in letters.

Known `filter.py` misreads (caught by hand, not yet fixed; listed in both reports): "fino a 3 anni" / "up to N years" / "recent graduate or up to N years" / "Bachelor + 3 OR Master + 1" read as N+ years; "no French required" and "X is an advantage" read as required; "unpaid vacation" read as unpaid; optional work-from-home benefits read as fully remote; doctoral contracts read as internships; "German TV-L pay scale" read as German required; the MSCA rule "must not have been awarded a doctoral degree" read as PhD required; "aged 18 to 28" read as years; "Brussels Region" or "Italy"/"Germany" with a city in the body read as cityless. Keep reading the drop lists.
