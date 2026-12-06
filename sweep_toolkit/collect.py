# -*- coding: utf-8 -*-
"""Resumable LinkedIn search collector.

Runs outside the browser: the jobs-guest endpoints are public, so the in-page
same-origin fetch buys nothing and costs everything (twice this run the MCP page
reset to about:blank and took the whole in-memory result set with it).

State is written to disk after every query, so a crash costs at most one query.
"""
import json, io, os, re, sys, time, urllib.request, urllib.error, urllib.parse, collections

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
SP = os.path.dirname(os.path.abspath(__file__))
RUN = os.path.join(os.path.dirname(SP), 'pm')
CARDS = os.path.join(RUN, 'cards.json')
STATE = os.path.join(RUN, 'collect_state.json')

COUNTRIES = ["Switzerland", "Italy", "France", "Germany", "Austria", "Sweden", "Norway",
             "Denmark", "Finland", "Belgium", "Netherlands", "Ireland", "United Kingdom",
             "United Arab Emirates", "Japan", "Singapore", "China", "Canada", "Australia"]
KW = ["AI Engineer", "Machine Learning Engineer", "Data Scientist", "Data Engineer",
      "Computer Vision Engineer", "LLM Engineer", "MLOps Engineer", "Agentic AI",
      "Artificial Intelligence Engineer", "NLP Engineer", "Deep Learning Engineer",
      "GenAI Engineer", "Applied Scientist", "Software Engineer Machine Learning",
      "PhD Machine Learning", "PhD Artificial Intelligence", "Doctoral Candidate AI",
      "Doctoral Researcher Machine Learning", "PhD Student Computer Vision",
      "PhD Position Deep Learning", "Early Stage Researcher AI", "Research Assistant AI"]
EXTRA = [("Doktorand", ["Germany", "Sweden", "Denmark", "Norway", "Austria", "Switzerland"]),
         ("Dottorato", ["Italy"]),
         ("Doctorant", ["Switzerland", "France"]),
         ("Promovendus", ["Netherlands", "Belgium"])]

Q = [(c, k) for c in COUNTRIES for k in KW]
for k, cs in EXTRA:
    for c in cs:
        Q.append((c, k))

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) "
      "Chrome/124.0.0.0 Safari/537.36")
_last = [0.0]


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
                time.sleep(25 * (attempt + 1))
                _last[0] = time.time()
                continue
            if e.code in (400, 404):
                return None
            time.sleep(4)
        except Exception:
            time.sleep(4)
    return None


CARD_RE = re.compile(r'data-entity-urn="urn:li:jobPosting:(\d+)"')


def _tag_text(block, cls):
    """Text of the first element carrying `cls`. The company sits inside a nested
    <a>, so allow one level of nesting before the text node."""
    m = re.search(r'class="[^"]*' + re.escape(cls) + r'[^"]*"[^>]*>\s*(?:<[^/][^>]*>\s*)?([^<]+)',
                  block, re.S)
    if not m:
        return ''
    t = re.sub(r'\s+', ' ', m.group(1)).strip()
    return (t.replace('&amp;', '&').replace('&#39;', "'").replace('&quot;', '"')
             .replace('&lt;', '<').replace('&gt;', '>').replace('&nbsp;', ' ').strip())


def parse(html, country, kw, cards, qseen):
    blocks = re.split(r'<li>', html)
    n = fresh = 0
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
        tm = re.search(r'datetime="([\d-]+)"', b)
        cards[jid] = {
            'id': jid,
            'title': _tag_text(b, 'base-search-card__title'),
            'company': _tag_text(b, 'base-search-card__subtitle'),
            'location': _tag_text(b, 'job-search-card__location'),
            'posted': tm.group(1) if tm else '',
            'country': country, 'kw': [kw]}
    return n, fresh


def main():
    cards = {}
    start_at = 0
    if os.path.exists(CARDS):
        for c in json.load(io.open(CARDS, encoding='utf-8')):
            cards[c['id']] = c
    elif os.path.exists(os.path.join(RUN, 'cards_partial.json')):
        for c in json.load(io.open(os.path.join(RUN, 'cards_partial.json'), encoding='utf-8')):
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
        for p in range(40):
            url = ('https://www.linkedin.com/jobs-guest/jobs/api/seeMoreJobPostings/search'
                   '?keywords=%s&location=%s&f_TPR=r86400&start=%d'
                   % (urllib.parse.quote(kw), urllib.parse.quote(country), p * 25))
            html = get(url)
            if html is None:
                break
            pages += 1
            n, fresh = parse(html, country, kw, cards, qseen)
            if n == 0 or fresh == 0 or n < 10:
                break
        json.dump(list(cards.values()), io.open(CARDS, 'w', encoding='utf-8'),
                  ensure_ascii=False)
        json.dump({'qdone': qi + 1, 'qtotal': len(Q), 'cards': len(cards), 'pages': pages},
                  io.open(STATE, 'w', encoding='utf-8'))
        if (qi + 1) % 10 == 0 or qi + 1 == len(Q):
            print('%3d/%d  %-18s %-36s cards=%d' % (qi + 1, len(Q), country, kw, len(cards)),
                  flush=True)
    print('DONE. queries=%d cards=%d pages_this_session=%d' % (len(Q), len(cards), pages),
          flush=True)


if __name__ == '__main__':
    main()
