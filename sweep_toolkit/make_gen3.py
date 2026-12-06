# -*- coding: utf-8 -*-
"""Rebuild gen3.py = gen.py (data + macros) upgraded to the v2 master CV:
role line in header, Summary section, ATS-driven skills, jd_id lookup, 2026-09-11 output root.
Written as a file (not a heredoc) so LaTeX backslashes survive intact."""
import io, os, re

SP = os.path.dirname(os.path.abspath(__file__))
src = io.open(SP + '/gen.py', encoding='utf-8').read()

# ---- 1. output root + ats import -------------------------------------------
src = src.replace(r'Applications_24hSweep\2026-09-10', r'Applications_24hSweep\2026-09-11')
src = src.replace("import json, os, sys, io",
                  "import json, os, sys, io\n"
                  "sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))\n"
                  "import ats", 1)

# ---- 2. v2 CV header (role line + full-URL contacts) -----------------------
old_hdr_start = r'    \textbf{\Huge \scshape Othmane Dardouri} \\ \vspace{1pt}'
lines = src.split('\n')
out, i, n = [], 0, 0
while i < len(lines):
    if lines[i] == old_hdr_start:
        out += [
            r'    \textbf{\Huge \scshape Othmane Dardouri} \\ \vspace{2pt}',
            r'    \large ROLELINE_TOKEN \\ \vspace{2pt}',
            r'    \small +39 327 398 8788 $|$',
            r'    \href{mailto:othmane.dardouri2@gmail.com}{\underline{othmane.dardouri2@gmail.com}} \\',
            r'    \href{https://www.linkedin.com/in/dardouriotto}{\underline{linkedin.com/in/dardouriotto}} $|$',
            r'    \href{https://www.github.com/OthmaneDardouri}{\underline{github.com/OthmaneDardouri}}',
        ]
        i += 5
        n += 1
        continue
    out.append(lines[i])
    i += 1
src = '\n'.join(out)
assert n == 1, 'CV header not replaced (n=%d)' % n

# ---- 3. summary text + helpers ---------------------------------------------
helpers = '''
ROLELINE_DEFAULT = "AI / Machine Learning Engineer"

SUMMARY_DEFAULT = {
 "en": ("AI / Machine Learning Engineer with industry experience at the European Space Agency (ESA) and "
        "Toyota Motor Europe, spanning time-series anomaly detection, prognostics and health management "
        "(PHM), retrieval-augmented generation (RAG), computer vision, and graph neural networks. "
        "Master's degree in Artificial Intelligence (110/110 with honours) from the University of "
        "Bologna, with a strong foundation in the mathematics and statistics behind machine learning."),
 "it": ("AI / Machine Learning Engineer con esperienza industriale presso l'Agenzia Spaziale Europea "
        "(ESA) e Toyota Motor Europe, su anomaly detection di serie temporali, prognostics and health "
        "management (PHM), retrieval-augmented generation (RAG), computer vision e graph neural network. "
        "Laurea Magistrale in Artificial Intelligence (110/110 con lode) presso l'Universita di Bologna, "
        "con solide basi matematiche e statistiche alla base del machine learning."),
}
SUMMARY_HEAD = {"en": "Summary", "it": "Profilo"}


def summary_block(role, lang):
    txt = role.get("summary", SUMMARY_DEFAULT[lang])
    bs = chr(92)
    L = []
    L.append("")
    L.append("%-----------SUMMARY-----------")
    L.append(bs + "section{" + SUMMARY_HEAD[lang] + "}")
    L.append(bs + "begin{itemize}[leftmargin=0.15in, label={}]")
    L.append("  " + bs + "small{" + bs + "item{")
    L.append("    " + txt)
    L.append("  }}")
    L.append(bs + "end{itemize}")
    L.append("")
    return "\\n".join(L)

'''
src = src.replace('\nSECTIONS = {', helpers + '\nSECTIONS = {', 1)

# ---- 4. build_cv: substitute role line, emit summary, ATS skills ------------
old = "    out = [CV_PREAMBLE.replace('%(BABEL)s', 'italian' if lang == 'it' else 'english')]"
new = ("    pre = CV_PREAMBLE.replace('%(BABEL)s', 'italian' if lang == 'it' else 'english')\n"
       "    pre = pre.replace('ROLELINE_TOKEN', role.get('roleline', ROLELINE_DEFAULT))\n"
       "    out = [pre]\n"
       "    out.append(summary_block(role, lang))")
assert old in src, 'build_cv preamble anchor missing'
src = src.replace(old, new, 1)

old_sk = "    for line in role['skills']:\n        out.append(\"%s \\\\\\\\\" % line)"
new_sk = ("    skill_lines = role.get('skills')\n"
          "    if role.get('jd_body'):\n"
          "        skill_lines, matched, hits = ats.build_skills_block(role['jd_body'], role.get('jd_title', ''), lang)\n"
          "        role['_ats_matched'] = matched\n"
          "    for line in skill_lines:\n"
          "        out.append(\"%s \\\\\\\\\" % line)")
assert old_sk in src, 'skills anchor missing'
src = src.replace(old_sk, new_sk, 1)

# ---- 5. jd_id -> body lookup ----------------------------------------------
src = src.replace("def load_roles(path):", '''JDS_INDEX = {}


def _load_jds():
    global JDS_INDEX
    if JDS_INDEX:
        return JDS_INDEX
    here = os.path.dirname(os.path.abspath(__file__))
    for r in json.load(io.open(here + '/jds.json', encoding='utf-8')):
        JDS_INDEX[r['id']] = r
    return JDS_INDEX


def load_roles(path):''', 1)

src = src.replace("    roles = load_roles(sys.argv[1])", '''    roles = load_roles(sys.argv[1])
    idx = _load_jds()
    for r in roles:
        if r.get('jd_id') and not r.get('jd_body'):
            s_ = idx.get(r['jd_id'])
            if not s_:
                raise SystemExit('jd_id %s not found in jds.json' % r['jd_id'])
            r['jd_body'] = s_.get('body', '') or ''
            r['jd_title'] = s_.get('title', '')''', 1)

io.open(SP + '/gen3.py', 'w', encoding='utf-8').write(src)

import ast
ast.parse(src)
print('gen3.py written and parses OK')
