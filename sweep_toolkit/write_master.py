# -*- coding: utf-8 -*-
"""Write APPLICATIONS.md and applications.csv for the whole 2026-09-12 batch:
the 23 LinkedIn sweep roles plus the 7 direct-source roles."""
import io, os, re, sys, json, csv

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
SP = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, SP)
BASE = os.path.dirname(SP)
DEST = os.path.join(BASE, 'Applications_24hSweep', '2026-09-12')
RUN = os.path.join(BASE, 'pm')

from sweep_meta import NOTES, TOP, EU, AUTH, AUTH_EU
from dossier_meta import ACCEPTED as DIRECT

jd = {r['id']: r for r in json.load(io.open(os.path.join(RUN, 'jds.json'), encoding='utf-8'))}
links = json.load(io.open(os.path.join(RUN, 'accepted_links.json'), encoding='utf-8'))

CC_NAME = {'IT': 'Italy', 'CH': 'Switzerland', 'DE': 'Germany', 'AT': 'Austria',
           'SE': 'Sweden', 'UK': 'United Kingdom', 'SG': 'Singapore', 'CA': 'Canada'}

rows = []
for folder, jid in links:
    leaf = folder.split('/')[-1]
    n = int(leaf.split('_')[0])
    cc = leaf.rsplit('_', 1)[-1]
    r = jd[jid]
    loc = (r['location'] or '').strip()
    rows.append({
        'n': n, 'company': r['company'].strip(), 'role': r['title'].strip(),
        'country': CC_NAME.get(cc, cc), 'cc': cc, 'city': loc.split(',')[0].strip(),
        'url': 'https://www.linkedin.com/jobs/view/%s' % jid, 'jid': jid,
        'folder': folder, 'auth': AUTH_EU if cc in EU else AUTH.get(cc, '?'),
        'note': NOTES.get(n, ''), 'top': n in TOP, 'src': 'LinkedIn sweep',
    })
rows.sort(key=lambda x: x['n'])


def cell(t):
    return (t or '').replace('|', '/').replace('\n', ' ').strip()


L = []
A = L.append
A('# Applications, 2026-09-12')
A('')
A('**%d applications**: %d from the LinkedIn 24-hour sweep across 19 countries, '
  'and %d built from direct sources (the Bosch job portal and space-sector posts).'
  % (len(rows) + len(DIRECT), len(rows), len(DIRECT)))
A('')
A('Every CV is 2 pages and every cover letter is 1 page. Paragraph 3 of each letter '
  'states the requirements he does not meet.')
A('')
A('## LinkedIn sweep (%d)' % len(rows))
A('')
A('| # | Company | Role | Country | City | Work authorisation | Link | Folder |')
A('|---|---|---|---|---|---|---|---|')
for r in rows:
    star = ' *' if r['top'] else ''
    A('| %d%s | %s | %s | %s | %s | %s | [apply](%s) | `%s` |'
      % (r['n'], star, cell(r['company']), cell(r['role']), r['country'], cell(r['city']),
         r['auth'], r['url'], r['folder']))
A('')
A('`*` marks the roles where the advert\'s own requirements match his real record most closely.')
A('')
A('### Why each was accepted')
A('')
for r in rows:
    A('- **%d. %s, %s** - %s' % (r['n'], cell(r['company']), cell(r['city']), r['note']))
A('')
A('## Direct-source applications (%d)' % len(DIRECT))
A('')
A('| Role | Employer | City | Country | Deadline | Work authorisation | Folder |')
A('|---|---|---|---|---|---|---|')
for d in sorted(DIRECT, key=lambda x: x['folder']):
    A('| %s | %s | %s | %s | %s | %s | `%s` |'
      % (cell(d['role']), cell(d['employer']), d['city'], d['country'],
         d['deadline'], cell(d['auth']), d['folder']))
A('')
A('Full detail, including the advertisement links, how to apply and the gaps each letter '
  'admits, is in `APPLICATIONS_DOSSIER.md`.')
A('')

io.open(os.path.join(DEST, 'APPLICATIONS.md'), 'w', encoding='utf-8').write('\n'.join(L))

with io.open(os.path.join(DEST, 'applications.csv'), 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f)
    w.writerow(['n', 'source', 'company', 'role', 'country', 'city', 'work_authorisation',
                'deadline', 'link', 'folder', 'applied_on', 'status', 'notes'])
    for r in rows:
        w.writerow([r['n'], r['src'], r['company'], r['role'], r['country'], r['city'],
                    r['auth'], '', r['url'], r['folder'], '', '', r['note']])
    for d in sorted(DIRECT, key=lambda x: x['folder']):
        w.writerow(['', 'direct', d['employer'], d['role'], d['country'], d['city'],
                    d['auth'], d['deadline'], d['url'], d['folder'], '', '', d['apply']])

print('wrote APPLICATIONS.md and applications.csv')
print('LinkedIn rows: %d | direct rows: %d' % (len(rows), len(DIRECT)))
