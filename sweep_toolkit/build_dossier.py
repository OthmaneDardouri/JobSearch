# -*- coding: utf-8 -*-
"""Build one readable Markdown dossier for a batch: every role, link, deadline and
eligibility note, with the full text of every cover letter and CV appended.

The prose is pulled straight out of the generated .tex, so the dossier cannot drift
from what was actually compiled and sent.
"""
import io, os, re, sys, json

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
SP = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(SP)
ROOT = os.path.join(BASE, 'Applications_24hSweep', '2026-09-12')


def _braced(s, i):
    """Return (content, index_after) for the {...} group starting at s[i] == '{',
    counting nested braces. A plain non-greedy regex truncates every bullet that
    contains \\textbf{...}, which silently ate half of them."""
    assert s[i] == '{'
    depth, j = 0, i
    while j < len(s):
        if s[j] == '{' and (j == 0 or s[j - 1] != '\\'):
            depth += 1
        elif s[j] == '}' and s[j - 1] != '\\':
            depth -= 1
            if depth == 0:
                return s[i + 1:j], j + 1
        j += 1
    return s[i + 1:], len(s)


def _macro_args(s, name, n):
    """Yield (args, end_index) for each \\name{..}x n, brace-balanced."""
    out = []
    for m in re.finditer(r'\\' + name + r'\s*(?=\{)', s):
        i = m.end()
        args = []
        ok = True
        for _ in range(n):
            while i < len(s) and s[i] in ' \n\t':
                i += 1
            if i >= len(s) or s[i] != '{':
                ok = False
                break
            a, i = _braced(s, i)
            args.append(a)
        if ok:
            out.append((args, m.start(), i))
    return out


def _inline(t):
    t = re.sub(r'\\(vspace|hspace)\s*\{[^{}]*\}', ' ', t)
    t = re.sub(r'\\href\{[^}]*\}\{\\underline\{([^}]*)\}\}', r'\1', t)
    t = re.sub(r'\\href\{([^}]*)\}\{([^}]*)\}', r'\2', t)
    t = re.sub(r'\\textbf\{((?:[^{}]|\{[^{}]*\})*)\}', r'**\1**', t)
    t = re.sub(r'\\emph\{([^{}]*)\}', r'*\1*', t)
    t = re.sub(r'\\textit\{([^{}]*)\}', r'*\1*', t)
    t = t.replace(r'$|$', '|').replace(r'\\', ' ')
    t = t.replace(r'\&', '&').replace(r'\%', '%').replace(r'\_', '_').replace(r'\#', '#')
    t = re.sub(r'\\[a-zA-Z]+\*?(\[[^\]]*\])?', '', t)
    t = t.replace('{', '').replace('}', '')
    return re.sub(r'[ \t]+', ' ', t).strip()


def letter_md(path):
    s = io.open(path, encoding='utf-8').read()
    body = s.split(r'\begin{document}')[-1].split(r'\end{document}')[0]
    body = re.sub(r'\\begin\{center\}.*?\\end\{center\}', '', body, flags=re.S)
    body = re.sub(r'%.*', '', body)
    paras = [p.strip() for p in re.split(r'\n\s*\n', body) if p.strip()]
    out = []
    for p in paras:
        p = _inline(p)
        if not p or re.fullmatch(r'[\d.]+pt', p):
            continue
        out.append(p)
    return '\n\n'.join(out)


def _items(chunk):
    return [_inline(a[0]) for a, _s, _e in _macro_args(chunk, 'resumeItem', 1)]


def cv_md(path):
    s = io.open(path, encoding='utf-8').read()
    body = s.split(r'\begin{document}')[-1].split(r'\end{document}')[0]
    body = re.sub(r'%[^\n]*', '', body)
    out = []

    m = re.search(r'\\begin\{center\}(.*?)\\end\{center\}', body, re.S)
    if m:
        head = [_inline(x) for x in m.group(1).split('\n') if _inline(x)]
        out.append('**' + head[0].replace('**', '').strip() + '**' if head else '')
        for h in head[1:]:
            out.append(h)
        out.append('')

    for sec in re.split(r'\\section\{', body)[1:]:
        name, rest = sec.split('}', 1)
        out.append('#### ' + name)
        if name in ('Summary', 'Profilo', 'Technical Skills', 'Competenze Tecniche'):
            txt = re.sub(r'\\(begin|end)\{itemize\}(\[[^\]]*\])?', '', rest)
            for line in txt.split('\\\\'):
                line = _inline(line)
                if line:
                    out.append('- ' + line if name.startswith(('Technical', 'Competenze')) else line)
            out.append('')
            continue
        subs = _macro_args(rest, 'resumeSubheading', 4)
        for k, (args, st, en) in enumerate(subs):
            org, loc, role, dates = [_inline(x) for x in args]
            nxt = subs[k + 1][1] if k + 1 < len(subs) else len(rest)
            out.append('')
            out.append('**%s** - %s' % (org, loc))
            out.append('*%s* | %s' % (role, dates))
            out.extend('- ' + i for i in _items(rest[en:nxt]))
        projs = _macro_args(rest, 'resumeProjectHeading', 2)
        for k, (args, st, en) in enumerate(projs):
            nxt = projs[k + 1][1] if k + 1 < len(projs) else len(rest)
            out.append('')
            out.append('**' + _inline(args[0]).replace('**', '') + '**')
            out.extend('- ' + i for i in _items(rest[en:nxt]))
        out.append('')
    return '\n'.join(x for x in out if x is not None).strip()


def leaf_folders():
    out = []
    for dp, dn, fn in os.walk(ROOT):
        if any(x.endswith('.tex') for x in fn):
            out.append(os.path.relpath(dp, ROOT).replace('\\', '/'))
    return sorted(out)


def files_for(folder):
    d = os.path.join(ROOT, folder)
    cv = [x for x in os.listdir(d) if x.startswith('CV_') and x.endswith('.tex')][0]
    cl = [x for x in os.listdir(d) if x.startswith('CoverLetter_') and x.endswith('.tex')][0]
    return os.path.join(d, cv), os.path.join(d, cl)


if __name__ == '__main__':
    for f in leaf_folders():
        cv, cl = files_for(f)
        print('====', f)
        print(letter_md(cl)[:200])
        print('---')
        print(cv_md(cv)[:200])
        print()
