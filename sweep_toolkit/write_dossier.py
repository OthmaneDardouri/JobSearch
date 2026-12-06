# -*- coding: utf-8 -*-
"""Assemble APPLICATIONS_DOSSIER.md for the 2026-09-12 direct-source batch."""
import io, os, sys, json

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
SP = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, SP)
import build_dossier as B
from dossier_meta import ACCEPTED, REJECTED, ALREADY_APPLIED, REFEREES

OUT = os.path.join(B.ROOT, 'APPLICATIONS_DOSSIER.md')
L = []
A = L.append

A('# Job Applications Dossier')
A('')
A('**Othmane Dardouri** | +39 327 398 8788 | othmane.dardouri2@gmail.com')
A('[linkedin.com/in/dardouriotto](https://www.linkedin.com/in/dardouriotto) | '
  '[github.com/OthmaneDardouri](https://github.com/OthmaneDardouri)')
A('')
A('**Batch:** 2026-09-12, direct-source (Bosch job portal + space-sector posts you supplied). ')
A('**Location on disk:** `Applications_24hSweep/2026-09-12/`')
A('')
A('Every role below was judged by reading the live advertisement in full, never from the '
  'job title. Each entry states why it was accepted and what the cover letter openly admits '
  'he does not have.')
A('')
A('---')
A('')

# ---------------------------------------------------------------- act now
A('## 1. Do these first')
A('')
A('| Priority | Role | Employer | Deadline | Why now |')
A('|---|---|---|---|---|')
A('| 1 | Data Processing Operations Engineer 26157 | CS GROUP / HE Space | **15 Sep 2026** '
  '| Closes in days. You had it noted as March 2027; the live page says 15 September |')
A('| 2 | AI Space Engineer | Thales, Rome | none stated | Best fit in the whole batch, '
  'and no visa question |')
A('| 3 | PhD Agentic AI for ASIC Development | Bosch, Dresden | rolling | The one PhD whose '
  '*mandatory* requirement is your actual strength |')
A('| 4 | Data Processing Engineer | Starion, Darmstadt | 28 Sep 2026 | No years bar stated |')
A('| 5 | Spacecraft Operations Engineer 26130 | CS GROUP / HE Space | 30 Sep 2026 | Stretch, '
  'apply only if you want the ops route |')
A('')
A('> **Blocker to clear:** Prof. Boreale\'s personal email is not in `References.pdf`. Most '
  'PhD portals require a direct referee address. Ask him for it.')
A('')
A('---')
A('')

# ---------------------------------------------------------------- accepted
space = [r for r in ACCEPTED if r['folder'].startswith('ESA_Space')]
bosch = [r for r in ACCEPTED if r['folder'].startswith('Bosch_PhD')]


def block(rows, title, intro):
    A('## %s' % title)
    A('')
    A(intro)
    A('')
    for r in sorted(rows, key=lambda x: x['rank']):
        A('### %s' % r['role'])
        A('')
        A('| | |')
        A('|---|---|')
        A('| **Employer** | %s |' % r['employer'])
        A('| **Location** | %s, %s |' % (r['city'], r['country']))
        A('| **Deadline** | %s |' % r['deadline'])
        A('| **Work authorisation** | %s |' % r['auth'])
        A('| **Advertisement** | [open posting](%s) |' % r['url'])
        A('| **Files** | `%s/` |' % r['folder'])
        A('| **How to apply** | %s |' % r['apply'].replace('|', '/'))
        A('')
        A('**Why this one:** %s' % r['verdict'])
        A('')
        A('**Stated openly in the cover letter as gaps:**')
        A('')
        for g in r['gaps']:
            A('- %s' % g)
        A('')
    A('---')
    A('')


block(space, '2. Space sector (4 applications)',
      'Verified against each live advertisement on 2026-09-12.')
block(bosch, '3. Bosch doctoral positions (3 applications)',
      'From `jobs.bosch.de` (31 hits for "PhD"). These are the three you have **not** '
      'already applied to and which are genuinely AI/ML. All carry your two named referees.')

# ---------------------------------------------------------------- already applied
A('## 4. Already applied, deliberately skipped')
A('')
A('| Employer | Role | Location | Note |')
A('|---|---|---|---|')
for e, ro, ci, note in ALREADY_APPLIED:
    A('| %s | %s | %s | %s |' % (e, ro, ci, note))
A('')
A('---')
A('')

# ---------------------------------------------------------------- rejected
A('## 5. Ruled out, with the reason')
A('')
A('Nothing was dropped silently. Each of these was read in full first.')
A('')
A('| Employer | Role | Location | Deadline | Reason |')
A('|---|---|---|---|---|')
for e, ro, ci, dl, url, why in REJECTED:
    A('| %s | [%s](%s) | %s | %s | %s |' % (e, ro, url, ci, dl, why.replace('|', '/')))
A('')
A('---')
A('')

