# -*- coding: utf-8 -*-
"""Generate tailored CV + cover letter .tex files from the master CvCompeteLatex.tex
conventions. Content per role comes from a roles JSON file."""
import json, os, sys, io, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ats

OUT_ROOT = r"C:\Users\othma\Documents\JobSearching\Applications_24hSweep\2026-12-06"

CV_PREAMBLE = r"""%-------------------------
% Resume in Latex
% Author : Othmane Dardouri
%------------------------

\documentclass[letterpaper,12pt]{article}

\usepackage{latexsym}
\usepackage[empty]{fullpage}
\usepackage{titlesec}
\usepackage{marvosym}
\usepackage[usenames,dvipsnames]{color}
\usepackage{verbatim}
\usepackage{enumitem}
\usepackage[hidelinks]{hyperref}
\usepackage{fancyhdr}
\usepackage[%(BABEL)s]{babel}
\usepackage{tabularx}
\input{glyphtounicode}

\pagestyle{fancy}
\fancyhf{}
\fancyfoot{}
\renewcommand{\headrulewidth}{0pt}
\renewcommand{\footrulewidth}{0pt}

\addtolength{\oddsidemargin}{-0.5in}
\addtolength{\evensidemargin}{-0.5in}
\addtolength{\textwidth}{1in}
\addtolength{\topmargin}{-.5in}
\addtolength{\textheight}{1.0in}

\urlstyle{same}
\raggedbottom
\raggedright
\setlength{\tabcolsep}{0in}

\titleformat{\section}{
  \vspace{-4pt}\scshape\raggedright\large
}{}{0em}{}[\color{black}\titlerule \vspace{-5pt}]

\pdfgentounicode=1

\newcommand{\resumeItem}[1]{
  \item\small{
    {#1 \vspace{-2pt}}
  }
}

\newcommand{\resumeSubheading}[4]{
  \vspace{-2pt}\item
    \begin{tabular*}{0.97\textwidth}[t]{l@{\extracolsep{\fill}}r}
      \textbf{#1} & #2 \\
      \textit{\small#3} & \textit{\small #4} \\
    \end{tabular*}\vspace{-7pt}
}

\newcommand{\resumeSubSubheading}[2]{
    \item
    \begin{tabular*}{0.97\textwidth}{l@{\extracolsep{\fill}}r}
      \textit{\small#1} & \textit{\small #2} \\
    \end{tabular*}\vspace{-7pt}
}

\newcommand{\resumeProjectHeading}[2]{
    \item
    \begin{tabular*}{0.97\textwidth}{l@{\extracolsep{\fill}}r}
      \small#1 & #2 \\
    \end{tabular*}\vspace{-7pt}
}

\newcommand{\resumeSubItem}[1]{\resumeItem{#1}\vspace{-4pt}}

\renewcommand\labelitemii{$\vcenter{\hbox{\tiny$\bullet$}}$}

\newcommand{\resumeSubHeadingListStart}{\begin{itemize}[leftmargin=0.15in, label={}]}
\newcommand{\resumeSubHeadingListEnd}{\end{itemize}}
\newcommand{\resumeItemListStart}{\begin{itemize}}
\newcommand{\resumeItemListEnd}{\end{itemize}\vspace{-5pt}}

%-------------------------------------------
\begin{document}

\begin{center}
    \textbf{\Huge \scshape Othmane Dardouri} \\ \vspace{2pt}
    \large ROLELINE_TOKEN \\ \vspace{2pt}
    \small +39 327 398 8788 $|$
    \href{mailto:othmane.dardouri2@gmail.com}{\underline{othmane.dardouri2@gmail.com}} \\
    \href{https://www.linkedin.com/in/dardouriotto}{\underline{linkedin.com/in/dardouriotto}} $|$
    \href{https://www.github.com/OthmaneDardouri}{\underline{github.com/OthmaneDardouri}}
\end{center}
"""

LETTER_PREAMBLE = r"""%-------------------------
% Cover Letter in Latex
% Author : Othmane Dardouri
%------------------------

\documentclass[letterpaper,11pt]{article}

\usepackage[empty]{fullpage}
\usepackage[usenames,dvipsnames]{color}
\usepackage[hidelinks]{hyperref}
\usepackage[%(BABEL)s]{babel}
\input{glyphtounicode}

\pagestyle{empty}

\addtolength{\oddsidemargin}{-0.5in}
\addtolength{\evensidemargin}{-0.5in}
\addtolength{\textwidth}{1in}
\addtolength{\topmargin}{-.7in}
\addtolength{\textheight}{1.4in}

\urlstyle{same}
\raggedbottom
\raggedright
\setlength{\parindent}{0pt}
\setlength{\parskip}{10pt}

\pdfgentounicode=1

\begin{document}

\begin{center}
    \textbf{\Large \scshape Othmane Dardouri} \\ \vspace{1pt}
    \small +39 327 398 8788 $|$
    \href{mailto:othmane.dardouri2@gmail.com}{\underline{othmane.dardouri2@gmail.com}} $|$
    \href{https://www.linkedin.com/in/dardouriotto}{\underline{LinkedIn}} $|$
    \href{https://www.github.com/OthmaneDardouri}{\underline{GitHub}}
\end{center}

\vspace{10pt}

"""

