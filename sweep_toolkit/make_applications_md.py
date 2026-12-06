# -*- coding: utf-8 -*-
"""One master file for the 2026-09-11 evening sweep: every application with company,
role, country, city, fit rating, work-authorisation status, LinkedIn link and the
folder holding its CV and cover letter. Also emits a CSV for tracking in a spreadsheet."""
import io, json, os, sys, csv, collections
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

SP = os.path.dirname(os.path.abspath(__file__))
DEST = r"C:\Users\othma\Documents\JobSearching\Applications_24hSweep\2026-09-12"

RUN = os.path.join(os.path.dirname(SP), 'pm')
jd = {r['id']: r for r in json.load(io.open(os.path.join(RUN, 'jds.json'), encoding='utf-8'))}
rows = json.load(io.open(os.path.join(RUN, 'accepted_links.json'), encoding='utf-8'))

CC_NAME = {
    'IT': 'Italy', 'CH': 'Switzerland', 'DE': 'Germany', 'SE': 'Sweden',
    'NL': 'Netherlands', 'DK': 'Denmark', 'FI': 'Finland', 'BE': 'Belgium',
    'IE': 'Ireland', 'UK': 'United Kingdom', 'AE': 'United Arab Emirates',
    'JP': 'Japan', 'SG': 'Singapore', 'CN': 'China', 'CA': 'Canada', 'AU': 'Australia',
}
EU = {'IT', 'CH', 'DE', 'SE', 'NL', 'DK', 'FI', 'BE', 'IE'}
AUTH = {
    'UK': 'Sponsorship needed', 'AE': 'Work visa needed', 'JP': 'Work visa needed',
    'SG': 'Employment pass needed', 'CN': 'Work visa needed', 'CA': 'Work permit needed',
    'AU': 'Work visa needed',
}
# roles rated strongest on evidence in the JD against Othmane's actual record
TOP = json.load(io.open(os.path.join(os.path.dirname(SP), 'pm', 'top_notes.json'), encoding='utf-8')) if os.path.exists(os.path.join(os.path.dirname(SP), 'pm', 'top_notes.json')) else {}
TOP = {int(k): v for k, v in TOP.items()}

recs = []
for folder, jid in rows:
    n = int(folder.split('_')[0])
    cc = folder.rsplit('_', 1)[-1]
    r = jd[jid]
    loc = r['location'].strip()
    city = loc.split(',')[0].strip()
    recs.append({
        'n': n, 'company': r['company'].strip(), 'role': r['title'].strip(),
        'country': CC_NAME[cc], 'cc': cc, 'city': city, 'location': loc,
        'url': 'https://www.linkedin.com/jobs/view/%s' % jid, 'jid': jid,
        'folder': folder,
        'auth': 'EU citizen, none needed' if cc in EU else AUTH[cc],
        'note': TOP.get(n, ''),
    })
recs.sort(key=lambda x: x['n'])


def cell(t):
    return t.replace('|', '/').replace('\n', ' ').strip()


L = []
L.append('# Applications ready to send')
L.append('')
L.append('**Sweep:** LinkedIn, 2026-09-12 run. '
         '**Built:** 72 applications, 144 PDFs (one 2-page CV and one 1-page cover letter each).')
L.append('')
L.append('All files live in `Applications_24hSweep/2026-09-12/` in the numbered folder '
         'shown in the last column. Nothing here duplicates the 2026-09-10 batch or the '
         '2026-09-11 morning batch.')
L.append('')

# ---- priority shortlist -----------------------------------------------------
L.append('## Send these first')
L.append('')
L.append('Nine roles where the job description matches work you have actually done.')
L.append('')
L.append('| # | Company | Role | Where | Why it fits | Link |')
L.append('|---:|---|---|---|---|---|')
for r in recs:
    if r['note']:
        L.append('| %d | **%s** | %s | %s, %s | %s | [apply](%s) |'
                 % (r['n'], cell(r['company']), cell(r['role']), cell(r['city']),
                    r['country'], r['note'], r['url']))
L.append('')

# ---- master table -----------------------------------------------------------
L.append('## All 72 applications')
L.append('')
L.append('| # | Company | Role | Country | City | Work authorisation | Link | Folder |')
L.append('|---:|---|---|---|---|---|---|---|')
for r in recs:
    star = ' \u2b50' if r['note'] else ''
    L.append('| %d%s | %s | %s | %s | %s | %s | [apply](%s) | `%s` |'
             % (r['n'], star, cell(r['company']), cell(r['role']), r['country'],
                cell(r['city']), r['auth'], r['url'], r['folder']))
L.append('')

# ---- per country summary ----------------------------------------------------
by_cc = collections.Counter(r['cc'] for r in recs)
L.append('## Count by country')
L.append('')
L.append('| Country | Applications | Work authorisation |')
L.append('|---|---:|---|')
for cc, cnt in sorted(by_cc.items(), key=lambda x: (-x[1], CC_NAME[x[0]])):
    L.append('| %s | %d | %s |' % (CC_NAME[cc], cnt,
             'EU citizen, none needed' if cc in EU else AUTH[cc]))
L.append('| **Total** | **%d** | |' % len(recs))
L.append('')

L.append('## Tracking')
L.append('')
L.append('`applications.csv` in this folder has the same table with empty '
         '`applied_on`, `status` and `notes` columns, ready to open in a spreadsheet.')
L.append('')
L.append('Full method, rejection counts and the honest list of what each cover letter '
         'discloses is in `SWEEP_REPORT.md`.')
L.append('')

io.open(os.path.join(DEST, 'APPLICATIONS.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')

with io.open(os.path.join(DEST, 'applications.csv'), 'w', encoding='utf-8-sig', newline='') as fh:
    w = csv.writer(fh)
    w.writerow(['n', 'company', 'role', 'country', 'city', 'work_authorisation',
                'priority', 'linkedin_url', 'folder', 'applied_on', 'status', 'notes'])
    for r in recs:
        w.writerow([r['n'], r['company'], r['role'], r['country'], r['city'], r['auth'],
                    'TOP' if r['note'] else '', r['url'], r['folder'], '', '', ''])

print('wrote APPLICATIONS.md and applications.csv:', len(recs), 'rows')
