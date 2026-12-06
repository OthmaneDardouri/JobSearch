# -*- coding: utf-8 -*-
"""2026-11-03 rules (user decision): high-likelihood roles only, so no internships
(Switzerland included), no doctoral posts and no senior titles.

  python week4_rules.py prefetch    trims pm/tofetch.json before fetch_jds.py
  python week4_rules.py postfilter  trims pm/survivors.json after filter.py

Every drop is saved next to the input so the list can be read by hand."""
import json, io, os, re, sys, collections
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

SP = os.path.dirname(os.path.abspath(__file__))
RUN = os.path.join(os.path.dirname(SP), 'pm')

INTERN = re.compile(
    r"(?<![a-z])(intern|internship|interns|working student|werkstudent|stage|stagiaire"
    r"|stagiair|tirocin|praktikum|praktikant|thesis|masterarbeit|abschlussarbeit"
    r"|apprentice|apprenticeship|ausbildung|co-op|hochschulpraktikum)(?![a-z])", re.I)
DOC = re.compile(
    r"(?i)(\bphd\b|ph\.d|doctoral|doctorate|doktorand|promovendus|promotie|doctorant"
    r"|early stage researcher|predoc|pre-doc|postdoc|post-doc|research assistant"
    r"|wissenschaftliche[rn]? mitarbeiter)")
SENIOR = re.compile(
    r"(?i)\b(senior|sr\.?|staff|principal|lead|head of|director|chief|manager"
    r"|architect|expert|vp|iii|iv)\b")
JUNIOR = re.compile(r"(?i)\b(junior|jr\.?|graduate|entry[- ]level|early career|trainee)\b")


def reasons_for(x):
    t = x.get('title', '')
    r = []
    if INTERN.search(t) or x.get('emptype') == 'Internship' or x.get('seniority') == 'Internship':
        r.append('internship/student/thesis')
    if DOC.search(t) or x.get('is_doc') or x.get('is_doc_title'):
        r.append('doctoral/research post')
    if SENIOR.search(t) and not JUNIOR.search(t):
        r.append('senior title')
    return r


def run(src, kept_path, drop_path):
    rows = json.load(io.open(src, encoding='utf-8'))
    keep, drop = [], []
    why = collections.Counter()
    for x in rows:
        r = reasons_for(x)
        if r:
            x['week4_drop'] = r
            drop.append(x)
            for k in r:
                why[k] += 1
        else:
            keep.append(x)
    json.dump(keep, io.open(kept_path, 'w', encoding='utf-8'), ensure_ascii=False)
    json.dump(drop, io.open(drop_path, 'w', encoding='utf-8'), ensure_ascii=False)
    print('%d -> %d kept, %d dropped' % (len(rows), len(keep), len(drop)))
    for k, v in why.most_common():
        print('%6d  %s' % (v, k))


if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'prefetch':
        p = os.path.join(RUN, 'tofetch.json')
        run(p, p, os.path.join(RUN, 'week4_prefetch_dropped.json'))
    elif mode == 'postfilter':
        p = os.path.join(RUN, 'survivors.json')
        run(p, p, os.path.join(RUN, 'week4_postfilter_dropped.json'))
    else:
        raise SystemExit('mode must be prefetch or postfilter')
