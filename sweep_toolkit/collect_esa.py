# -*- coding: utf-8 -*-
"""Scoped, resumable LinkedIn search collector for an ad-hoc quick sweep:
previous 7 days, Germany, Switzerland, Netherlands and Belgium only.
Same mechanics as collect.py (serialized, disk-resumable)."""
import json, io, os, re, sys, time, urllib.request, urllib.error, urllib.parse, collections

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
SP = os.path.dirname(os.path.abspath(__file__))
RUN = os.path.join(os.path.dirname(SP), 'pm_esa')
CARDS = os.path.join(RUN, 'cards.json')
STATE = os.path.join(RUN, 'collect_state.json')

# 2026-11-09 (user request): ESA and ESA-contractor roles (Telespazio, GMV, Terma, Serco...)
# at the ESA host sites. 30-day window: contractor posts stay open longer.
COUNTRIES = ["Germany", "Netherlands", "Belgium", "Italy", "Spain"]
KW = ["European Space Agency", "ESA", "ESOC", "ESTEC", "ESRIN", "ESAC", "EUMETSAT",
      "Telespazio", "GMV", "Terma", "Serco space", "Starion", "Solenix", "HE Space",
      "Rhea Group", "Aurora Technology", "CGI space", "OHB", "spacecraft operations",
      "ground segment", "mission operations", "satellite data", "Earth observation",
      "space AI", "flight dynamics"]
EXTRA = []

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
    return RATE_LIMITED


# 2026-10-14: a 429 streak used to return None, which ended the query early and marked it
# done, silently truncating results. get() now returns this sentinel and the caller cools down.
RATE_LIMITED = object()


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