# ---------------------------------------------------------------- experience
# 2026-12-06: current job (master CV updated). Numbers confirmed by the user ("the target thing is old").
COESIA = {
 'en': {
  'anomaly': r"Built \textbf{ML anomaly detection on real-time machine telemetry} for \textbf{predictive maintenance}, detecting \textbf{40\%} of unplanned stops in advance.",
  'dotnet': r"Shipped end-to-end maintenance-planning features in \textbf{C\# / .NET 10}, \textbf{EF Core} and \textbf{Angular}, cutting plan preparation time by \textbf{50\%}.",
  'micro': r"Developed \textbf{event-driven microservices} (\textbf{RabbitMQ}, \textbf{PostgreSQL}) deployed via \textbf{GitHub Actions} and \textbf{Helm} on \textbf{Kubernetes (AWS EKS)}.",
  'agentic': r"Delivered features with an \textbf{agentic AI workflow} (Claude Code, MCP) and improved the team's \textbf{AI coding framework}, reaching \textbf{30+} backlog items per sprint.",
 },
 'it': {
  'anomaly': r"Sviluppato \textbf{anomaly detection ML su telemetria macchina in tempo reale} per la \textbf{manutenzione predittiva}, anticipando il \textbf{40\%} dei fermi non pianificati.",
  'dotnet': r"Realizzato funzionalit\`a end-to-end di pianificazione della manutenzione in \textbf{C\# / .NET 10}, \textbf{EF Core} e \textbf{Angular}, riducendo del \textbf{50\%} i tempi di preparazione dei piani.",
  'micro': r"Sviluppato \textbf{microservizi event-driven} (\textbf{RabbitMQ}, \textbf{PostgreSQL}) rilasciati tramite \textbf{GitHub Actions} e \textbf{Helm} su \textbf{Kubernetes (AWS EKS)}.",
  'agentic': r"Consegnato funzionalit\`a con un \textbf{workflow di AI agentica} (Claude Code, MCP) e migliorato il \textbf{framework di AI coding} del team, arrivando a \textbf{30+} elementi di backlog per sprint.",
 },
}
COESIA_HEAD = {
 'en': ('Coesia', 'Bologna, Italy', 'Software Engineer, AI Solutions', 'Oct 2026 - Present'),
 'it': ('Coesia', 'Bologna, Italia', 'Software Engineer, AI Solutions', 'Ott 2026 - oggi'),
}

TOYOTA = {
 'en': {
  'spotweld': r"Automated the creation of spotwelds in both \textbf{3D} and \textbf{2D} \textbf{CAD/FEA} models, including converting existing 2D spotweld definitions into 3D, streamlining structural simulation preparation.",
  'cv': r"Built a \textbf{computer vision} pipeline to detect strain-relevant corners and edges on a car B-pillar component, using \textbf{multi-scale dihedral-angle-based corner detection} with node correction.",
  'gnn': r"Researched and evaluated candidate \textbf{graph neural network (GNN)} architectures to identify the most suitable approach for predicting structural values directly on car mesh geometry.",
  'features': r"Engineered \textbf{rotation-invariant} per-node geometric features (dihedral angle, neighbouring triangle area) for the selected approach; results were constrained by a small sample of cars relative to mesh size and complexity.",
 },
 'it': {
  'spotweld': r"Automatizzato la creazione di punti di saldatura in modelli \textbf{CAD/FEA} \textbf{3D} e \textbf{2D}, inclusa la conversione di definizioni 2D esistenti in 3D, semplificando la preparazione delle simulazioni strutturali.",
  'cv': r"Realizzato una pipeline di \textbf{computer vision} per individuare spigoli e bordi rilevanti per la deformazione su un montante B di autovettura, con \textbf{corner detection multi-scala basata sull'angolo diedro} e correzione dei nodi.",
  'gnn': r"Studiato e valutato architetture di \textbf{graph neural network (GNN)} per identificare l'approccio pi\`u adatto alla previsione di valori strutturali direttamente sulla geometria a mesh dell'auto.",
  'features': r"Progettato feature geometriche per nodo \textbf{invarianti alla rotazione} (angolo diedro, area dei triangoli adiacenti), lavorando con sistemi di riferimento e trasformazioni geometriche su \textbf{mesh 3D}.",
 },
}

