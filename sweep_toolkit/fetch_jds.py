# -*- coding: utf-8 -*-
"""Fetch every job description surviving the title screen.

Serialized with a 1400 ms minimum gap (parallel workers produce ~80 percent HTTP 429
and are strictly slower). Appends to jds.json as it goes and skips anything already
fetched, so it can be killed and restarted without losing work.
"""
import json, io, os, re, sys, time, html, urllib.request, urllib.error

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
SP = os.path.dirname(os.path.abspath(__file__))
RUN = os.path.join(os.path.dirname(SP), 'pm')
OUT = os.path.join(RUN, 'jds.json')

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) "
      "Chrome/124.0.0.0 Safari/537.36")
_last = [0.0]


def save_json(obj, path):
    """2026-12-06: atomic save. Write a temp file, then rename over the target, so a
    power cut mid-write can never leave a half-written (unreadable) checkpoint."""
    tmp = path + '.tmp'
    with io.open(tmp, 'w', encoding='utf-8') as f:
        json.dump(obj, f, ensure_ascii=False)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, path)


def get(url, gap=1.4):
    wait = gap - (time.time() - _last[0])
    if wait > 0:
        time.sleep(wait)
    _last[0] = time.time()
    req = urllib.request.Request(url, headers={
        'User-Agent': UA, 'Accept': 'text/html,application/xhtml+xml,*/*',
        'Accept-Language': 'en-US,en;q=0.9'})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=40) as f:
                return f.read().decode('utf-8', 'replace'), None
        except urllib.error.HTTPError as e:
            if e.code == 429:
                print('    429 retry %d (sleep %d s)' % (attempt + 1, 25 * (attempt + 1)), flush=True)
                time.sleep(25 * (attempt + 1))
                _last[0] = time.time()
                continue
            if e.code in (404, 410):
                return None, 'HTTP %d' % e.code
            time.sleep(4)
        except Exception as ex:
            last = str(ex)[:80]
            time.sleep(4)
    return None, 'fetch failed'


BODY_RE = re.compile(
    r'<div[^>]*class="[^"]*(?:show-more-less-html__markup|description__text)[^"]*"[^>]*>(.*?)</div>\s*(?:<div|</section)',
    re.S)
CRIT_RE = re.compile(
    r'<h3[^>]*description__job-criteria-subheader[^>]*>(.*?)</h3>\s*'
    r'<span[^>]*description__job-criteria-text[^>]*>(.*?)</span>', re.S)
CO_RE = re.compile(r'<a[^>]*topcard__org-name-link[^>]*>(.*?)</a>', re.S)
CO_RE2 = re.compile(r'<span[^>]*topcard__flavor(?![^"]*bullet)[^"]*"[^>]*>(.*?)</span>', re.S)
LOC_RE = re.compile(r'<span[^>]*topcard__flavor--bullet[^>]*>(.*?)</span>', re.S)
TITLE_RE = re.compile(r'<h[12][^>]*topcard__title[^>]*>(.*?)</h[12]>', re.S)


def detag(s):
    s = re.sub(r'(?i)<br\s*/?>', '\n', s)
    s = re.sub(r'(?i)</(p|li|ul|ol|div|h\d|tr)>', '\n', s)
    s = re.sub(r'(?i)<li[^>]*>', '- ', s)
    s = re.sub(r'<[^>]+>', '', s)
    s = html.unescape(s)
    s = s.replace(' ', ' ')
    s = re.sub(r'[ \t]+', ' ', s)
    s = re.sub(r'\n\s*\n\s*\n+', '\n\n', s)
    return s.strip()


def parse_jd(t):
    rec = {}
    m = BODY_RE.search(t)
    rec['body'] = detag(m.group(1)) if m else ''
    crit = {}
    for k, v in CRIT_RE.findall(t):
        crit[detag(k)] = detag(v)
    rec['criteria'] = crit
    m = CO_RE.search(t) or CO_RE2.search(t)
    if m:
        rec['company_jd'] = detag(m.group(1))
    m = LOC_RE.search(t)
    if m:
        rec['location_jd'] = detag(m.group(1))
    m = TITLE_RE.search(t)
    if m:
        rec['title_jd'] = detag(m.group(1))
    return rec


def main():
    todo = json.load(io.open(os.path.join(RUN, 'tofetch.json'), encoding='utf-8'))
    done = {}
    if os.path.exists(OUT):
        for r in json.load(io.open(OUT, encoding='utf-8')):
            # 2026-10-14: a 429 streak used to be saved as 'fetch failed' and then skipped
            # forever on resume. Retry those; keep 404/410 and too-short bodies as final.
            if r.get('err') == 'fetch failed':
                continue
            done[r['id']] = r
    pending = [c for c in todo if c['id'] not in done]
    print('to fetch %d | already have %d' % (len(pending), len(done)), flush=True)

    n = 0
    streak = 0
    for c in pending:
        t, err = get('https://www.linkedin.com/jobs-guest/jobs/api/jobPosting/%s' % c['id'])
        # rate-limit cool-down: pause and retry the same id instead of recording a failure
        while t is None and err == 'fetch failed' and streak < 6:
            streak += 1
            print('  rate limited, cooling down %d s (streak %d)' % (300 * streak, streak), flush=True)
            time.sleep(300 * streak)
            t, err = get('https://www.linkedin.com/jobs-guest/jobs/api/jobPosting/%s' % c['id'])
        if t is not None:
            streak = 0
        rec = {'id': c['id'], 'title': c['title'], 'company': c['company'],
               'location': c['location'], 'country': c['country'],
               'posted': c.get('posted', ''), 'kw': c.get('kw', []),
               'is_doc_title': c.get('is_doc_title', False)}
        if t is None:
            rec.update({'body': '', 'criteria': {}, 'err': err or 'fetch failed'})
        else:
            p = parse_jd(t)
            rec['body'] = p['body']
            rec['criteria'] = p['criteria']
            # the JD page is more reliable than the search card for these
            if p.get('company_jd'):
                rec['company'] = p['company_jd']
            if p.get('location_jd'):
                rec['location'] = p['location_jd']
            if p.get('title_jd'):
                rec['title'] = p['title_jd']
            if len(rec['body']) < 200:
                rec['err'] = 'body too short (%d chars)' % len(rec['body'])
        done[rec['id']] = rec
        n += 1
        save_json(list(done.values()), OUT)  # 2026-12-06: checkpoint after every JD
        if n % 25 == 0 or n == len(pending):
            ok = sum(1 for r in done.values() if not r.get('err'))
            print('%5d/%d fetched | usable %d' % (n, len(pending), ok), flush=True)
    save_json(list(done.values()), OUT)
    ok = sum(1 for r in done.values() if not r.get('err'))
    print('DONE. jds=%d usable=%d failed=%d' % (len(done), ok, len(done) - ok), flush=True)


if __name__ == '__main__':
    main()
