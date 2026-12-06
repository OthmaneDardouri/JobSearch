# -*- coding: utf-8 -*-
"""ATS keyword matching.

Rule that must not be broken: we only ever surface a keyword on the CV if Othmane
genuinely has that skill. SKILL_BANK is the ground truth of what he actually has,
taken from his master CV and stated experience. For each JD we find which of HIS
REAL skills the JD mentions, and then order/label the CV Technical Skills block so
those exact JD-matching terms appear verbatim and early.

We never add a skill because a JD asks for it. Unmatched JD requirements become
honest gaps in the cover letter instead.
"""
import re, json, sys, collections

# canonical CV label -> list of regex variants that mean the same skill in a JD.
# Every entry here is a skill Othmane genuinely has.
SKILL_BANK = {
    # languages
    'Python':            [r'\bpython\b'],
    'SQL':               [r'\bsql\b'],
    'C/C++':             [r'\bc\+\+\b', r'(?<![a-z])c/c\+\+', r'(?<![a-z+])\bc\b(?!\+|#|[a-z])'],
    'Java':              [r'\bjava\b(?!script)'],
    'R':                 [r'(?<![a-z])\br\b(?![a-z])'],
    'Bash/Linux':        [r'\blinux\b', r'\bbash\b', r'\bshell script'],
    # 2026-12-06: Coesia stack (master CV updated)
    'C#':                [r'(?<![a-z])c#', r'\bc sharp\b', r'\bcsharp\b'],
    'TypeScript':        [r'\btypescript\b'],
    '.NET / ASP.NET Core': [r'\.net\b', r'\basp\.net', r'\bdotnet\b', r'\.net core'],
    'Entity Framework Core': [r'entity framework', r'\bef core\b'],
    'Angular':           [r'\bangular\b'],
    'SignalR':           [r'\bsignalr\b'],
    'PostgreSQL':        [r'\bpostgres(?:ql)?\b'],
    'TimescaleDB':       [r'\btimescale'],
    'RabbitMQ':          [r'\brabbitmq\b', r'message (?:broker|queue)', r'event[- ]driven'],
    'Temporal':          [r'\btemporal\.io\b', r'\btemporal workflows?\b'],
    'Kubernetes':        [r'\bkubernetes\b', r'\bk8s\b', r'\beks\b', r'\baks\b'],
    'Helm':              [r'\bhelm\b'],
    'AWS (EKS, S3)':     [r'\baws\b', r'amazon web services', r'\bs3\b'],
    'GitHub Actions':    [r'github actions'],
    'Keycloak (OAuth2/OIDC)': [r'\bkeycloak\b', r'\boauth ?2?\b', r'\boidc\b', r'openid connect'],
    'Claude Code':       [r'claude code', r'ai coding (?:agents?|assistants?|tools?)', r'coding assistants?', r'\bcursor\b', r'copilot'],
    'Test-Driven Development': [r'test[- ]driven', r'\btdd\b', r'unit test', r'automated test'],
    # GenAI / LLM
    'LangChain':         [r'\blangchain\b'],
    'LangGraph':         [r'\blanggraph\b'],
    'LlamaIndex':        [r'\bllama ?index\b'],
    'LangFuse':          [r'\blangfuse\b'],
    'RAG':               [r'\brag\b', r'retrieval[- ]augmented'],
    'AI Agents':         [r'\bagentic\b', r'\bai agents?\b', r'\bmulti[- ]agent\b', r'\bagent frameworks?\b', r'tool calling', r'function calling'],
    'Prompt Engineering':[r'prompt engineering', r'prompt design', r'prompt tuning'],
    'LLMs':              [r'\bllms?\b', r'large language models?'],
    'Generative AI':     [r'generative ai', r'\bgen ?ai\b'],
    'OpenAI GPT':        [r'\bopenai\b', r'\bgpt\b', r'\bchatgpt\b'],
    'Hugging Face':      [r'hugging ?face', r'\bhf\b transformers'],
    'Vector Databases':  [r'vector (?:data)?bases?', r'vector db', r'\bchromadb\b', r'\bpgvector\b', r'semantic search', r'embeddings?'],
    'ChromaDB':          [r'\bchromadb\b'],
    'MCP':               [r'\bmcp\b', r'model context protocol'],
    'Fine-tuning':       [r'fine[- ]tun', r'\bsft\b'],
    'Model Evaluation':  [r'model evaluation', r'\bevals?\b', r'llm[- ]as[- ]a?[- ]?judge', r'evaluation framework', r'evaluation pipeline'],
    'Quantization':      [r'quantiz', r'model compression', r'model pruning'],
    # ML / DL
    'PyTorch':           [r'\bpytorch\b'],
    'TensorFlow':        [r'\btensorflow\b'],
    'Keras':             [r'\bkeras\b'],
    'scikit-learn':      [r'scikit[- ]learn', r'\bsklearn\b'],
    'Pandas':            [r'\bpandas\b'],
    'NumPy':             [r'\bnumpy\b'],
    'OpenCV':            [r'\bopencv\b'],
    'PyG':               [r'\bpyg\b', r'pytorch geometric'],
    'Deep Learning':     [r'deep learning', r'neural networks?', r'\bcnns?\b', r'\bdnn\b'],
    'Machine Learning':  [r'machine learning', r'(?<![a-z])\bml\b(?![a-z])'],
    'Computer Vision':   [r'computer vision', r'image processing', r'object detection', r'segmentation', r'\bvision\b'],
    'NLP':               [r'\bnlp\b', r'natural language processing', r'text analytics'],
    'Transformers':      [r'\btransformers?\b', r'attention mechanism'],
    'Graph Neural Networks': [r'graph neural network', r'\bgnn\b', r'graph learning'],
    'Anomaly Detection': [r'anomaly detection', r'outlier detection', r'novelty detection'],
    'Time Series':       [r'time[- ]series', r'forecasting', r'sequence model'],
    'Statistical Modelling': [r'statistical model', r'\bstatistics\b', r'statistical analysis', r'predictive model'],
    'Feature Engineering': [r'feature engineering', r'feature extraction'],
    'Model Monitoring':  [r'model monitoring', r'drift detection', r'\bdrift\b', r'observability'],
    'Simulation & Surrogate Modelling': [r'simulation', r'surrogate model', r'mechatronic', r'system dynamics', r'physically[- ]based', r'digital twin'],
    'ONNX':              [r'\bonnx\b'],
    'Edge Deployment':   [r'\bedge\b (?:deployment|device|compute|inference)', r'\bjetson\b', r'\bnpu\b', r'on[- ]device'],
    # data engineering
    'ETL/ELT':           [r'\betl\b', r'\belt\b', r'extract,? transform'],
    'Data Pipelines':    [r'data pipelines?', r'ingestion pipelines?', r'data ingestion'],
    'Data Modelling':    [r'data model', r'schema design', r'dimensional model'],
    'Data Quality':      [r'data quality', r'data validation', r'data governance'],
    'Data Warehousing':  [r'data warehous', r'\blakehouse\b', r'data lake'],
    # infra / devops
    'Docker':            [r'\bdocker\b', r'container'],
    'Git':               [r'\bgit\b(?!hub actions)', r'\bgithub\b', r'\bgitlab\b', r'version control'],
    'CI/CD':             [r'\bci/cd\b', r'\bcicd\b', r'continuous integration', r'continuous deployment'],
    'FastAPI':           [r'\bfastapi\b'],
    'Flask':             [r'\bflask\b'],
    'REST APIs':         [r'\brest\b', r'\bapis?\b', r'restful'],
    'Microservices':     [r'microservices?'],
    'Azure':             [r'\bazure\b'],
    'Azure OpenAI':      [r'azure openai'],
    'Cloud Platforms':   [r'\bcloud\b', r'\bgcp\b', r'google cloud'],
    'HPC / Distributed GPU': [r'\bhpc\b', r'high[- ]performance computing', r'distributed (?:training|gpu|computing)', r'\bslurm\b', r'\bgpu\b'],
    'MLOps':             [r'\bmlops\b', r'model deployment', r'model lifecycle'],
    'Experiment Tracking': [r'experiment tracking', r'\bmlflow\b', r'weights ?& ?biases', r'reproducib'],
    # domain / ways of working
    'CAD/FEA':           [r'\bcad\b', r'\bfea\b', r'finite element', r'\bmesh\b', r'\bcae\b'],
    'Agile':             [r'\bagile\b', r'\bscrum\b'],
    'A/B Testing':       [r'a/b test', r'experimentation'],
}