ESA = {
 'en': {
  'research': r"Conducted applied research on AI systems for operational spacecraft telemetry (time series) and knowledge extraction, combining machine learning (ML), natural language processing (NLP), and structured data processing in real-world settings.",
  'rag': r"Designed and evaluated AI prototypes and live systems, including \textbf{RAG-based workflows} and \textbf{anomaly detection}, reducing reporting time by \textbf{70\%}.",
  'lead': r"Led a team of interns on a Prognostics and Health Management (PHM) system, defining guidelines and requirements for complementary modules including \textbf{RUL estimation}, \textbf{fault classification}, and \textbf{root cause analysis}.",
  'metrics': r"Derived rigorous insights from joint projects with technical stakeholders, improving precision from \textbf{94.3\% to 98.1\%} and reducing false alarms by \textbf{22\%}.",
  'comm': r"Communicated results through presentations, technical documentation, and regular collaboration with interdisciplinary teams.",
 },
 'it': {
  'research': r"Condotto ricerca applicata su sistemi di AI per telemetria operativa ed estrazione di conoscenza, combinando ML, NLP ed elaborazione di dati strutturati in contesti reali.",
  'rag': r"Progettato e valutato prototipi e sistemi AI in produzione, inclusi \textbf{workflow basati su RAG} e \textbf{anomaly detection}, riducendo i tempi di reporting del \textbf{70\%}.",
  'lead': r"Guidato un team di tirocinanti su un sistema di Prognostics and Health Management (PHM), definendo linee guida e requisiti per moduli complementari tra cui \textbf{stima della RUL}, \textbf{classificazione dei guasti} e \textbf{root cause analysis}.",
  'metrics': r"Ricavato analisi rigorose da progetti congiunti con stakeholder tecnici, portando la precision dal \textbf{94,3\% al 98,1\%} e riducendo i falsi allarmi del \textbf{22\%}.",
  'comm': r"Comunicato i risultati tramite presentazioni, documentazione tecnica e collaborazione continua con team interdisciplinari.",
 },
}

EDU = {
 'en': r"""\resumeSubheading
    {University of Bologna}{Bologna, Italy}
    {Master of Engineering in Artificial Intelligence}{Oct 2023 - Jul 2026}
    \resumeItemListStart
      \resumeItem{Final grade: 110/110 with honours; GPA: 4.0/4.0. First-place merit-based scholarship among 200+ students; thesis abroad scholarship selected among 500+ students.}
    \resumeItemListEnd

  \resumeSubheading
    {University of Florence}{Florence, Italy}
    {Bachelor of Science in Computer Science}{Oct 2020 - Oct 2023}
    \resumeItemListStart
      \resumeItem{Final grade: 110/110 with honours; GPA: 4.0/4.0.}
    \resumeItemListEnd""",
 'it': r"""\resumeSubheading
    {Universit\`a di Bologna}{Bologna, Italia}
    {Laurea Magistrale in Artificial Intelligence}{Ott 2023 - Lug 2026}
    \resumeItemListStart
      \resumeItem{Voto finale: 110/110 con lode; GPA: 4.0/4.0. Borsa di studio al merito, primo posto su oltre 200 studenti; borsa per tesi all'estero selezionata tra oltre 500 studenti.}
    \resumeItemListEnd

  \resumeSubheading
    {Universit\`a di Firenze}{Firenze, Italia}
    {Laurea Triennale in Informatica}{Ott 2020 - Ott 2023}
    \resumeItemListStart
      \resumeItem{Voto finale: 110/110 con lode; GPA: 4.0/4.0.}
    \resumeItemListEnd""",
}

