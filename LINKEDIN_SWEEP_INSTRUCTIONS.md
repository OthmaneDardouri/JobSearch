# LinkedIn job sweep — full operating instructions

Paste this whole file into a new chat, or just say **"run the LinkedIn sweep, follow
LINKEDIN_SWEEP_INSTRUCTIONS.md"**. Everything needed is here or in `sweep_toolkit/`.

---

## 0. What you are being asked to do

Sweep LinkedIn for **junior / entry-level AI and Machine Learning roles, and funded PhD /
doctoral positions in AI, posted in the last 24 hours** across 19 countries, apply the hard
filters below, **read every job description in full** before accepting or rejecting, and then
generate a **tailored CV and cover letter** for every accepted role.

**PhD positions are in scope on purpose.** Othmane is deliberately open to a doctoral track
alongside industry roles, so the sweep must actively search for them, not merely tolerate one
if it happens to surface under an industry keyword. See sections 3 and 4b.

Three rules that override everything else:

1. **Never invent or exaggerate.** A skill goes on the CV only if Othmane genuinely has it.
   A cover letter must name the real gaps and eligibility blockers, in plain words.
2. **Never reject on the job title alone.** Titles lie in both directions. Read the JD.
3. **Never silently drop a found result.** Every rejection gets a counted, stated reason.
   Audit the *dropped* list, not just the surviving count.

---

## 1. Candidate profile — Othmane Dardouri

**Contact**
+39 327 398 8788 · othmane.dardouri2@gmail.com
linkedin.com/in/dardouriotto · github.com/OthmaneDardouri

**Citizenship and languages**
- **Italian citizen, therefore EU.** No permit needed for EU/EEA; Switzerland straightforward.
  EU / EEA / EFTA / NATO-nationality clauses do **not** exclude him.
- **Italian (native), Arabic (native), English (C1).**
- **Does not speak** German, French, Dutch, Swedish, Norwegian, Danish, Finnish, Japanese,
  Mandarin.
- **No security clearance** of any kind (rules out UK SC/DV, NATO SECRET, most defence work).

**Education — both FINISHED, not in progress**
- **MSc Artificial Intelligence**, University of Bologna — **110/110 cum laude** (July 2026)
- **BSc Computer Science**, Florence — **110/110 cum laude**

**Professional experience — roughly one year, alongside the MSc**

*European Space Agency (ESA)*
- Time-series anomaly detection on live operational spacecraft telemetry
- **Raised precision from 94.3% to 98.1%, cut false alarms by 22%**
- Built a retrieval-augmented generation (RAG) pipeline over technical documentation:
  chunking, embeddings, vector indexing, and separate evaluation of retrieval vs answer quality
- Communicated results and model limits to operations engineers who were not ML specialists

*Toyota Motor Europe*
- Evaluated **graph neural network architectures as surrogate models** predicting structural
  values directly on **car mesh geometry**, trained against high-fidelity FEA
- Engineered **rotation-invariant per-node features** so models respected the physics
- Computer vision for production quality inspection and **spot weld inspection**

**Projects** (generator keys in brackets — pick 4 per CV, chosen to match the JD)
- `galileo` — MSc thesis, telemetry across **31 Galileo spacecraft**; surfaced anomalies
  ESTEC engineers later confirmed were real
- `edge` — compact vision model for defect detection taken to constrained hardware via
  **ONNX export + quantization**, benchmarked on latency, memory and accuracy
- `hpc_llm` — **Leonardo supercomputer at Cineca**: LLM inference efficiency via quantization
  and model routing, distributed GPU orchestration
- `anomaly` — industrial anomaly detection with **monitoring and drift detection** layers
- `langgraph` — multi-agent system (LangChain + LangGraph): planning, tool use, memory,
  tracing and quality monitoring
- `vlqa` — vision-language question answering
- `product_recog`, `retail`, `prod_ai`, `transformer_music`, `gptneo`

