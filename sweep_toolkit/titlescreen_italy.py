# -*- coding: utf-8 -*-
"""Italy weekly review: title-screen pm_italy/cards.json WITHOUT dropping seen ids.
Tags each kept card with status built/seen/new and pre-seeds pm_italy/jds.json
from archived sweep jds.json files so only unseen postings need fetching."""
import json, io, os, re, sys, glob, collections

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
SP = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(SP)
RUN = os.path.join(ROOT, 'pm_italy')

src = io.open(os.path.join(SP, 'titlescreen.py'), encoding='utf-8').read()
ns = {}
exec(re.search(r'(REL = re\.compile\(.*?"\)\n)', src, re.S).group(1), {'re': re}, ns)
exec(re.search(r'(DOC = re\.compile\(.*?"\)\n)', src, re.S).group(1), {'re': re}, ns)
exec(re.search(r'(JUNK = re\.compile\(.*?"\)\n)', src, re.S).group(1), {'re': re}, ns)
REL, DOC, JUNK = ns['REL'], ns['DOC'], ns['JUNK']

seen = set(json.load(io.open(os.path.join(SP, 'seen_job_ids.json'), encoding='utf-8')))
applied = set(json.load(io.open(os.path.join(SP, 'applied_job_ids.json'), encoding='utf-8')))
cards = json.load(io.open(os.path.join(RUN, 'cards.json'), encoding='utf-8'))

keep, why = [], collections.Counter()
for c in cards:
    t = c['title']
    if JUNK.search(t):
        why['junk title'] += 1; continue
    if not (REL.search(t) or DOC.search(t)):
        why['title not relevant'] += 1; continue
    c['is_doc_title'] = bool(DOC.search(t))
    c['status'] = 'built' if c['id'] in applied else ('seen' if c['id'] in seen else 'new')
    keep.append(c)

# pre-seed bodies from archives
arch = {}
for f in glob.glob(os.path.join(ROOT, 'Applications_24hSweep', '*', 'pm_run_state*', 'jds.json')):
    try:
        for r in json.load(io.open(f, encoding='utf-8')):
            if r.get('body'):
                arch[r['id']] = r
    except Exception:
        pass
ids = {c['id'] for c in keep}
seeded = [arch[i] for i in ids if i in arch]
json.dump(seeded, io.open(os.path.join(RUN, 'jds.json'), 'w', encoding='utf-8'), ensure_ascii=False)
json.dump(keep, io.open(os.path.join(RUN, 'tofetch.json'), 'w', encoding='utf-8'), ensure_ascii=False)
json.dump({c['id']: c['status'] for c in keep},
          io.open(os.path.join(RUN, 'status.json'), 'w', encoding='utf-8'))

st = collections.Counter(c['status'] for c in keep)
print('collected', len(cards), '| kept', len(keep), dict(st), '| dropped', dict(why))
print('bodies pre-seeded from archives:', len(seeded), '| still to fetch:', len(ids) - len(seeded))
