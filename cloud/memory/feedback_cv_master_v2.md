---
name: feedback-cv-master-v2
description: "From 2026-09-11, draft all new CVs from the updated CvCompeteLatex.tex which has a role line, a Summary section and spelled-out acronyms"
metadata: 
  node_type: memory
  type: feedback
  originSessionId: e01815c6-56a1-4f80-9c0c-4b27249428c1
  modified: 2026-09-11T10:59:38.584Z
---

Othmane updated `C:\Users\othma\Documents\JobSearching\CvCompeteLatex.tex` on 2026-09-11 and asked that
**all new CVs be drafted from it, including the initial Summary**. Five things changed versus the older
master, and every generated CV must now carry them:

1. **Header** gains a role line and a reformatted contact block:
   name, then `\large AI / Machine Learning Engineer`, then phone + email on one line, then
   `linkedin.com/in/dardouriotto | github.com/OthmaneDardouri` (full URLs as visible text, not the words
   "LinkedIn"/"GitHub"). `\vspace{2pt}` between lines, not `1pt`.
2. **A `\section{Summary}` block sits directly after the header**, before Experience. Default text is in
   the master. Tailor its opening to the target role where honest, keep the ESA/Toyota + MSc facts.
3. **Acronyms are spelled out alongside the short form** in bullets, e.g. "CAD/FEA (finite element
   analysis)", "operational spacecraft telemetry (time series)", "machine learning (ML)", "natural
   language processing (NLP)", "retrieval-augmented generation (RAG)", "remaining useful life (RUL)".
   This is deliberate ATS practice: both the acronym and the full phrase then match.
4. **Skills section labels renamed**: Programming Languages / AI \& ML Areas / GenAI \& LLM /
   ML/DL Frameworks / MLOps, Cloud \& DevOps / Spoken Languages. Terms inside also carry the
   spelled-out-plus-acronym form, e.g. "Graph Neural Networks (GNNs)", "PyTorch Geometric (PyG)".
5. **Project bullets expanded** (the HPC Leonardo entry now has 4 bullets and spells out LLMs and HPC).

A verbatim copy of the header+summary block is kept at `scratchpad/master_header_summary.tex`, and the
whole master at `scratchpad/master_cv_v2.tex`. The generator is `scratchpad/gen2.py`; ATS keyword
matching lives in `C:\Users\othma\Documents\JobSearching\ats_keyword_matcher.py` (see
[[reference-linkedin-sweep-mechanics]]). Existing rules still apply: never invent skills, no em dashes,
4 projects per CV, flag real gaps honestly ([[feedback-cv-tailoring-rules]]).