*Experience-bullet keys:* Toyota → `gnn`, `features`, `cv`, `spotweld` · ESA → `research`,
`rag`, `lead`, `metrics`, `comm`

**Skills he genuinely has**
- Languages: **Python** (primary), SQL, C/C++, Java, R
- AI/ML: machine learning, deep learning, time-series anomaly detection, computer vision,
  NLP, LLMs, graph neural networks, statistical analysis
- GenAI: LangChain, LlamaIndex, LangGraph, Langfuse, OpenAI GPT, Hugging Face, prompt
  engineering, RAG, AI agents, ChromaDB, vector databases, MCP
- Frameworks: PyTorch, TensorFlow, Keras, scikit-learn, Pandas, NumPy, OpenCV,
  PyTorch Geometric (PyG), ONNX
- MLOps/infra: FastAPI, Flask, Azure OpenAI, Docker, Git, CI/CD, Linux, HPC schedulers

**Skills he does NOT have — never claim these, always disclose when a JD requires them**
AWS · GCP · Kubernetes · Spark/PySpark · Databricks · Snowflake · dbt · Microsoft Fabric ·
Power BI · Power Platform / Copilot Studio · TypeScript · JavaScript · React · Go · Rust ·
C# / .NET · Appian · UiPath · compiler or GPU-kernel development · deployed reinforcement
learning · trained diffusion models or GANs · production recommendation systems · geospatial
pipelines · audio/speech DSP · embedded Linux platform work · clinical/biomedical domain ·
finance/insurance domain · peer-reviewed publications · production C++ (his C/C++ is academic)

---

## 2. Countries (19)

Switzerland · Italy · France · Germany · Austria · Sweden · Norway · Denmark · Finland ·
Belgium · Netherlands · Ireland · United Kingdom · United Arab Emirates · Japan · Singapore ·
China · Canada · Australia

## 3. Search keywords (22 — use all of them)

**Industry roles (14)**

AI Engineer · Machine Learning Engineer · Data Scientist · Data Engineer ·
Computer Vision Engineer · LLM Engineer · MLOps Engineer · Agentic AI ·
Artificial Intelligence Engineer · NLP Engineer · Deep Learning Engineer ·
GenAI Engineer · Applied Scientist · Software Engineer Machine Learning

**PhD and doctoral (8) — run these as their own queries, in every country**

PhD Machine Learning · PhD Artificial Intelligence · Doctoral Candidate AI ·
Doctoral Researcher Machine Learning · PhD Student Computer Vision ·
PhD Position Deep Learning · Early Stage Researcher AI · Research Assistant AI

Why separate queries: doctoral posts almost never contain the word "Engineer", so the industry
keywords miss them. The Oldenburg and Bosch PhD posts on 2026-09-11 only surfaced because
"Applied Scientist" and "Agentic AI" happened to catch them, which is luck, not coverage.

Also worth trying, since these boards cross-post to LinkedIn and use their own vocabulary:
`Doktorand` (DE/SE/DK/NO), `Dottorato` (IT), `Assistant Doctorant` (CH/FR), `Promovendus` (NL).
Treat any hit in a language he does not read as a normal language rejection.

---

## 4. Hard filters — reject automatically