# ---------------------------------------------------------------- projects
PROJECTS = {
 'galileo': {
   'en': (r"\textbf{Anomaly Detection for Galileo GNSS Atomic Clocks (MSc Thesis, ESA/ESOC)} $|$ \emph{Python, PyTorch, Time Series}", [
     r"Built a semi-supervised Dense Autoencoder to detect anomalies in atomic clock telemetry from \textbf{31 Galileo spacecraft} across 2020-2025.",
     r"Reached a mean per-satellite \textbf{F1 of 0.94}, with careful threshold selection and per-satellite evaluation on heavily imbalanced data.",
     r"Flagged previously undocumented anomalies that were later confirmed as genuine by ESTEC engineers.",
   ]),
   'it': (r"\textbf{Anomaly Detection sugli Orologi Atomici Galileo (Tesi Magistrale, ESA/ESOC)} $|$ \emph{Python, PyTorch, Serie Temporali}", [
     r"Realizzato un Dense Autoencoder semi-supervisionato per individuare anomalie nella telemetria degli orologi atomici di \textbf{31 satelliti Galileo} dal 2020 al 2025.",
     r"Raggiunto un \textbf{F1 medio per satellite di 0,94}, con selezione accurata delle soglie e valutazione per singolo satellite su dati fortemente sbilanciati.",
     r"Individuato anomalie non documentate in precedenza, poi confermate come reali dagli ingegneri ESTEC.",
   ]),
 },
 'hpc_llm': {
   'en': (r"\textbf{LLM Reasoning and Planning on HPC Leonardo @ Cineca} $|$ \emph{Python, PyTorch, LLaMA, Linux}", [
     r"Designed and evaluated modular reasoning setups with memory, chain-of-thought prompting, and tool-use patterns.",
     r"Automated experiment orchestration and log collection on distributed GPU infrastructure to keep experiments reproducible.",
     r"Applied optimization strategies including prompt tuning, quantization, and model routing to reduce inference cost.",
   ]),
   'it': (r"\textbf{Reasoning e Planning con LLM su HPC Leonardo @ Cineca} $|$ \emph{Python, PyTorch, LLaMA, Linux}", [
     r"Progettato e valutato configurazioni modulari di reasoning con memoria, prompting chain-of-thought e uso di strumenti esterni.",
     r"Automatizzato l'orchestrazione degli esperimenti e la raccolta dei log su infrastruttura GPU distribuita per garantire riproducibilit\`a.",
     r"Applicato strategie di ottimizzazione tra cui prompt tuning, quantizzazione e model routing per ridurre il costo di inferenza.",
   ]),
 },
 'langgraph': {
   'en': (r"\textbf{Agentic Research Assistant with LangGraph} $|$ \emph{Python, FastAPI, Docker}", [
     r"Designed a multi-step workflow with tool use, retries, and memory across turns to support more reliable task execution.",
     r"Built structured retrieval and classification flows over mixed data sources to turn messy inputs into usable outputs.",
     r"Added tracing, latency tracking, and quality monitoring to support debugging and iteration in production-like settings.",
   ]),
   'it': (r"\textbf{Assistente di Ricerca Agentico con LangGraph} $|$ \emph{Python, FastAPI, Docker}", [
     r"Progettato un workflow multi-step con uso di strumenti, retry e memoria tra i turni per un'esecuzione dei task pi\`u affidabile.",
     r"Costruito flussi strutturati di retrieval e classificazione su fonti dati eterogenee per trasformare input disordinati in output utilizzabili.",
     r"Aggiunto tracing, misurazione della latenza e monitoraggio della qualit\`a per il debug e l'iterazione in contesti simili alla produzione.",
   ]),
 },
 'anomaly': {
   'en': (r"\textbf{Industrial-Scale Visual Anomaly Detection} $|$ \emph{Python, PyTorch, Computer Vision}", [
     r"Engineered an end-to-end ML pipeline from preprocessing and model training through evaluation and deployment.",
     r"Compared FastFlow and PatchCore to achieve AUROC $>$ 97\%, analyzing accuracy, inference speed, and false-positive trade-offs.",
     r"Built monitoring and drift detection layers to support reliable model behavior after deployment.",
   ]),
   'it': (r"\textbf{Visual Anomaly Detection su Scala Industriale} $|$ \emph{Python, PyTorch, Computer Vision}", [
     r"Realizzato una pipeline ML end-to-end dal preprocessing e training fino a valutazione e deployment.",
     r"Confrontato FastFlow e PatchCore raggiungendo un AUROC $>$ 97\%, analizzando accuratezza, velocit\`a di inferenza e falsi positivi.",
     r"Costruito livelli di monitoraggio e drift detection per un comportamento affidabile dopo il rilascio.",
   ]),
 },
 'vlqa': {
   'en': (r"\textbf{Vision-Language QA System for Industrial Inspection} $|$ \emph{CLIP, BLIP-2, FastAPI, Docker}", [
     r"Developed a vision-language pipeline enabling natural language querying over industrial images using CLIP and BLIP-2.",
     r"Implemented cross-modal retrieval to match textual queries with relevant visual regions, reaching 89\% Top-1 retrieval accuracy.",
     r"Built a QA system that returned grounded visual explanations with attention heatmaps for defect analysis.",
   ]),
   'it': (r"\textbf{Sistema di QA Vision-Language per Ispezione Industriale} $|$ \emph{CLIP, BLIP-2, FastAPI, Docker}", [
     r"Sviluppato una pipeline vision-language per interrogare immagini industriali in linguaggio naturale con CLIP e BLIP-2.",
     r"Implementato retrieval cross-modale per associare query testuali alle regioni visive rilevanti, con 89\% di accuratezza Top-1.",
     r"Costruito un sistema di QA con spiegazioni visive ancorate tramite mappe di attenzione per l'analisi dei difetti.",
   ]),
 },
 'transformer_music': {
   'en': (r"\textbf{Transformer-Based Music Recommendation} $|$ \emph{Transformer, TensorFlow}", [
     r"Designed and trained a Transformer model on large playlist sequence data to predict temporal song ordering.",
     r"Outperformed LSTM and GRU baselines with BLEU = 0.76 (+18\%), showing better handling of long-range dependencies.",
     r"Ran ablation studies on attention mechanisms, positional encodings, and sequence window sizes.",
   ]),
   'it': (r"\textbf{Sistema di Raccomandazione Musicale con Transformer} $|$ \emph{Transformer, TensorFlow}", [
     r"Progettato e addestrato un modello Transformer su grandi sequenze di playlist per prevedere l'ordinamento temporale dei brani.",
     r"Superato le baseline LSTM e GRU con BLEU = 0,76 (+18\%), gestendo meglio le dipendenze a lungo raggio.",
     r"Condotto ablation study su meccanismi di attenzione, positional encoding e dimensione della finestra.",
   ]),
 },
 'gptneo': {
   'en': (r"\textbf{Scientific Title Generation with GPT-Neo} $|$ \emph{Python, SQL, FastAPI, Data Engineering}", [
     r"Built a Python pipeline for 250k+ scientific metadata entries, including cleaning, normalization, and evaluation-set construction.",
     r"Designed reproducible preprocessing and validation workflows to support reliable downstream model training and analysis.",
     r"Deployed inference through a FastAPI microservice with structured logging and validation checks.",
   ]),
   'it': (r"\textbf{Generazione di Titoli Scientifici con GPT-Neo} $|$ \emph{Python, SQL, FastAPI, Data Engineering}", [
     r"Costruito una pipeline Python su oltre 250.000 record di metadati scientifici, con pulizia, normalizzazione e costruzione dei set di valutazione.",
     r"Progettato workflow riproducibili di preprocessing e validazione a supporto di training e analisi affidabili.",
     r"Rilasciato l'inferenza tramite un microservizio FastAPI con logging strutturato e controlli di validazione.",
   ]),
 },
 'product_recog': {
   'en': (r"\textbf{AI-Powered Product Recognition System} $|$ \emph{Python, OpenCV, CNNs}", [
     r"Developed a product recognition pipeline comparing traditional feature-based methods such as SIFT with convolutional neural network approaches.",
     r"Evaluated the impact of deep learning on accuracy, robustness, and scalability under realistic visual variation.",
     r"Analyzed the performance gains of learned features over handcrafted descriptors in a computer vision workflow.",
   ]),
   'it': (r"\textbf{Sistema di Riconoscimento Prodotti con AI} $|$ \emph{Python, OpenCV, CNN}", [
     r"Sviluppato una pipeline di riconoscimento prodotti confrontando metodi classici basati su feature come SIFT con approcci a reti convoluzionali.",
     r"Valutato l'impatto del deep learning su accuratezza, robustezza e scalabilit\`a in condizioni di variabilit\`a visiva realistica.",
     r"Analizzato i guadagni prestazionali delle feature apprese rispetto ai descrittori progettati a mano.",
   ]),
 },
 'edge': {
   'en': (r"\textbf{Real-Time Edge Defect Detection} $|$ \emph{Python, PyTorch, ONNX}", [
     r"Trained a compact vision model for defect detection and optimized it for edge deployment using ONNX export and quantization.",
     r"Benchmarked latency, memory footprint, and accuracy across configurations to evaluate performance in constrained environments.",
     r"Packaged the pipeline into a reproducible deployment workflow for real-time inspection use cases.",
   ]),
   'it': (r"\textbf{Rilevamento Difetti in Tempo Reale su Edge} $|$ \emph{Python, PyTorch, ONNX}", [
     r"Addestrato un modello di visione compatto per il rilevamento difetti e ottimizzato per il deployment su edge con export ONNX e quantizzazione.",
     r"Misurato latenza, occupazione di memoria e accuratezza su diverse configurazioni in ambienti con risorse limitate.",
     r"Impacchettato la pipeline in un workflow di deployment riproducibile per l'ispezione in tempo reale.",
   ]),
 },
 'retail': {
   'en': (r"\textbf{Data Pipeline for Retail Analytics} $|$ \emph{Python, SQL, Docker}", [
     r"Built an end-to-end data pipeline for large structured datasets, including cleaning, transformation, validation, and loading.",
     r"Designed reproducible preprocessing workflows and SQL-based aggregation logic to support reliable reporting.",
     r"Containerized the pipeline to keep execution consistent across environments and simplify deployment.",
   ]),
   'it': (r"\textbf{Data Pipeline per Retail Analytics} $|$ \emph{Python, SQL, Docker}", [
     r"Costruito una pipeline dati end-to-end su grandi dataset strutturati, con pulizia, trasformazione, validazione e caricamento.",
     r"Progettato workflow di preprocessing riproducibili e logica di aggregazione in SQL a supporto di reporting affidabile.",
     r"Containerizzato la pipeline per un'esecuzione coerente tra ambienti e un deployment pi\`u semplice.",
   ]),
 },
 'prod_ai': {
   'en': (r"\textbf{Production AI Workflow Automation} $|$ \emph{Python, FastAPI, Docker}", [
     r"Designed and shipped a multi-step AI workflow with tool use, retries, and structured outputs for internal automation.",
     r"Built retrieval and classification logic over mixed data sources to support decision-making and knowledge access.",
     r"Added tracing, latency tracking, and quality monitoring to improve observability and iteration.",
   ]),
   'it': (r"\textbf{Automazione di Workflow AI in Produzione} $|$ \emph{Python, FastAPI, Docker}", [
     r"Progettato e rilasciato un workflow AI multi-step con uso di strumenti, retry e output strutturati per l'automazione interna.",
     r"Costruito logiche di retrieval e classificazione su fonti dati eterogenee a supporto di decisioni e accesso alla conoscenza.",
     r"Aggiunto tracing, misurazione della latenza e monitoraggio della qualit\`a per migliorare osservabilit\`a e iterazione.",
   ]),
 },
}