# Group the canonical labels into CV section headings.
SECTION_OF = {}
for lab in ['Python','C#','TypeScript','SQL','C/C++','Java','R','Bash/Linux']: SECTION_OF[lab] = 'Languages'
for lab in ['.NET / ASP.NET Core','Entity Framework Core','Angular','SignalR','PostgreSQL','TimescaleDB',
            'RabbitMQ','Temporal','Keycloak (OAuth2/OIDC)']: SECTION_OF[lab] = 'Backend & Web'
for lab in ['LangChain','LangGraph','LlamaIndex','LangFuse','RAG','AI Agents','Prompt Engineering','LLMs',
            'Generative AI','OpenAI GPT','Hugging Face','Vector Databases','ChromaDB','MCP','Fine-tuning',
            'Model Evaluation','Quantization']: SECTION_OF[lab] = 'GenAI & LLM'
for lab in ['PyTorch','TensorFlow','Keras','scikit-learn','Pandas','NumPy','OpenCV','PyG','Deep Learning',
            'Machine Learning','Computer Vision','NLP','Transformers','Graph Neural Networks','Anomaly Detection',
            'Time Series','Statistical Modelling','Feature Engineering','Model Monitoring','ONNX','Simulation & Surrogate Modelling',
            'Edge Deployment']: SECTION_OF[lab] = 'ML & Data Science'
for lab in ['ETL/ELT','Data Pipelines','Data Modelling','Data Quality','Data Warehousing']: SECTION_OF[lab] = 'Data Engineering'
for lab in ['Docker','Git','CI/CD','FastAPI','Flask','REST APIs','Microservices','Azure','Azure OpenAI',
            'Cloud Platforms','HPC / Distributed GPU','MLOps','Experiment Tracking',
            'Kubernetes','Helm','AWS (EKS, S3)','GitHub Actions']: SECTION_OF[lab] = 'Engineering & MLOps'