| # | Reject when | Notes |
|---|---|---|
| 1 | **3 or more years of experience required** | 2 years or fewer is fine. Also catch "three to five years", "~3-6 years", "several years", "extensive experience" |
| 2 | **JD written in a language he does not read** | Keep English, Italian, and unknown. Reject French, German, Dutch, Swedish, Norwegian, Danish, Finnish, Japanese, Chinese, Korean, Russian |
| 3 | **A language he does not speak is required** | German/French/Dutch/Swedish/Japanese/Mandarin etc. "Nice to have" does not count as required |
| 4 | **Seniority: Director or Executive**; senior/staff/principal/lead/head/manager/architect titles | Unless the title also says junior/graduate/associate |
| 5 | **Internship or working student** | Except in Switzerland. Check BOTH the `Employment type` and the `Seniority level` fields |
| 6 | **Fully remote** | See section 5 — this is a standing requirement |
| 7 | **No office city** — country-only, region-only or province-only location | "Germany", "Île-de-France", "North Holland", "Ontario, Canada", "England, United Kingdom" all fail. "London Area" and "Helsinki Metropolitan Area" are acceptable |
| 8 | **Unpaid or equity-only** | |
| 9 | **JD body under 200 characters** or fetch failed | Cannot judge it |
| 10 | **Not actually AI/ML/data/robotics/CV/NLP work** | Pure frontend, DevOps/SRE, BI/Excel reporting, sales/pre-sales, governance/compliance, lab chemistry, sports science |
| 11 | **Hard eligibility bar he cannot meet** | Security clearance (UK SC/DV, NATO SECRET), "only <nationality> need apply", "no visa sponsorship", "must be currently enrolled", "PhD required", "PhD from <specific region>", named-university filters, existing work permit required |

## 4b. PhD and doctoral positions — how to judge them

Othmane wants these. He has already applied to three Bosch PhDs and the Oldenburg PhD.

**ACCEPT** a doctoral post when it asks for an excellent master's degree and offers the
doctorate as the qualification you earn during the contract. Signals: "doctoral candidate",
"PhD position", "PhD student", "Doktorand", "the opportunity for doctoral qualification is
provided", a TV-L E13 or equivalent pay grade, a 3-to-4-year fixed term.

**REJECT** when the post requires a doctorate you must already hold. Signals: "PhD in X
required", "postdoctoral", "Research Associate" at a UK university (these normally mean a
completed PhD), "Senior Researcher".

**Six filter interactions specific to PhD posts — get these right or you will lose good ones:**

| Filter | What goes wrong | What to do |
|---|---|---|
| Internship / working student | German and Nordic PhD contracts are often **part-time on paper** (65%, 75%, "suitable for part-time"). The employment-type field may read Part-time or Contract | A part-time doctoral contract is **not** an internship. Do not reject on employment type alone for doctoral posts |
| 3+ years experience | Ads sometimes describe the *group's* track record, or ask for "several years" of a supervisor | Only count a years figure that applies to the applicant |
| Seniority level | LinkedIn often tags PhD posts "Entry level", but sometimes "Mid-Senior level" or "Internship" | Ignore the seniority field entirely for doctoral posts and judge from the qualifications text |
| No office city | University posts frequently list only the region | A named university with a known campus is an acceptable location even if the field says the region |
| Company name | The employer field is often wrong. The Oldenburg PhD was posted under **"Campusradio Oldenburg"**, not the University of Oldenburg | Read the body for the real institution and use that in the folder name and letter |
| Publications | Many ask for publications as an *advantage* | He has none. That is a disclosure in the gaps paragraph (paragraph 4), not a rejection, unless publications are listed as required |

**Deadlines matter more than for industry roles.** Doctoral posts have a hard application
deadline and a required document bundle, usually a single PDF containing CV, degree
certificates, and two academic referees with contact details, sent to a named address with a
reference code. Extract the deadline, the address, the reference code and the required
documents into the report for every accepted PhD post, because a missing certificate scan is
what actually loses these.

**Referees — SUPPLIED as of 2026-09-12, in `References.pdf` in the project root.**
Two signed academic reference letters, so name them in the closing paragraph (paragraph 5) rather than writing
"available on request":

- **Prof. Michele Lombardi**, Associate Professor, DISI, University of Bologna,
  Viale del Risorgimento 2, 40136 Bologna. `michele.lombardi2@unibo.it`. Advised his
  **master's thesis** and taught "AI in Industry". His letter says outright that Othmane
  "would make an excellent candidate for either an industrial position or a PhD program",
  which is the single most useful sentence available for a doctoral application.
- **Prof. Michele Boreale**, Professor, DISIA, University of Florence, Viale Morgagni 59,
  50134 Firenze. Supervised his **BSc project on Neural ODEs**. Department contact only:
  `disia@disia.unifi.it`, +39 055 2751599.