# 2026-10-14: without T1 encoding, accented letters extract from the PDF as "`e", "qualit`a",
# which ATS parsers and copy-paste see as broken words. Italian documents only.
IT_FONT_ANCHOR = "\\input{glyphtounicode}\n"
IT_FONT = "\\usepackage[T1]{fontenc}\n\\usepackage{lmodern}\n"

ROLELINE_DEFAULT = "AI / Machine Learning Engineer"

SUMMARY_DEFAULT = {
 # 2026-12-06: master text plus the current Coesia role
 "en": ("AI / Machine Learning Engineer, currently building predictive maintenance and production software "
        "(C\\#/.NET, Python, Kubernetes) at Coesia, with prior industry experience at the European Space Agency (ESA) and "
        "Toyota Motor Europe, spanning time-series anomaly detection, prognostics and health management "
        "(PHM), retrieval-augmented generation (RAG), computer vision, and graph neural networks. "
        "Master's degree in Artificial Intelligence (110/110 with honours) from the University of "
        "Bologna, with a strong foundation in the mathematics and statistics behind machine learning."),
 "it": ("AI / Machine Learning Engineer con esperienza industriale presso l'Agenzia Spaziale Europea "
        "(ESA) e Toyota Motor Europe, su anomaly detection di serie temporali, prognostics and health "
        "management (PHM), retrieval-augmented generation (RAG), computer vision e graph neural network. "
        "Laurea Magistrale in Artificial Intelligence (110/110 con lode) presso l'Universit\\`a di Bologna, "
        "con solide basi matematiche e statistiche alla base del machine learning."),
}
SUMMARY_HEAD = {"en": "Summary", "it": "Profilo"}