for lab in ['CAD/FEA','Agile','A/B Testing','Claude Code','Test-Driven Development']: SECTION_OF[lab] = 'Other'

SECTION_ORDER = ['Languages', 'GenAI & LLM', 'ML & Data Science', 'Backend & Web', 'Data Engineering', 'Engineering & MLOps', 'Other']

# Baseline skills always shown per section even when the JD does not name them,
# so the CV never looks thin. These are all genuine.
BASELINE = {
    'Languages': ['Python', 'C#', 'TypeScript', 'SQL', 'C/C++', 'Java', 'R'],
    'GenAI & LLM': ['LangChain', 'LangGraph', 'RAG', 'AI Agents', 'LLMs', 'Hugging Face', 'Vector Databases', 'MCP'],
    'ML & Data Science': ['PyTorch', 'TensorFlow', 'scikit-learn', 'Pandas', 'NumPy', 'OpenCV'],
    'Backend & Web': ['.NET / ASP.NET Core', 'Entity Framework Core', 'Angular', 'PostgreSQL', 'RabbitMQ'],
    'Data Engineering': ['Data Pipelines', 'ETL/ELT', 'Data Quality'],
    'Engineering & MLOps': ['Docker', 'Kubernetes', 'Helm', 'AWS (EKS, S3)', 'GitHub Actions', 'CI/CD', 'Git', 'FastAPI'],
    'Other': ['Claude Code'],
}

LATEX_ESC = {'&': r'\&', '%': r'\%', '#': r'\#', '_': r'\_'}


def esc(s):
    for k, v in LATEX_ESC.items():
        s = s.replace(k, v)
    return s


def match_jd(body, title=''):
    """Return (matched_labels_in_jd_frequency_order, per_label_hit_count)."""
    text = (title + ' ' + body).lower()
    hits = {}
    for label, pats in SKILL_BANK.items():
        n = 0
        for p in pats:
            n += len(re.findall(p, text, re.I))
        if n:
            hits[label] = n
    ordered = sorted(hits, key=lambda l: (-hits[l], l))
    return ordered, hits


def build_skills_block(body, title='', lang='en'):
    """Build the CV Technical Skills lines, JD-matched skills first within each section.

    Returns (latex_lines, matched_labels, coverage_note)
    """
    matched, hits = match_jd(body, title)
    matched_set = set(matched)

    # bucket by section, JD-matched first (by hit count), then baseline filler
    lines = []
    used_sections = []
    for sec in SECTION_ORDER:
        sec_matched = [l for l in matched if SECTION_OF.get(l) == sec]
        sec_baseline = [l for l in BASELINE.get(sec, []) if l not in matched_set]
        items = sec_matched + sec_baseline
        if not items:
            continue
        # weight by how often the JD actually mentions these skills, not just how
        # many distinct ones matched, so a vision-heavy JD leads with vision rather
        # than with a section that happened to match "git" and "cloud" once each.
        weight = sum(hits.get(l, 0) for l in sec_matched)
        used_sections.append((sec, weight))
        lines.append((sec, items, weight))

    # order sections so the ones the JD leans on hardest lead (Languages always first)
    head = [x for x in lines if x[0] == 'Languages']
    rest = sorted([x for x in lines if x[0] != 'Languages'], key=lambda x: -x[2])
    ordered_lines = head + rest

    LABEL_IT = {
        'Backend & Web': 'Backend \\& Web',
        'Languages': 'Linguaggi', 'GenAI & LLM': 'GenAI \\& LLM', 'ML & Data Science': 'ML \\& Data Science',
        'Data Engineering': 'Data Engineering', 'Engineering & MLOps': 'Engineering \\& MLOps', 'Other': 'Altro',
    }
    LABEL_EN = {
        'Backend & Web': 'Backend \\& Web',
        'Languages': 'Languages', 'GenAI & LLM': 'GenAI \\& LLM', 'ML & Data Science': 'ML \\& Data Science',
        'Data Engineering': 'Data Engineering', 'Engineering & MLOps': 'Engineering \\& MLOps', 'Other': 'Other',
    }
    labels = LABEL_IT if lang == 'it' else LABEL_EN

    out = []
    for sec, items, nmatch in ordered_lines:
        items = items[:14]
        out.append(r"\textbf{%s}{: %s}" % (labels[sec], esc(', '.join(items))))
    return out, matched, hits


if __name__ == '__main__':
    SP = sys.argv[1]
    jds = json.load(open(SP + '/jds.json', encoding='utf-8'))
    tgt = sys.argv[2] if len(sys.argv) > 2 else None
    for r in jds:
        if tgt and r['id'] != tgt:
            continue
        lines, matched, hits = build_skills_block(r.get('body', '') or '', r.get('title', ''))
        print('===', r['title'], '|', r.get('company'))
        print('matched:', matched[:25])
        for l in lines:
            print('   ', l)