**Still open:** Boreale's *direct* email is not in the letter and must not be guessed. Most
PhD portals demand a personal referee address, so ask Othmane for it before submitting any
application that needs two contactable referees.

Useful fact recovered from the Boreale letter: his bachelor's project was on **Neural
Ordinary Differential Equations**. That is genuine and worth citing for continuous-depth or
implicit-representation topics.

## 5. No remote — standing requirement

Two independent checks, both needed:

1. **Body text** matching: fully remote · 100% remote · full-remote · work from anywhere ·
   remote-first · entirely remote · completely remote · remote position · remote role ·
   work remotely · telecommut · 100% home office · anywhere in the EU/Europe/world
2. **The LinkedIn location line itself** matching: remote · work from home · home-based.
   This is where LinkedIn usually marks it, e.g. "Germany (Remote)", and the body often misses it.

**Hybrid with a named office is KEPT.** A role that is 2-3 days in a stated city is not remote.
Some JDs only admit to being remote deep in the body, so keep watching for it while reading.

---

## 6. Method — step by step

### 6.1 Setup - DO NOT USE THE BROWSER FOR COLLECTION

**The `jobs-guest` endpoints are public. They need no login and no browser.** Verified
2026-09-12: plain Python `urllib` with a normal desktop User-Agent gets HTTP 200 from both
endpoints while logged out. The in-page `fetch()` the old instructions insisted on buys
nothing, and it costs everything, see below.

Run collection and JD fetching with `sweep_toolkit/collect.py` and
`sweep_toolkit/fetch_jds.py`. Both write to disk after every step and resume where they
stopped, so a crash costs one query rather than the whole run.

- Search endpoint: `jobs-guest/jobs/api/seeMoreJobPostings/search`
- JD endpoint: `jobs-guest/jobs/api/jobPosting/<id>`
- Time filter: `f_TPR=r86400` (last 24 hours)
- Required header: a desktop `User-Agent`. Without it LinkedIn answers 403.

**Why this changed.** On 2026-09-12 the whole sweep was run in the browser as previously
instructed and the MCP page silently reset to `about:blank` **twice**, taking all in-memory
state with it: 8,893 collected cards and about 55 minutes the first time. The page does this
on its own, not only on an `<a download>` click. Anything held only in `window` is lost
without warning. Keep the browser for reading awkward individual pages, nothing more.

### 6.2 Collect
- **Paginate to a 40-page cap per country/keyword query, not 12.** A 12-page cap silently
  truncates at 120 results and loses thousands of postings in Germany, UK, France and Canada.
- **Serialize every request with a 1400 ms minimum gap.** Parallel workers are *slower*:
  4 workers gave ~80% HTTP 429 and ~25 JDs/min. One serialized chain gives zero 429s and
  ~35 JDs/min. Budget ~45 minutes per 1,500 JDs.
- **Checkpoint to disk after every query.** `collect.py` writes `pm/cards.json` and
  `pm/collect_state.json` each time a query finishes, and restarts from `qdone`. This is the
  single most important property of the collector: see 6.1 for what happens without it.
- **Expect roughly 3,200 search pages and 60-90 minutes** for the full 429-query matrix.
  The UK, Germany, Canada and France are the heavy ones. Zero 429s at a 1400 ms gap.

### 6.3 Dedupe before fetching
Load `sweep_toolkit/seen_job_ids.json` (**26,049 ids as of 2026-09-11 evening**) and drop
every id already in it. `f_TPR=r86400` overlaps heavily between runs, so this is what stops
you re-reading and re-applying to the same jobs. Inject the small *skip* set into the browser,
not the large keep set. **Add every newly collected id back into the file at the end of the run.**

`sweep_toolkit/applied_job_ids.json` holds the **104 ids already applied to** (32 from the
2026-09-11 morning batch, 72 from the evening batch). Never build a second application for
one of these.

