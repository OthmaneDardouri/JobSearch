# -*- coding: utf-8 -*-
"""Compile every .tex under the sweep date folder from inside its own directory,
then report page counts and any failures."""
import os, re, io, subprocess, sys

ROOT = r"C:\Users\othma\Documents\JobSearching\Applications_24hSweep\2026-12-06"
only = sys.argv[1] if len(sys.argv) > 1 else None

def _leaf_dirs(root):
    """Every directory that directly contains .tex files, so category
    subfolders (ESA_Space/, Bosch_PhD/) compile like flat ones."""
    out = []
    for dirpath, dirnames, filenames in os.walk(root):
        if any(f.endswith('.tex') for f in filenames):
            out.append(os.path.relpath(dirpath, root))
    return sorted(out)


ok, bad = [], []
for folder in _leaf_dirs(ROOT):
    d = os.path.join(ROOT, folder)
    if not os.path.isdir(d):
        continue
    if only and not folder.startswith(tuple(only.split(','))):
        continue
    for fn in sorted(os.listdir(d)):
        if not fn.endswith('.tex'):
            continue
        base = fn[:-4]
        pdf = os.path.join(d, base + '.pdf')
        if os.path.exists(pdf) and os.path.getmtime(pdf) > os.path.getmtime(os.path.join(d, fn)):
            pass  # still recompile to be safe
        r = subprocess.run(['pdflatex', '-interaction=nonstopmode', '-halt-on-error', fn],
                           cwd=d, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        pages = None
        logp = os.path.join(d, base + '.log')
        if os.path.exists(logp):
            t = io.open(logp, encoding='utf-8', errors='replace').read()
            # pdflatex hard-wraps log lines at ~79 chars, which can split
            # "(2 pages"; flatten first, then match.
            flat = t.replace(chr(10), '')
            m = re.search(r'Output written on .{0,240}?\((\d+) page', flat)
            if m:
                pages = int(m.group(1))
        want = 2 if base.startswith('CV_') else 1
        if r.returncode != 0 or not os.path.exists(pdf):
            bad.append((folder, fn, 'COMPILE FAILED rc=%s' % r.returncode))
        elif pages != want:
            bad.append((folder, fn, 'pages=%s expected %s' % (pages, want)))
        else:
            ok.append((folder, fn, pages))

print('OK: %d' % len(ok))
for b in bad:
    print('PROBLEM:', ' | '.join(str(x) for x in b))
print('problems: %d' % len(bad))
