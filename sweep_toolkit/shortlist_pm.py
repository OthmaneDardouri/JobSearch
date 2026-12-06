# -*- coding: utf-8 -*-
"""Relevance + seniority screen on the hard-filter survivors.
Nothing is dropped silently: every drop is counted and the dropped rows are saved
to shortlist_dropped.json so the whole set can be audited afterwards."""
import json, io, re, collections

SP = 'pm'
surv = json.load(io.open(SP + '/survivors.json', encoding='utf-8'))
jd = {r['id']: r for r in json.load(io.open(SP + '/jds.json', encoding='utf-8'))}

# --- relevance: the role must actually be AI / ML / data / robotics / CV / NLP work.
# Prefix patterns (data scien, robotic, autonom) deliberately carry no trailing \b.
REL_T = re.compile(
    r"(?i)(machine learning|deep learning|\bml\b|\bai\b|\ba\.i\.|artificial intelligence"
    r"|data scien|data engineer|mlops|computer vision|\bcv\b|\bnlp\b|natural language"
    r"|\bllm|generative|genai|gen ai|robotic|perception|autonom|reinforcement learning"
    r"|neural|research scientist|research engineer|applied scientist|scientist"
    r"|algorithm|simulation|digital twin|modell?ing|forward deployed|prompt engineer"
    r"|agentic|vision engineer|quantitative|signal processing|image processing|speech"
    r"|analytics engineer|data analyst|analytics|bioinformatic|quant\b"
    # 2026-12-06: .NET/C#/backend software roles are in scope (Coesia stack)
    r"|\.net\b|\bc#|asp\.net|backend|back-end|full[- ]?stack|software engineer|software developer"
    r"|platform engineer|cloud engineer|devops|python developer|python engineer)")

# body-level fallback: a vague title can still be a real ML job
REL_B = re.compile(
    r"(?i)(machine learning|deep learning|pytorch|tensorflow|scikit-learn"
    r"|computer vision|natural language processing|large language model|\bLLM\b"
    r"|neural network|reinforcement learning|data science|asp\.net|\.NET\b|\bC#|kubernetes|microservice)")

SENIOR_T = re.compile(
    r"(?i)\b(senior|sr\.?|staff|principal|lead|head of|director|chief|manager"
    r"|architect|expert|vp|iii|iv)\b")
JUNIOR_T = re.compile(
    r"(?i)\b(junior|jr\.?|graduate|grad|entry[- ]level|associate|early career"
    r"|new grad|trainee)\b")
JUNIOR_B = re.compile(
    r"(?i)(recent graduate|new graduate|entry[- ]level|junior|graduate programme"
    r"|graduate program|early career|0\s*[-– ]\s*2 years|1\s*[-– ]\s*2 years"
    r"|no prior experience|first role|start(?:ing)? (?:your|their) career"
    r"|fresh graduate|less than (?:two|2|three|3) years)")

out, dropped = [], []
why = collections.Counter()
for x in surv:
    b = jd[x['id']].get('body', '') or ''
    t = x['title']
    js = (bool(JUNIOR_T.search(t)) or bool(JUNIOR_B.search(b))
          or x['seniority'] in ('Entry level', 'Internship')
          or x.get('is_doc', False))
    x['junior_signal'] = js
    is_doc = x.get('is_doc', False)
    reasons = []
    if not REL_T.search(t) and not REL_B.search(b):
        reasons.append('not AI/ML/data relevant')
    if SENIOR_T.search(t) and not JUNIOR_T.search(t) and not is_doc:
        reasons.append('senior/lead title')
    # 4b: LinkedIn's seniority field is meaningless on doctoral ads (Entry level,
    # Mid-Senior level and Internship all appear), so it never drives a drop there.
    if (x['seniority'] == 'Mid-Senior level' and not js and x['maxmin'] >= 3
            and not is_doc):
        reasons.append('Mid-Senior + 2y and no junior signal')
    if reasons:
        x['drop'] = reasons
        dropped.append(x)
        for r in reasons:
            why[r] += 1
    else:
        out.append(x)

json.dump(out, io.open(SP + '/shortlist.json', 'w', encoding='utf-8'), ensure_ascii=False)
json.dump(dropped, io.open(SP + '/shortlist_dropped.json', 'w', encoding='utf-8'),
          ensure_ascii=False)
print('survivors', len(surv), '-> shortlist', len(out), '| dropped', len(dropped))
for k, v in why.most_common():
    print('%5d  %s' % (v, k))
print('doctoral in shortlist:', sum(1 for x in out if x.get('is_doc')))
print(collections.Counter(x['country'] for x in out).most_common())