### 6.4 Title screen, then fetch
Screen titles for AI/ML/data/robotics relevance, **verify the browser-side and Python-side
screens agree** with a checksum (`sum(int(id)) % 1000000007`), then fetch every surviving JD.

### 6.5 Getting results out of the browser - no longer needed
Collection now runs in Python and writes straight to `pm/`, so there is nothing to extract.

Kept for the rare case where you must pull a payload out of a page: **do not** use the
page-side Blob plus `<a download>` click. On 2026-09-12 that click tore down the page context
and `download.saveAs()` failed with "Target page, context or browser has been closed", losing
the entire result set. Use `browser_evaluate` with its **`filename` parameter** instead: it
writes the returned value to that path under the working directory, with no navigation and no
download event. Note the file holds a JSON-encoded *string*, so `json.loads` twice.

### 6.6 Filter, screen, read
1. `filter.py <dir>` — hard filters → `survivors.json` + a counted rejection table
2. `shortlist_pm.py` — relevance and seniority screen → `shortlist.json` + `shortlist_dropped.json`
3. **Read `shortlist_dropped.json`**, not just the count. This is where regex bugs hide.
4. `dump_pm.py` — writes one review file per country with a requirements excerpt per role
5. **Read every shortlisted role individually** and decide accept or reject with a reason

### 6.7 Generate, compile, audit
1. Write `roles_*.py` files (schema in section 8)
2. `python gen4.py roles_X.py` — writes the LaTeX
3. `python compile_pm.py` — compiles and checks page counts
4. `python audit_pm.py` — checks 1 CV + 1 letter per folder, no em dashes, no unescaped
   LaTeX specials, no duplicate or previously-applied job ids
5. `python make_applications_md.py` — writes `APPLICATIONS.md` and `applications.csv`
6. Write `SWEEP_REPORT.md`

---

## 7. Output layout

```
Applications_24hSweep/<YYYY-MM-DD>[-Evening]/
    01_Company_RoleSlug_City_CC/
        CV_Company_RoleSlug.tex   + .pdf     (exactly 2 pages)
        CoverLetter_Company.tex   + .pdf     (exactly 1 page)
    02_...
    APPLICATIONS.md      master table: #, company, role, country, city,
                         work authorisation, LinkedIn link, folder
    applications.csv     same, with blank applied_on / status / notes columns
    SWEEP_REPORT.md      funnel, rejection counts, all links, eligibility flags,
                         notable rejections, and any defects found in the pipeline
```

Two runs in one day → use a `-Evening` suffix so the morning batch is untouched.

---

## 8. CV and cover letter rules

**Master CV:** `CvCompeteLatex.tex` in the project root. Every generated CV must carry:
1. Header: name, then `\large <role line>`, then phone + email, then the full URLs
   `linkedin.com/in/dardouriotto | github.com/OthmaneDardouri`. `\vspace{2pt}`, not `1pt`.
2. A `\section{Summary}` block directly after the header, before Experience.
   Tailor its opening role descriptor to the target job where that is honest.
3. **Acronyms spelled out alongside the short form** — "CAD/FEA (finite element analysis)",
   "natural language processing (NLP)", "retrieval-augmented generation (RAG)",
   "remaining useful life (RUL)", "Graph Neural Networks (GNNs)", "PyTorch Geometric (PyG)".
   This is deliberate ATS practice: both forms then match.
4. Skills labels: Programming Languages / AI \& ML Areas / GenAI \& LLM / ML/DL Frameworks /
   MLOps, Cloud \& DevOps / Spoken Languages.
5. **Exactly 4 projects**, chosen per JD.

**ATS optimisation:** `sweep_toolkit/ats.py` maps his *real* skills to the phrasings JDs use,
reorders the skills block so the JD's own words appear verbatim and first, and weights sections
by mention frequency. **It never adds a skill because a JD asks for it.**

