# -*- coding: utf-8 -*-
import json, io, re, sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
jd = {r['id']: r for r in json.load(io.open('pm/jds.json', encoding='utf-8'))}
n = int(sys.argv[1]) if len(sys.argv) > 1 else 1300
for i in sys.argv[2:]:
    r = jd[i]
    b = re.sub(r'\s+', ' ', r.get('body', '') or '')
    print('=== %s | %s @ %s | %s' % (i, r['title'], r['company'], r['location']))
    print(b[:n])
    print()
