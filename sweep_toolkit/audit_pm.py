# -*- coding: utf-8 -*-
"""Audit a sweep's output folder: one CV + one letter per folder, both PDFs present,
no em/en dashes, no unescaped LaTeX specials, every jd_id distinct, and no jd_id that
was already applied to in an earlier run."""
import os, io, re, sys, json, glob, collections
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

SP = os.path.dirname(os.path.abspath(__file__))
DATE = sys.argv[1] if len(sys.argv) > 1 else '2026-09-12'
ROOT = os.path.join(os.path.dirname(SP), 'Applications_24hSweep', DATE)
ROLE_GLOB = sys.argv[2] if len(sys.argv) > 2 else 'roles_d*.py'

problems = []
folders = sorted(os.path.relpath(dp, ROOT) for dp, dn, fn in os.walk(ROOT)
                 if any(x.endswith('.tex') for x in fn))
cvs = letters = 0
for f in folders:
    d = os.path.join(ROOT, f)
    tex = [x for x in os.listdir(d) if x.endswith('.tex')]
    pdf = [x for x in os.listdir(d) if x.endswith('.pdf')]
    cv = [x for x in tex if x.startswith('CV_')]
    cl = [x for x in tex if x.startswith('CoverLetter_')]
    if len(cv) != 1 or len(cl) != 1:
        problems.append('%s: expected 1 CV + 1 letter, got %d/%d' % (f, len(cv), len(cl)))
    if len(pdf) != 2:
        problems.append('%s: expected 2 PDFs, got %d' % (f, len(pdf)))
    cvs += len(cv)
    letters += len(cl)
    for t in tex:
        s = io.open(os.path.join(d, t), encoding='utf-8').read()
        if '—' in s:
            problems.append('%s/%s: EM DASH' % (f, t))
        if '–' in s:
            problems.append('%s/%s: en dash' % (f, t))
        body = s.split(r'\begin{document}')[-1]
        for ch in ('&', '#'):
            for m in re.finditer(r'(?<!\\)' + re.escape(ch), body):
                problems.append('%s/%s: unescaped %s at %d' % (f, t, ch, m.start()))

# jd_id uniqueness across this run's role files
ids = {}
rolefiles = sorted(glob.glob(os.path.join(SP, ROLE_GLOB)))
for rf in rolefiles:
    txt = io.open(rf, encoding='utf-8').read()
    for m in re.finditer(r"'jd_id':\s*'(\d+)'", txt):
        ids.setdefault(m.group(1), []).append(os.path.basename(rf))
dupes = {k: v for k, v in ids.items() if len(v) > 1}

# Never build a second application for something applied to in an EARLIER run.
# This run's own ids are excluded: update_ids.py writes them into applied_job_ids.json at
# the end of the run, so without this the check trips on itself and reports every role in
# the batch as a duplicate.
applied = set(json.load(io.open(os.path.join(SP, 'applied_job_ids.json'), encoding='utf-8')))
acc = os.path.join(os.path.dirname(SP), 'pm', 'accepted_links.json')
this_run = set()
if os.path.exists(acc):
    this_run = {jid for _f, jid in json.load(io.open(acc, encoding='utf-8'))}
overlap = (set(ids) & applied) - this_run

# every folder should correspond to exactly one role entry
nfolders_expected = sum(len(io.open(rf, encoding='utf-8').read().split("'folder':")) - 1
                        for rf in rolefiles)
if nfolders_expected != len(folders):
    problems.append('role entries: %d but folders on disk: %d'
                    % (nfolders_expected, len(folders)))

print('role files : %s' % ([os.path.basename(x) for x in rolefiles] or 'NONE FOUND'))
print('folders: %d | CVs: %d | letters: %d' % (len(folders), cvs, letters))
print('distinct jd_ids: %d' % len(ids))
print('duplicate jd_ids within this batch: %s' % (dupes or 'none'))
print('overlap with applied_job_ids.json: %s' % (sorted(overlap) or 'none'))
print('problems: %d' % len(problems))
for p in problems[:60]:
    print('  -', p)
