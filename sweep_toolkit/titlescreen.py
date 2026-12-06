# -*- coding: utf-8 -*-
"""Dedupe the collected search cards against seen_job_ids.json, then screen titles
for AI/ML/data/robotics/CV/NLP relevance and for doctoral posts.

Deliberately generous: this only decides what is worth spending a JD fetch on. Every
rejection is counted and every dropped title is written out so the drop list can be
audited, per rule 3.

Note on the regexes: prefix patterns (data scien, robotic, autonom, modell) carry NO
trailing word boundary. Wrapping the whole alternation in \\b(...)\\b is the section-9
defect that silently dropped 9 relevant roles.
"""
import json, io, re, sys, os, collections
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

SP = os.path.dirname(os.path.abspath(__file__))
RUN = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(SP), 'pm')

cards = json.load(io.open(os.path.join(RUN, 'cards.json'), encoding='utf-8'))
seen = set(json.load(io.open(os.path.join(SP, 'seen_job_ids.json'), encoding='utf-8')))
applied = set(json.load(io.open(os.path.join(SP, 'applied_job_ids.json'), encoding='utf-8')))

REL = re.compile(
    r"(?i)(machine learning|deep learning|\bml\b|\bai\b|\ba\.i\.|artificial intelligence"
    r"|data scien|data engineer|data analyst|analytics|mlops|ml ops|computer vision|\bcv\b"
    r"|\bnlp\b|natural language|\bllm|large language|generative|genai|gen ai|robotic"
    r"|perception|autonom|reinforcement learning|neural|research scientist|research engineer"
    r"|applied scientist|scientist|algorithm|simulation|digital twin|modell|forward deployed"
    r"|prompt engineer|agentic|vision engineer|quantitative|\bquant\b|signal processing"
    r"|image processing|speech|bioinformatic|recommender|search engineer|ranking"
    r"|software engineer|data platform|big data|knowledge graph|foundation model"
    r"|\bnlu\b|conversational|chatbot|automation engineer|python developer|python engineer"
    r"|ingegnere|informatica|dati|apprendimento|python"
    # 2026-12-06: .NET/C#/backend software roles are in scope (Coesia stack)
    r"|\.net\b|\bc#|csharp|asp\.net|backend|back-end|back end|full[- ]?stack|angular|kubernetes"
    r"|platform engineer|cloud engineer|software developer|softwareentwickler|softwareontwikkelaar|devops|microservice"
    r"|\brag\b|retrieval|\bki\b|\bki-|künstliche intelligenz|kuenstliche intelligenz|intelligence artificielle|\bia\b"
    r"|promotion\b|promotionsstelle|doktorand|doctorand|wissenschaftlich"
    # 2026-10-07: generic early-career titles such as Junior IT Analyst or Energy Analyst Graduate
    # were being dropped before their JD was read. Any junior/graduate/entry/trainee title with
    # an analyst/engineer/developer/scientist/specialist noun is now always fetched.
    r"|(junior|graduate|neolaureat|entry[- ]level|trainee|\bjr\b).{0,40}(analyst|engineer|developer|scientist|specialist|ingegnere|sviluppator)"
    r"|(analyst|engineer|developer|scientist|specialist).{0,40}(junior|graduate|entry[- ]level|trainee))")

DOC = re.compile(
    r"(?i)(\bphd\b|ph\.d|doctoral|doctorate|doktorand|dottorato|promovendus|promotie"
    r"|doctorant|early stage researcher|\besr\b|research assistant|research associate"
    r"|graduate researcher|predoc|pre-doc)")

# Obvious non-roles that a keyword search still drags in. Kept deliberately narrow:
# anything even slightly ambiguous is fetched and judged on its body.
JUNK = re.compile(
    r"(?i)(account executive|sales manager|business development|recruit|talent acquisition"
    r"|customer success|nurse|chef\b|driver|warehouse|cleaner|barista|teacher of"
    r"|social media manager|copywriter|graphic designer|physiotherap|dentist|pharmacist"
    r"|real estate|insurance broker|financial advisor|beauty|hairdress|security guard)")

keep, dropped = [], []
why = collections.Counter()
for c in cards:
    t = c['title']
    if c['id'] in seen:
        why['already seen in a previous sweep'] += 1
        c['drop'] = 'already seen'
        dropped.append(c)
        continue
    if c['id'] in applied:
        why['already applied to'] += 1
        c['drop'] = 'already applied'
        dropped.append(c)
        continue
    if JUNK.search(t):
        why['title is clearly a non-technical role'] += 1
        c['drop'] = 'junk title'
        dropped.append(c)
        continue
    if not (REL.search(t) or DOC.search(t)):
        why['title not AI/ML/data/robotics/doctoral'] += 1
        c['drop'] = 'title not relevant'
        dropped.append(c)
        continue
    c['is_doc_title'] = bool(DOC.search(t))
    keep.append(c)

checksum = sum(int(x['id']) for x in keep) % 1000000007
json.dump(keep, io.open(os.path.join(RUN, 'tofetch.json'), 'w', encoding='utf-8'),
          ensure_ascii=False)
json.dump(dropped, io.open(os.path.join(RUN, 'titlescreen_dropped.json'), 'w', encoding='utf-8'),
          ensure_ascii=False)

print('collected        : %d' % len(cards))
print('already seen     : %d' % why['already seen in a previous sweep'])
print('already applied  : %d' % why['already applied to'])
print('new this run     : %d' % (len(cards) - why['already seen in a previous sweep']
                                 - why['already applied to']))
print('-> to fetch      : %d   (checksum %d)' % (len(keep), checksum))
print('--- title-screen drops ---')
for k, v in why.most_common():
    print('%6d  %s' % (v, k))
print('doctoral titles kept: %d' % sum(1 for x in keep if x['is_doc_title']))
print(collections.Counter(x['country'] for x in keep).most_common())
