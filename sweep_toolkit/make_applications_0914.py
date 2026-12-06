# -*- coding: utf-8 -*-
"""APPLICATIONS.md + applications.csv for the 2026-09-14 sweep. sizeless (built
2026-09-12, no jd_id then, now identified as id 4464738495) is listed separately
since it lives in the previous date folder."""
import io, json, os, csv, collections

SP = os.path.dirname(os.path.abspath(__file__))
DEST = r"C:\Users\othma\Documents\JobSearching\Applications_24hSweep\2026-09-14"
RUN = os.path.join(os.path.dirname(SP), 'pm')

jd = {r['id']: r for r in json.load(io.open(os.path.join(RUN, 'jds.json'), encoding='utf-8'))}
rows = json.load(io.open(os.path.join(RUN, 'accepted_links.json'), encoding='utf-8'))

CC_NAME = {
    'IT': 'Italy', 'CH': 'Switzerland', 'DE': 'Germany', 'SE': 'Sweden',
    'NL': 'Netherlands', 'DK': 'Denmark', 'FI': 'Finland', 'BE': 'Belgium',
    'IE': 'Ireland', 'UK': 'United Kingdom', 'AE': 'United Arab Emirates',
    'JP': 'Japan', 'SG': 'Singapore', 'CN': 'China', 'CA': 'Canada', 'AU': 'Australia',
    'AT': 'Austria', 'FR': 'France', 'NO': 'Norway',
}
EU = {'IT', 'CH', 'DE', 'SE', 'NL', 'DK', 'FI', 'BE', 'IE', 'AT', 'FR'}
AUTH = {'UK': 'Sponsorship needed', 'AE': 'Work visa needed', 'JP': 'Work visa needed',
        'SG': 'Employment pass needed', 'CN': 'Work visa needed', 'CA': 'Work permit needed',
        'AU': 'Work visa needed'}

TOP = {
 2: 'ONNX/quantization edge deployment matches TensorFlow Lite/ONNX/TVM ask directly',
 9: 'GNN + PyTorch Geometric is your exact Toyota mesh-GNN work, applied to a new domain',
 10: 'Edge deployment, quantization and ONNX asked for almost verbatim',
 16: '"Rare junior role" explicitly stated; LLM eval is your RAG evaluation work',
 17: 'Anomaly/defect detection on PyTorch/OpenCV matches your CV pipeline work exactly',
 20: 'NLP + RAG + generative AI for knowledge extraction, no years bar',
}

recs = []
for folder, jid in rows:
    r = jd.get(jid)
    if not r:
        continue
    loc = r['location'].strip()
    city = loc.split(',')[0].strip()
    if folder.startswith('2026-09-12/'):
        n, cc, disp_folder = 0, 'CH', folder
    else:
        n = int(folder.split('/')[-1].split('_')[0])
        cc = folder.rsplit('_', 1)[-1]
        disp_folder = folder
    recs.append({
        'n': n, 'company': r['company'].strip(), 'role': r['title'].strip(),
        'country': CC_NAME[cc], 'cc': cc, 'city': city, 'location': loc,
        'url': 'https://www.linkedin.com/jobs/view/%s' % jid, 'jid': jid,
        'folder': disp_folder,
        'auth': 'EU citizen, none needed' if cc in EU else AUTH[cc],
        'note': TOP.get(n, ''),
        'built_today': not folder.startswith('2026-09-12/'),
    })
recs.sort(key=lambda x: (not x['built_today'], x['n']))


def cell(t):
    return t.replace('|', '/').replace('\n', ' ').strip()


new_recs = [r for r in recs if r['built_today']]
L = []
L.append('# Applications ready to send, 2026-09-14')
L.append('')
L.append('**Sweep:** LinkedIn, 2026-09-14. **Built:** %d applications today, %d PDFs '
         '(one 2-page CV and one 1-page cover letter each).' % (len(new_recs), len(new_recs) * 2))
L.append('')
L.append('All files live in `Applications_24hSweep/2026-09-14/LinkedIn/` in the numbered folder '
         'shown in the last column. Nothing here duplicates any earlier sweep '
         '(2026-09-10, 2026-09-11 morning and evening, or 2026-09-12).')
L.append('')

L.append('## Send these first')
L.append('')
L.append('Roles where the job description matches work you have actually done.')
L.append('')
L.append('| # | Company | Role | Where | Why it fits | Link |')
L.append('|---:|---|---|---|---|---|')
for r in new_recs:
    if r['note']:
        L.append('| %d | **%s** | %s | %s, %s | %s | [apply](%s) |'
                 % (r['n'], cell(r['company']), cell(r['role']), cell(r['city']),
                    r['country'], r['note'], r['url']))
L.append('')

L.append('## All %d applications built today' % len(new_recs))
L.append('')
L.append('| # | Company | Role | Country | City | Work authorisation | Link | Folder |')
L.append('|---:|---|---|---|---|---|---|---|')
for r in new_recs:
    star = ' \u2b50' if r['note'] else ''
    L.append('| %d%s | %s | %s | %s | %s | %s | [apply](%s) | `%s` |'
             % (r['n'], star, cell(r['company']), cell(r['role']), r['country'],
                cell(r['city']), r['auth'], r['url'], r['folder']))
L.append('')

by_cc = collections.Counter(r['cc'] for r in new_recs)
L.append('## Count by country')
L.append('')
L.append('| Country | Applications | Work authorisation |')
L.append('|---|---:|---|')
for cc, cnt in sorted(by_cc.items(), key=lambda x: (-x[1], CC_NAME[x[0]])):
    L.append('| %s | %d | %s |' % (CC_NAME[cc], cnt,
             'EU citizen, none needed' if cc in EU else AUTH[cc]))
L.append('| **Total** | **%d** | |' % len(new_recs))
L.append('')

L.append('## Also applied today, from the 2026-09-12 batch')
L.append('')
L.append('sizeless (AI Engineer, Zurich) was built on 2026-09-12 from a JD you pasted directly, '
         'before its LinkedIn id was known. The role turned up again in today\'s sweep, so its id '
         '(4464738495) is now on record and it has been folded into the dedupe files. It is not '
         'rebuilt here; the existing files are in '
         '`Applications_24hSweep/2026-09-12/Direct/01_sizeless_AIEngineer_Zurich_CH/`.')
L.append('')

L.append('## Tracking')
L.append('')
L.append('`applications.csv` in this folder has the same table with empty '
         '`applied_on`, `status` and `notes` columns, ready to open in a spreadsheet.')
L.append('')
L.append('Full method, rejection counts, PhD section and the honest list of what each cover '
         'letter discloses is in `SWEEP_REPORT.md`.')
L.append('')

io.open(os.path.join(DEST, 'APPLICATIONS.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')

with io.open(os.path.join(DEST, 'applications.csv'), 'w', encoding='utf-8-sig', newline='') as fh:
    w = csv.writer(fh)
    w.writerow(['n', 'company', 'role', 'country', 'city', 'work_authorisation',
                'priority', 'linkedin_url', 'folder', 'applied_on', 'status', 'notes'])
    for r in new_recs:
        w.writerow([r['n'], r['company'], r['role'], r['country'], r['city'], r['auth'],
                    'TOP' if r['note'] else '', r['url'], r['folder'], '', '', ''])

print('wrote APPLICATIONS.md and applications.csv:', len(new_recs), 'rows')