def summary_block(role, lang):
    txt = role.get("summary", SUMMARY_DEFAULT[lang])
    bs = chr(92)
    L = []
    L.append("")
    L.append("%-----------SUMMARY-----------")
    L.append(bs + "section{" + role.get("summary_head", SUMMARY_HEAD[lang]) + "}")
    L.append(bs + "begin{itemize}[leftmargin=0.15in, label={}]")
    L.append("  " + bs + "small{" + bs + "item{")
    L.append("    " + txt)
    L.append("  }}")
    L.append(bs + "end{itemize}")
    L.append("")
    return "\n".join(L)


SECTIONS = {
 'en': ('Experience', 'Education', 'Projects', 'Technical Skills'),
 'it': ('Esperienza', 'Formazione', 'Progetti', 'Competenze Tecniche'),
}
SPOKEN = {
 'en': r"\textbf{Spoken Languages}{: Italian (Native), Arabic (Native), English (C1)}",
 'it': r"\textbf{Lingue}{: Italiano (madrelingua), Arabo (madrelingua), Inglese (C1)}",
}
JOBTITLES = {
 'en': ('AI Engineer', 'Brussels, Belgium', 'Darmstadt, Germany', 'Oct 2025 - Apr 2026', 'Feb 2025 - Jul 2025'),
 'it': ('AI Engineer', 'Bruxelles, Belgio', 'Darmstadt, Germania', 'Ott 2025 - Apr 2026', 'Feb 2025 - Lug 2025'),
}