**Absolute rules**
- **No em dashes (U+2014) anywhere.** LaTeX `--` for date ranges is fine.
- CV exactly 2 pages, cover letter exactly 1 page.
- Cover letter = 5 paragraphs (from 2026-10-02, user request): (1) the role and why it fits,
  (2) the concrete evidence with real numbers, (3) **the value he adds to this company**,
  (4) **the honest gaps**, (5) eligibility and close.
- **Paragraph 3, value to the company, is not optional.** Two or three sentences saying what
  he would concretely do for *this* team, tied to something specific in the JD (their product,
  their problem, the stack they named, the stage they are at). Say what he can take on and what
  it gives them, e.g. "I can take the RAG and evaluation work on Mensura's document features
  off the senior engineers' plate from the first weeks, so prototypes reach users sooner."
  Rules: only promise things his real experience supports; no invented numbers or forecasts
  ("I will cut your costs by 30%" is banned); no generic filler ("I am a hard worker", "I am
  passionate about AI"). If you cannot name something specific, the letter is not tailored yet.
- Paragraph 4 is not optional either. Name every requirement he does not meet — missing years,
  missing tools, missing domain, visa need, language he does not speak.
- Keep the letter to exactly 1 page: with five paragraphs, keep each one to 2–4 sentences.
- **Phrase every gap as "not applied professionally", never as "don't know".** Write
  "I have not applied X professionally" / "I have not used X in a professional capacity" /
  "my work with X has been academic or personal rather than professional". Do **not** write
  "I have no experience with X", "I don't know X", "X would be new to me", or "I would be
  learning that from the ground up". Same honest disclosure, same gap named plainly, just
  framed around professional application rather than implying ignorance of the subject.
- Italian-language JD → Italian letter (`'lang': 'it'`). Otherwise English.

**Role entry schema for `roles_*.py`:**
```python
{
 'folder': '01_Company_RoleSlug_City_CC',
 'co_slug': 'Company', 'role_slug': 'RoleSlug', 'lang': 'en',   # or 'it'
 'jd_id': '4463977071',
 'roleline': 'AI / Machine Learning Engineer',                  # header line
 'toyota':   ['gnn', 'features', 'cv', 'spotweld'],             # ordered by JD relevance
 'esa':      ['rag', 'metrics', 'research', 'comm', 'lead'],
 'projects': ['langgraph', 'hpc_llm', 'anomaly', 'edge'],       # exactly 4
 'salutation': EN_HI, 'signoff': EN_BYE,                        # or IT_HI / IT_BYE
 'letter': [r"para 1 fit", r"para 2 evidence", r"para 3 value to company",
            r"para 4 gaps", r"para 5 close"],
}
```

`gen4.py` auto-escapes bare `&`, `#`, `%` and `_` in the letter text and role line, so you can
write normal prose. It resolves `jd_id` to the JD body from `jds.json` for ATS matching.

---

## 9. Known pitfalls — do not rediscover these

**Filter defects 1-6 were FIXED on 2026-09-12** and are regression-tested by an 18-case
suite (see `SWEEP_REPORT.md` for that run). They are kept here so you recognise them if
they ever come back, not as work to redo:

1. **Never wrap a whole regex alternation in `\b(...)\b`.** The trailing boundary kills every
   prefix pattern: `data scien` stops matching "Data Scientist", `robotic` stops matching
   "Robotics Engineer", `autonom` stops matching "Autonomous". Put boundaries on individual
   alternatives only. This silently dropped 9 relevant roles on 2026-09-11.
2. **The "nice to have" suppressor is defeatable.** The ±150-character clamp lets an adjacent
   parenthetical cancel a real bar: `"(PhD is a plus).5+ years of experience"` wiped out a
   5-year requirement. Clamp to a sentence boundary, not a character count.
3. **Years written as words pass untouched.** "approximately three to five years", "~3-6 years".
4. **Internship detection reads the wrong field.** It checks `Employment type`; LinkedIn
   sometimes puts it in `Seniority level` (Hatch Sydney: type Contract, seniority Internship).
5. **`CITYLESS` does not know regions or provinces.** Add Île-de-France, North Holland,
   Ontario, England, Greater London, and similar.
6. **Language detector gaps.** Stopword frequency over Latin-script words misses Cyrillic
   (a Russian JD scored as English) and mixed Swedish/English bodies. Add a Cyrillic check.
7. **The suppressor also fires on same-sentence "ideally" that softens a different clause.**
   Found 2026-09-14, Boyum IT (Denmark): "At least 3+ years of software development
   experience, ideally in backend or software engineering" — "ideally" is right there in
   the same sentence as the years figure, so the suppressor correctly finds it and wrongly
   cancels a real 3-year bar. But that "ideally" softens which *specialisation* counts, not
   whether 3 years is required at all. This is different from defect 2 above (that one is a
   clamp-distance problem across sentences; this one is "ideally" attached to the wrong noun
   phrase within one sentence). Matching a soft-word anywhere in the sentence is not enough;
   the suppressor needs to check what the soft-word is actually modifying, which the current
   regex approach cannot do. Caught only by pulling the full JD text with `req.py` before
   writing the letter — the hard filter and the shortlist screen both missed it.

**Defect 7, found 2026-09-12 and fixed: a years figure is often the CONTRACT LENGTH.**
"TV-L E13, 3 years" and "a 4 year fixed-term appointment" were being read as a 3+ year
experience bar, which throws away exactly the good German and Nordic doctoral posts section 4b
tells you to protect. `filter.py` now measures the distance from the number to the nearest
experience word and to the nearest duration word (`contract`, `fixed-term`, `TV-L`, `stipend`,
`appointment`, ...) and discards the hit when the duration word is closer.

**Also fixed 2026-09-12:** `filter.py` now actually implements hard filter 11 (security
clearance, no-sponsorship, right-to-work outside the EU, must-be-enrolled, completed-PhD
required) instead of leaving it to the manual read, and tags every doctoral post with
`is_doc` so 4b's exemptions apply automatically.

**Defect 8, found 2026-09-12 and fixed: a mention of postdocs is not a requirement.**
The completed-PhD check rejected TU Delft's genuine "PhD Position on the Impact of Extreme
Events on Structures" because the advert boasts the faculty has "more than 100 PhD candidates
and postdoctoral researchers". The test is now split: once `is_doc` is true, only a
requirement phrasing counts ("completed PhD", "must hold a PhD", "PhD is required"), never
the existence of postdocs. Fixing it also *added* two correct rejections it had been missing
("You have a PhD in Computer Science", "You hold a PhD degree in food physics").

**Five gaps STILL OPEN in `filter.py` as of 2026-09-12.** All five were caught by reading,
so nothing was lost, but automate them next time:

1. **A bare requirement with no signal word.** SAP's "What You Bring - PhD in Computer
   Science, Artificial Intelligence, physics, mathematics" is not matched, because nothing
   says "required" or "must hold". Consider treating a degree noun inside a
   requirements/qualifications heading as a requirement by position.
2. **Nationality restrictions beyond the usual shape.** The Oldenburg NaviSense doctoral post
   is open only to applicants whose nationality *and* degree come from a "resource
   constrained country" and who have not lived in a high-income country for over a year.
   Othmane is excluded. No pattern covers this.
3. **`Co op` written with a space.** Ericsson's "Co op Agentic AI Development" is a student
   placement and slipped the internship filter, which only has `co-op` hyphenated.
4. **A years figure with no experience word within 130 characters.** Observe.AI's "3+ years
   in conversational AI, solution engineering, or ..." was missed because the nearest
   `hands-on`/`experience` token sits further away in a long bullet.
5. **"final year of study".** Susquehanna's graduate scheme wants "a master's or bachelor's
   student in their final year of study". His master's is finished, so he is ineligible, but
   the must-be-currently-enrolled pattern does not match that phrasing.

**LaTeX / tooling gotchas:**
- Bare `&`, `#`, `%`, `_` in prose break pdflatex. `gen4.py` handles it; anything hand-written
  does not.
- pdflatex hard-wraps log lines at ~79 chars, so `"(2 pages"` can split across a newline.
  Flatten the log before matching the page count or long filenames report `pages=None`.
- Do **not** write Python with non-ASCII regexes through a bash heredoc — the escaping mangles
  backslashes (`\\b` became a literal backspace once). Use the Write tool for those files.
  **This bit again on 2026-09-12**: a heredoc patch turned `\\b` into a real 0x08 byte, which
  is invisible in a diff and silently broke the regex. If you must patch through the shell,
  check afterwards with `python -c "print(open(f,encoding='utf-8').read().count(chr(8)))"`.
  Use the Write or Edit tool for anything containing escapes.
- `%` in a LaTeX template collides with Python `%`-formatting. Use `.replace('%(TOKEN)s', ...)`.
- Windows console is cp1252: set `PYTHONIOENCODING=utf-8` and
  `sys.stdout.reconfigure(encoding='utf-8', errors='replace')`.

**Duplicate postings.** The same role is often advertised in several cities or through several
agencies (Tibber ×3, Polar ×4, Atlas Copco ×3, hedgehog lab ×4, Harnham ×5, Cohere ×8,
Envitia ×4). **Build one application per real role**, pick the best-located posting, and say
in the report which duplicates you collapsed.

---

## 10. Files in the project

| Path | What it is |
|---|---|
| `CvCompeteLatex.tex` | Master CV v2 — the source of truth for layout and content |
| `ats_keyword_matcher.py` | ATS matcher (same as `sweep_toolkit/ats.py`) |
| `sweep_toolkit/seen_job_ids.json` | **26,049 job ids already collected** — dedupe against this |
| `sweep_toolkit/applied_job_ids.json` | **104 job ids already applied to** — never re-apply |
| `sweep_toolkit/filter.py` | Hard filters (has the open defects in section 9) |
| `sweep_toolkit/shortlist_pm.py` | Relevance + seniority screen |
| `sweep_toolkit/dump_pm.py` | Per-country review files for reading |
| `sweep_toolkit/gen4.py` | CV + letter generator (v2 master, ATS, LaTeX escaping) |
| `sweep_toolkit/compile_pm.py` | pdflatex driver + page-count check |
| `sweep_toolkit/audit_pm.py` | Output audit |
| `sweep_toolkit/make_applications_md.py` | Builds `APPLICATIONS.md` + `applications.csv` |
| `sweep_toolkit/peek.py` | Prints a JD body by id, for reading borderline roles |
| `sweep_toolkit/roles_pm1-4.py` | The 72 role entries from 2026-09-11 evening — worked examples |
| `Applications_24hSweep/2026-09-10/` | 67 applications |
| `Applications_24hSweep/2026-09-11/` | 32 applications |
| `Applications_24hSweep/2026-09-11-Evening/` | 72 applications |

**Paths to update in `gen4.py` and `compile_pm.py` each run:** `OUT_ROOT` and `ROOT` both point
at `Applications_24hSweep\2026-09-11-Evening`. Change them to the new date folder.

---

## 11. What to report at the end

1. **Funnel table**: collected → already seen → new → title-screened → JDs fetched → passed
   hard filters → shortlisted → read → accepted.
2. **Counted rejection table**, every reason with a number.
3. **Every accepted role** with company, exact role title, country, city, LinkedIn link and
   output folder.
4. **Eligibility flags** — which roles need sponsorship or a visa, and confirmation that each
   cover letter says so.
5. **Notable rejections** and the specific reason, especially anything that looked attractive.
6. **Any defect you found in your own pipeline**, stated plainly. Do not bury it.
7. **Any duplicate postings you collapsed** and which one you picked.
8. **A separate PhD section**, listing every accepted doctoral post with its **application
   deadline, submission email or portal, reference code, and required document bundle**.
   Sort it by deadline, soonest first, so nothing expires unnoticed.
