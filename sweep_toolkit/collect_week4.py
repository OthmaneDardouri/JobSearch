# -*- coding: utf-8 -*-
"""Scoped, resumable LinkedIn search collector for an ad-hoc quick sweep:
previous 7 days, Germany, Switzerland, Netherlands and Belgium only.
Same mechanics as collect.py (serialized, disk-resumable)."""
import json, io, os, re, sys, time, urllib.request, urllib.error, urllib.parse, collections

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
SP = os.path.dirname(os.path.abspath(__file__))
RUN = os.path.join(os.path.dirname(SP), 'pm')
CARDS = os.path.join(RUN, 'cards.json')
STATE = os.path.join(RUN, 'collect_state.json')

# 2026-11-03 (user decision): previous 7 days, DE/CH/NL/BE only, high-likelihood roles only.
# No PhD, research-assistant, internship or broad local-language keywords.
COUNTRIES = ["Switzerland", "Netherlands", "Belgium", "Germany"]  # 2026-12-06: CH top priority
KW = ["AI Engineer", "Machine Learning Engineer", "Data Scientist", "Data Engineer",
      "Computer Vision Engineer", "LLM Engineer", "MLOps Engineer", "Agentic AI",
      "Artificial Intelligence Engineer", "NLP Engineer", "Deep Learning Engineer",
      "GenAI Engineer", "Applied Scientist", "Software Engineer Machine Learning",
      "Junior AI Engineer", "Junior Machine Learning Engineer", "Junior Data Scientist",
      "Graduate Data Scientist", "AI Developer", "Python Developer AI",
      # 2026-12-06: .NET/backend roles are in scope (Coesia stack)
      ".NET Developer", "C# Developer", "Backend Engineer", "Junior Software Engineer",
      "Graduate Software Engineer", "Forward Deployed Engineer", "AI Software Engineer",
      "Full Stack Developer Angular"]
EXTRA = []

Q = [(c, k) for c in COUNTRIES for k in KW]
for k, cs in EXTRA:
    for c in cs:
        Q.append((c, k))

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
                return f.read().decode('utf-8', 'replace')
        except urllib.error.HTTPError as e:
            if e.code == 429:
                RETRIES[0] += 1
                print('    429 retry %d (sleep %d s)' % (attempt + 1, 25 * (attempt + 1)), flush=True)
                time.sleep(25 * (attempt + 1))
                _last[0] = time.time()
                continue
            if e.code in (400, 404):
                return None
            time.sleep(4)
        except Exception:
            time.sleep(4)
    return RATE_LIMITED


# 2026-10-14: a 429 streak used to return None, which ended the query early and marked it
# done, silently truncating results. get() now returns this sentinel and the caller cools down.
RATE_LIMITED = object()
RETRIES = [0]


CARD_RE = re.compile(r'data-entity-urn="urn:li:jobPosting:(\d+)"')


def _tag_text(block, cls):
    m = re.search(r'class="[^"]*' + re.escape(cls) + r'[^"]*"[^>]*>\s*(?:<[^/][^>]*>\s*)?([^<]+)',
                  block, re.S)
    if not m:
        return ''
    t = re.sub(r'\s+', ' ', m.group(1)).strip()
    return (t.replace('&amp;', '&').replace('&#39;', "'").replace('&quot;', '"')
             .replace('&lt;', '<').replace('&gt;', '>').replace('&nbsp;', ' ').strip())


def parse(html, country, kw, cards, qseen):
    blocks = re.split(r'<li>', html)
    n = fresh = gnew = 0
    for b in blocks:
        m = CARD_RE.search(b)
        if not m:
            continue
        jid = m.group(1)
        n += 1
        if jid not in qseen:
            qseen.add(jid)
            fresh += 1
        if jid in cards:
            if kw not in cards[jid]['kw']:
                cards[jid]['kw'].append(kw)
            continue
        gnew += 1
        tm = re.search(r'datetime="([\d-]+)"', b)
        cards[jid] = {
            'id': jid,
            'title': _tag_text(b, 'base-search-card__title'),
            'company': _tag_text(b, 'base-search-card__subtitle'),
            'location': _tag_text(b, 'job-search-card__location'),
            'posted': tm.group(1) if tm else '',
            'country': country, 'kw': [kw]}
    return n, fresh, gnew


def main():
    cards = {}
    start_at = 0
    if os.path.exists(CARDS):
        for c in json.load(io.open(CARDS, encoding='utf-8')):
            cards[c['id']] = c
    if os.path.exists(STATE):
        start_at = json.load(io.open(STATE, encoding='utf-8')).get('qdone', 0)
    elif len(sys.argv) > 1:
        start_at = int(sys.argv[1])

    print('resuming at query %d/%d with %d cards already held'
          % (start_at, len(Q), len(cards)), flush=True)
    pages = 0
    for qi in range(start_at, len(Q)):
        country, kw = Q[qi]
        qseen = set()
        thin = 0  # 2026-12-06: consecutive pages adding <3 globally new cards
        for p in range(40):
            url = ('https://www.linkedin.com/jobs-guest/jobs/api/seeMoreJobPostings/search'
                   '?keywords=%s&location=%s&f_TPR=r2592000&start=%d'
                   % (urllib.parse.quote(kw), urllib.parse.quote(country), p * 25))
            html = get(url)
            streak = 0
            while html is RATE_LIMITED and streak < 6:
                streak += 1
                print('  rate limited, cooling down %d s (streak %d)' % (300 * streak, streak),
                      flush=True)
                time.sleep(300 * streak)
                html = get(url)
            if html is None or html is RATE_LIMITED:
                break
            pages += 1
            n, fresh, gnew = parse(html, country, kw, cards, qseen)
            if n == 0 or fresh == 0 or n < 10:
                break
            # 2026-12-06: overlapping keywords made queries page through cards other
            # queries already held (254 pages for 45 pages of new cards). Stop after two
            # thin pages; all keepers so far came from pages 1-10.
            thin = thin + 1 if gnew < 3 else 0
            if thin >= 2:
                break
        save_json(list(cards.values()), CARDS)
        save_json({'qdone': qi + 1, 'qtotal': len(Q), 'cards': len(cards), 'pages': pages},
                  STATE)
        if True:
            print('%s %3d/%d  %-12s %-34s cards=%d pages=%d retries=%d'
                  % (time.strftime('%H:%M'), qi + 1, len(Q), country, kw, len(cards), pages,
                     RETRIES[0]), flush=True)
    print('DONE. queries=%d cards=%d pages_this_session=%d' % (len(Q), len(cards), pages),
          flush=True)


if __name__ == '__main__':
    main()
