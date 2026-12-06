# -*- coding: utf-8 -*-
"""Print a compact read of shortlisted JDs for hand review.
Usage: python sweep_toolkit/brief.py 0,1,2        (shortlist indices)
       python sweep_toolkit/brief.py ids=123,456   (job ids)
Optional trailing N = characters of body to print (default 2200)."""
import json, io, re, sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
SP = 'pm'
sl = json.load(io.open(SP + '/shortlist.json', encoding='utf-8'))
jd = {r['id']: r for r in json.load(io.open(SP + '/jds.json', encoding='utf-8'))}
arg = sys.argv[1]
N = int(sys.argv[2]) if len(sys.argv) > 2 else 2200
if arg.startswith('ids='):
    ids = arg[4:].split(',')
    rows = [next((x for x in sl if x['id'] == i), {'id': i}) for i in ids]
else:
    rows = [sl[int(i)] for i in arg.split(',')]
REQ = re.compile(r"(?i)(requirements|qualifications|your profile|what you bring|who you are"
                 r"|you have|we are looking for|must have|ihr profil|dein profil|profil)")
for x in rows:
    r = jd.get(x['id'], {})
    b = re.sub(r'\s+', ' ', r.get('body', '') or '')
    print('=' * 100)
    print(x['id'], '|', x.get('title', r.get('title')), '|', x.get('company', r.get('company')),
          '|', x.get('location', ''), '|', x.get('seniority', ''), '| maxmin', x.get('maxmin'),
          '| lang', x.get('lang', ''))
    print(b[:N // 2])
    m = REQ.search(b, N // 2 // 2)
    if m and m.start() > N // 2:
        print('  [...] ' + b[m.start():m.start() + N // 2])
    elif len(b) > N // 2:
        print('  [...] ' + b[N // 2:N])
