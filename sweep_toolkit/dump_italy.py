# -*- coding: utf-8 -*-
import json, io, re, collections, os

SP = 'pm_italy'
sl = json.load(io.open(SP + '/shortlist.json', encoding='utf-8'))
jd = {r['id']: r for r in json.load(io.open(SP + '/jds.json', encoding='utf-8'))}

REQ_HEAD = re.compile(
    r"(requirements|qualifications|what you.{0,15}ll need|what we.{0,15}re looking for"
    r"|who you are|your profile|about you|skills|you have|we expect|must have"
    r"|profilo|requisiti|competenze|you bring|what you bring)", re.I)


def excerpt(body, n=800):
    m = REQ_HEAD.search(body)
    s = body[m.start():m.start() + n] if m else body[:n]
    return re.sub(r'\s+', ' ', s)


order = ['Switzerland', 'Italy', 'France', 'Germany', 'Austria', 'Sweden', 'Norway',
         'Denmark', 'Finland', 'Belgium', 'Netherlands', 'Ireland', 'United Kingdom',
         'United Arab Emirates', 'Japan', 'Singapore', 'China', 'Canada', 'Australia']
by = collections.OrderedDict((c, []) for c in order)
for x in sl:
    by[x['country']].append(x)

os.makedirs(SP + '/review', exist_ok=True)
for c, rows in by.items():
    fn = SP + '/review/%s.txt' % c.replace(' ', '_')
    with io.open(fn, 'w', encoding='utf-8') as f:
        for i, x in enumerate(rows, 1):
            b = jd[x['id']].get('body', '') or ''
            yrs = '; '.join('%s%s yr' % (h[0], '-%s' % h[1] if h[1] else '+')
                            for h in x['years']) or 'none'
            f.write('### [%s|%02d] %s @ %s\n' % (c, i, x['title'], x['company']))
            f.write('loc=%s | sen=%s | type=%s | yrs=%s | jr=%s | id=%s\n'
                    % (x['location'], x['seniority'] or '-', x['emptype'] or '-', yrs,
                       x['junior_signal'], x['id']))
            f.write(excerpt(b) + '\n\n')
    print(c, len(rows))