# ---------------------------------------------------------------- referees
A('## 6. Referees')
A('')
A('Both letters are signed and in `References.pdf` in the project root.')
A('')
for n, role, contact, note in REFEREES:
    A('**%s** - %s  ' % (n, role))
    A('Contact: %s  ' % contact)
    A('%s' % note)
    A('')
A('---')
A('')

# ---------------------------------------------------------------- appendices
A('## 7. Cover letters, in full')
A('')
for r in ACCEPTED:
    cv, cl = B.files_for(r['folder'])
    A('### %s' % r['role'])
    A('')
    A('*%s, %s, %s | `%s`*' % (r['employer'], r['city'], r['country'],
                               os.path.basename(cl).replace('.tex', '.pdf')))
    A('')
    A(B.letter_md(cl))
    A('')
    A('Othmane Dardouri')
    A('')
    A('---')
    A('')

A('## 8. CVs, in full')
A('')
A('Each CV is tailored: the role line, the summary, the ordering of the experience bullets, '
  'the four projects and the ordering of the skills block all change per advertisement. '
  'Nothing is ever added that he does not genuinely have.')
A('')
for r in ACCEPTED:
    cv, cl = B.files_for(r['folder'])
    A('### CV for %s' % r['role'])
    A('')
    A('*`%s`*' % os.path.basename(cv).replace('.tex', '.pdf'))
    A('')
    A(B.cv_md(cv))
    A('')
    A('---')
    A('')

import json
from sweep_meta import NOTES, TOP, EU, AUTH, AUTH_EU
CC_NAME = {'IT':'Italy','CH':'Switzerland','DE':'Germany','AT':'Austria','SE':'Sweden',
           'UK':'United Kingdom','SG':'Singapore','CA':'Canada'}
jdx = {r['id']: r for r in json.load(io.open(os.path.join(os.path.dirname(SP),'pm','jds.json'),encoding='utf-8'))}
links = json.load(io.open(os.path.join(os.path.dirname(SP),'pm','accepted_links.json'),encoding='utf-8'))
sweep = []
for folder, jid in links:
    leaf = folder.split('/')[-1]; n = int(leaf.split('_')[0]); cc = leaf.rsplit('_',1)[-1]
    r = jdx[jid]; loc = (r['location'] or '').strip()
    sweep.append({'n':n,'folder':folder,'jid':jid,'role':r['title'].strip(),
                  'employer':r['company'].strip(),'city':loc.split(',')[0].strip(),
                  'country':CC_NAME.get(cc,cc),'cc':cc,
                  'auth': AUTH_EU if cc in EU else AUTH.get(cc,'?'),
                  'url':'https://www.linkedin.com/jobs/view/%s' % jid,
                  'note':NOTES.get(n,''),'top':n in TOP})
sweep.sort(key=lambda x:x['n'])

A('## 9. LinkedIn 24-hour sweep: the 23 accepted roles')
A('')
A('19 countries, 429 queries, 8,375 job cards collected, 1,173 job descriptions read in '
  'full, 23 accepted. The complete funnel, every counted rejection reason, the duplicates '
  'collapsed and the defects found in the pipeline are in `SWEEP_REPORT.md`.')
A('')
A('| # | Role | Employer | City | Country | Work authorisation | Advert |')
A('|---|---|---|---|---|---|---|')
for r in sweep:
    A('| %d%s | %s | %s | %s | %s | %s | [link](%s) |'
      % (r['n'], ' *' if r['top'] else '', r['role'].replace('|','/'),
         r['employer'].replace('|','/'), r['city'], r['country'], r['auth'], r['url']))
A('')
A("`*` marks the roles whose stated requirements match his real record most closely.")
A('')
A('### Why each was accepted')
A('')
for r in sweep:
    A('**%d. %s, %s (%s)** - %s' % (r['n'], r['employer'], r['city'], r['country'], r['note']))
    A('')
A('---')
A('')
A('## 10. Cover letters, LinkedIn sweep')
A('')
for r in sweep:
    cv, cl = B.files_for(r['folder'])
    A('### %d. %s' % (r['n'], r['role']))
    A('')
    A('*%s, %s, %s | `%s`*' % (r['employer'], r['city'], r['country'],
                               os.path.basename(cl).replace('.tex','.pdf')))
    A('')
    A(B.letter_md(cl))
    A('')
    A('Othmane Dardouri')
    A('')
    A('---')
    A('')
A('## 11. CVs, LinkedIn sweep')
A('')
for r in sweep:
    cv, cl = B.files_for(r['folder'])
    A('### %d. CV for %s, %s' % (r['n'], r['employer'], r['role']))
    A('')
    A('*`%s`*' % os.path.basename(cv).replace('.tex','.pdf'))
    A('')
    A(B.cv_md(cv))
    A('')
    A('---')
    A('')
A('*Generated 2026-09-12. Every advertisement was read in full before the accept or reject '
  'decision. No skill appears on any CV that Othmane does not genuinely have.*')

io.open(OUT, 'w', encoding='utf-8').write('\n'.join(L))
print('wrote', OUT)
print('lines:', len(L))