def build_cv(role):
    lang = role.get('lang', 'en')
    sec = SECTIONS[lang]
    title, tloc, eloc, tdate, edate = JOBTITLES[lang]
    pre = CV_PREAMBLE.replace('%(BABEL)s', 'italian' if lang == 'it' else 'english')
    if lang == 'it':
        pre = pre.replace(IT_FONT_ANCHOR, IT_FONT_ANCHOR + IT_FONT, 1)
    pre = pre.replace('ROLELINE_TOKEN', role.get('roleline', ROLELINE_DEFAULT))
    out = [pre]
    out.append(summary_block(role, lang))
    out.append("\n%%-----------EXPERIENCE-----------\n\\section{%s}\n\\resumeSubHeadingListStart\n" % sec[0])
    # 2026-12-06: Coesia (current job) leads the Experience section on every CV.
    cco, cloc, ctitle, cdate = COESIA_HEAD[lang]
    out.append("\\resumeSubheading\n    {%s}{%s}\n    {%s}{%s}\n    \\resumeItemListStart" % (cco, cloc, ctitle, cdate))
    for k in role.get('coesia', ['anomaly', 'dotnet', 'micro', 'agentic']):
        out.append("\\resumeItem{%s}" % COESIA[lang][k])
    out.append("    \\resumeItemListEnd\n")
    out.append("\\resumeSubheading\n    {Toyota Motor Europe}{%s}\n    {%s}{%s}\n    \\resumeItemListStart" % (tloc, title, tdate))
    for k in role['toyota']:
        out.append("\\resumeItem{%s}" % TOYOTA[lang][k])
    out.append("    \\resumeItemListEnd\n")
    out.append("\\resumeSubheading\n    {European Space Agency (ESA/ESOC)}{%s}\n    {%s}{%s}\n    \\resumeItemListStart" % (eloc, title, edate))
    for k in role['esa']:
        out.append("\\resumeItem{%s}" % ESA[lang][k])
    out.append("    \\resumeItemListEnd\n")
    out.append("\\resumeSubHeadingListEnd\n")
    out.append("\\section{%s}\n\\resumeSubHeadingListStart\n\n  %s\n\n\\resumeSubHeadingListEnd\n" % (sec[1], EDU[lang]))
    out.append("%%-----------PROJECTS-----------\n\\section{%s}\n\n\\resumeSubHeadingListStart\n" % sec[2])
    for key in role['projects']:
        head, bullets = PROJECTS[key][lang]
        out.append("\\resumeProjectHeading\n{%s}{}\n\\resumeItemListStart" % head)
        for b in bullets:
            out.append("\\resumeItem{%s}" % b)
        out.append("\\resumeItemListEnd\n")
    out.append("\\resumeSubHeadingListEnd\n")
    out.append("%%-----------SKILLS-----------\n\\section{%s}\n\\begin{itemize}[leftmargin=0.15in, label={}]\n  \\small{\\item{" % sec[3])
    skill_lines = role.get('skills')
    if role.get('jd_body'):
        skill_lines, matched, hits = ats.build_skills_block(role['jd_body'], role.get('jd_title', ''), lang)
        role['_ats_matched'] = matched
    for line in skill_lines:
        out.append("%s \\\\" % line)
    out.append("    %s\n  }}\n\\end{itemize}\n\n\\end{document}\n" % SPOKEN[lang])
    return "\n".join(out)


def build_letter(role):
    lang = role.get('lang', 'en')
    pre = LETTER_PREAMBLE.replace('%(BABEL)s', 'italian' if lang == 'it' else 'english')
    if lang == 'it':
        pre = pre.replace(IT_FONT_ANCHOR, IT_FONT_ANCHOR + IT_FONT, 1)
    out = [pre]
    out.append(role['salutation'] + "\n")
    for p in role['letter']:
        out.append(p + "\n")
    out.append(role['signoff'] + "\\\\\nOthmane Dardouri\n\n\\end{document}\n")
    return "\n".join(out)


