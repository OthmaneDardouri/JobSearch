# -*- coding: utf-8 -*-
"""Print the decision-relevant part of a JD: the requirements/qualifications block,
plus any sentence carrying a years figure, a named technology he lacks, an eligibility
bar, or a language demand. Used for the manual read of every shortlisted role."""
import json, io, re, sys, os

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
SP = os.path.dirname(os.path.abspath(__file__))
RUN = os.path.join(os.path.dirname(SP), 'pm')
jd = {r['id']: r for r in json.load(io.open(os.path.join(RUN, 'jds.json'), encoding='utf-8'))}

REQ_HEAD = re.compile(
    r"(requirements|qualifications|what you.{0,15}ll need|what we.{0,15}re looking for"
    r"|who you are|your profile|about you|skills|you have|we expect|must have|your tasks"
    r"|profilo|requisiti|competenze|you bring|what you bring|experience|responsibilities)", re.I)

FLAG = re.compile(
    r"(?i)(\d+\s*\+?\s*(?:-|to)?\s*\d*\s*years?|\bAWS\b|\bGCP\b|Google Cloud|Kubernetes|Spark"
    r"|Databricks|Snowflake|\bdbt\b|Power ?BI|Microsoft Fabric|TypeScript|JavaScript|React"
    r"|\bGo\b|Rust|C#|\.NET|Appian|UiPath|Salesforce|clearance|citizen|visa|sponsor"
    r"|right to work|PhD|publication|German|French|Dutch|Swedish|Danish|Norwegian|Finnish"
    r"|Japanese|Mandarin|Chinese|fluent|native|intern|graduate|junior|entry.level"
    r"|reinforcement learning|diffusion|recommend)")


def show(i, n=1500):
    r = jd.get(i)
    if not r:
        print('!! %s not found' % i)
        return
    b = re.sub(r'[ \t]+', ' ', r.get('body', ''))
    print('=' * 100)
    print('%s | %s' % (i, r['title']))
    print('%s | %s | %s' % (r['company'], r['location'], r['country']))
    print('criteria: %s' % r.get('criteria'))
    m = REQ_HEAD.search(b)
    seg = b[m.start():m.start() + n] if m else b[:n]
    print('--- requirements ---')
    print(re.sub(r'\s*\n\s*', ' | ', seg).strip())
    print('--- flagged sentences ---')
    seen = set()
    for mm in FLAG.finditer(b):
        s = max(0, mm.start() - 110)
        e = min(len(b), mm.end() + 110)
        frag = re.sub(r'\s+', ' ', b[s:e]).strip()
        key = frag[:60]
        if key in seen:
            continue
        seen.add(key)
        print('   *', frag)
        if len(seen) > 13:
            break
    print()


if __name__ == '__main__':
    n = 1500
    args = sys.argv[1:]
    if args and args[0].startswith('-n'):
        n = int(args[0][2:])
        args = args[1:]
    for i in args:
        show(i, n)