SK = {
 'py': r"\textbf{Languages}{: Python, SQL, C/C++, Java, R}",
 'genai': r"\textbf{GenAI \& LLM}{: LangChain, LlamaIndex, LangGraph, LangFuse, OpenAI GPT, Hugging Face, RAG, Agents, ChromaDB, Vector Databases, MCP}",
 'ml': r"\textbf{ML/DL Frameworks}{: PyTorch, TensorFlow, Keras, scikit-learn, Pandas, NumPy, OpenCV, PyG}",
 'cloud': r"\textbf{Cloud \& DevOps}{: FastAPI, Flask, Azure OpenAI, Docker, Git, CI/CD}",
 'cv': r"\textbf{Computer Vision}{: OpenCV, CNNs, FastFlow, PatchCore, CLIP, BLIP-2, ONNX, Geometric Feature Engineering}",
 'data': r"\textbf{Data \& ML Engineering}{: Data Pipelines, ETL, SQL Aggregation, Model Monitoring, Drift/Anomaly Detection, Reproducible Workflows}",
 'mlops': r"\textbf{ML Infrastructure}{: Distributed GPU Orchestration, Experiment Tracking, Quantization, Model Routing, Monitoring, Drift Detection}",
 'ts': r"\textbf{Time Series \& Anomaly Detection}{: Autoencoders, Semi-supervised Detection, Telemetry Analysis, RUL Estimation, Fault Classification}",
 'swe': r"\textbf{Software Engineering}{: REST APIs, FastAPI, Docker, Git, CI/CD, Testing, Code Review}",
 # Italian
 'py_it': r"\textbf{Linguaggi}{: Python, SQL, C/C++, Java, R}",
 'genai_it': r"\textbf{GenAI \& LLM}{: LangChain, LlamaIndex, LangGraph, LangFuse, OpenAI GPT, Hugging Face, RAG, Agenti, ChromaDB, Vector Database, MCP}",
 'ml_it': r"\textbf{Framework ML/DL}{: PyTorch, TensorFlow, Keras, scikit-learn, Pandas, NumPy, OpenCV, PyG}",
 'cloud_it': r"\textbf{Cloud \& DevOps}{: FastAPI, Flask, Azure OpenAI, Docker, Git, CI/CD}",
 'data_it': r"\textbf{Data \& ML Engineering}{: Pipeline dati, ETL, aggregazioni SQL, monitoraggio dei modelli, drift e anomaly detection}",
 'cv_it': r"\textbf{Computer Vision}{: OpenCV, CNN, FastFlow, PatchCore, CLIP, BLIP-2, ONNX, feature geometriche}",
 'swe_it': r"\textbf{Ingegneria del Software}{: API REST, FastAPI, Docker, Git, CI/CD, testing, code review}",
 'ts_it': r"\textbf{Serie Temporali \& Anomaly Detection}{: Autoencoder, rilevamento semi-supervisionato, analisi di telemetria, stima RUL, classificazione guasti}",
}
EN_HI = "Dear Hiring Team,"
EN_BYE = "Best regards,"
IT_HI = "Gentile Team di Selezione,"
IT_BYE = "Cordiali saluti,"


JDS_INDEX = {}


def _load_jds():
    global JDS_INDEX
    if JDS_INDEX:
        return JDS_INDEX
    here = os.path.dirname(os.path.abspath(__file__))
    # direct-source batches (Bosch, space sector) carry jd_body inline and never
    # touch jds.json, so a missing index is not an error until an id needs resolving
    for cand in (here + '/jds.json', os.path.join(os.path.dirname(here), 'pm', 'jds.json')):
        if os.path.exists(cand):
            for r in json.load(io.open(cand, encoding='utf-8')):
                JDS_INDEX[r['id']] = r
            break
    return JDS_INDEX


def load_roles(path):
    if path.endswith('.py'):
        ns = {'SK': SK, 'EN_HI': EN_HI, 'EN_BYE': EN_BYE, 'IT_HI': IT_HI, 'IT_BYE': IT_BYE}
        exec(compile(io.open(path, encoding='utf-8').read(), path, 'exec'), ns)
        return ns['ROLES']
    return json.load(open(path, encoding='utf-8'))


def main():
    roles = load_roles(sys.argv[1])
    idx = _load_jds()
    # LaTeX safety: bare & # % _ in prose break LaTeX. Escape once.
    _SPECIALS = [(chr(38), chr(92) + chr(38)), (chr(35), chr(92) + chr(35)),
                 (chr(37), chr(92) + chr(37)), (chr(95), chr(92) + chr(95))]

    def _tex(t):
        for ch, rep in _SPECIALS:
            t = re.sub(r"(?<!" + chr(92) + chr(92) + ")" + re.escape(ch),
                       rep.replace(chr(92), chr(92) * 2), t)
        return t

    for r in roles:
        if r.get("roleline"):
            r["roleline"] = _tex(r["roleline"])
        r["letter"] = [_tex(x) for x in r["letter"]]
    for r in roles:
        if r.get('jd_id') and not r.get('jd_body'):
            s_ = idx.get(r['jd_id'])
            if not s_:
                raise SystemExit('jd_id %s not found in jds.json' % r['jd_id'])
            r['jd_body'] = s_.get('body', '') or ''
            r['jd_title'] = s_.get('title', '')
    for r in roles:
        folder = os.path.join(OUT_ROOT, r['folder'])
        os.makedirs(folder, exist_ok=True)
        cvname = 'CV_%s_%s.tex' % (r['co_slug'], r['role_slug'])
        ltname = 'CoverLetter_%s%s.tex' % (r['co_slug'], '_IT' if r.get('lang') == 'it' else '')
        with io.open(os.path.join(folder, cvname), 'w', encoding='utf-8', newline='\n') as f:
            f.write(build_cv(r))
        with io.open(os.path.join(folder, ltname), 'w', encoding='utf-8', newline='\n') as f:
            f.write(build_letter(r))
        print('wrote', r['folder'], cvname, ltname)


if __name__ == '__main__':
    main()
