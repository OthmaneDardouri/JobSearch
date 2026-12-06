# -*- coding: utf-8 -*-
"""Hard filters over the fetched JDs.

Section 9 defects fixed in this revision:
  1. no whole-alternation \b(...)\b wrappers  (that bug lived in shortlist_pm)
  2. the "nice to have" suppressor is now clause-aware, not a +/-150 char window
  3. years written as words ("three to five years") are caught
  4. internship detection reads BOTH `Employment type` and `Seniority level`
  5. CITYLESS knows regions and provinces, not just countries
  6. language detection has a Cyrillic/Greek check and a mixed-body check
Plus section 4b: doctoral posts are recognised and exempted from the filters that
systematically misfire on them.
"""
import json, re, sys, collections

SP = sys.argv[1]
jds = json.load(open(SP + '/jds.json', encoding='utf-8'))

STOP = {
 'en': "the and of to in for with a is are you we our on as at be will your that this have from work experience team".split(),
 'it': "il lo la le gli di che per con una del della nel alla sono siamo nostro come essere ai un dei delle esperienza".split(),
 'fr': "le la les des une pour dans avec vous nous est sur au aux du par ce qui plus votre notre sont chez ainsi".split(),
 'de': "und der die das den dem ein eine mit von fur sie wir bei ist als auch aus im zu nicht sich unsere werden".split(),
 'nl': "de het een en van voor met je we ons zijn op bij als naar dat die niet wordt onze aan door heb ook".split(),
 'sv': "och att det som en av for med vi du ar pa till har inte den ett om kan vara var dig arbeta".split(),
 'no': "og att det som en av for med vi du er pa til har ikke den et om kan vaere var deg jobbe".split(),
 'da': "og at det som en af for med vi du er pa til har ikke den et om kan vaere vores dig arbejde".split(),
 'fi': "ja on ei etta se tai kanssa sina me olemme myos kuin seka tyo osaaminen sinun meidan".split(),
 'es': "el la los las de que para con una del por es en su como somos nuestro trabajo".split(),
 'pt': "o a os as de que para com uma do por em seu como somos nosso trabalho".split(),
}
READABLE = ('en', 'it', 'unknown')

DEACCENT = str.maketrans(
    "àáâãäåèéêëìíîï"
    "òóôõöøùúûüçñæšž",
    "aaaaaaeeeeiiii" "oooooouuuucnasz")


def detect_lang(text):
    t = text.lower()
    # --- defect 6: non-Latin scripts must be caught BEFORE the stopword vote,
    # which only ever looks at [a-z] words and so scored a Russian JD as English.
    if re.search(r'[぀-ヿ]', t):
        return 'ja'
    cjk = len(re.findall(r'[一-鿿]', t))
    if cjk > 60 and cjk > len(re.findall(r'[a-z]', t)) / 12:
        return 'zh'
    if re.search(r'[가-힯]', t):
        return 'ko'
    cyr = len(re.findall(r'[Ѐ-ӿ]', t))
    if cyr > 40 and cyr > len(re.findall(r'[a-z]', t)) / 12:
        return 'ru'
    grk = len(re.findall(r'[Ͱ-Ͽ]', t))
    if grk > 40 and grk > len(re.findall(r'[a-z]', t)) / 12:
        return 'el'

    t = t.translate(DEACCENT)
    words = re.findall(r"[a-z]+", t)
    if len(words) < 25:
        return 'unknown'
    c = collections.Counter(words)
    scores = {}
    for lg, sw in STOP.items():
        scores[lg] = sum(c[w] for w in sw) / float(len(words))
    ordered = sorted(scores.items(), key=lambda x: -x[1])
    if ordered[0][1] < 0.015:
        return 'unknown'
    top = ordered[0][0]
    # --- defect 6b: a body that is half Swedish and half English lets 'en' win on
    # count alone. If an unreadable language scores nearly as high, it is a real
    # bilingual ad and he cannot read half of it.
    if top == 'en':
        for lg, sc in ordered[1:]:
            if lg in READABLE:
                continue
            if sc >= 0.035 and sc >= 0.75 * scores['en']:
                return lg + '(mixed with en)'
    return top


# ---------------------------------------------------------------- years

WORDNUM = {'one': 1, 'two': 2, 'three': 3, 'four': 4, 'five': 5,
           'six': 6, 'seven': 7, 'eight': 8, 'nine': 9, 'ten': 10}
YRWORD = r"(?:years?|yrs?|anni|ans|jahre|jaar|år|vuoden|年)"

YEARS = re.compile(
    r"(\d{1,2})\s*(?:\+|plus)?\s*(?:\s*(?:-|–|—|to|a|bis)\s*(\d{1,2}))?\s*(?:\+)?\s*"
    + YRWORD, re.I)

# --- defect 3: "approximately three to five years", "two or more years"
YEARS_WORD = re.compile(
    r"\b(one|two|three|four|five|six|seven|eight|nine|ten)\b"
    r"(?:\s*(?:-|–|to|or more|\+)\s*\b(one|two|three|four|five|six|seven|eight|nine|ten)\b)?"
    r"\s*(?:or more\s*)?" + YRWORD, re.I)

# "several years" / "extensive experience" carry no number but mean >= 3 in practice.
VAGUE_YEARS = re.compile(
    r"(several years|multiple years|a number of years|many years|extensive experience"
    r"|significant experience|substantial experience|proven track record of \w+ years)", re.I)

EXPCTX = re.compile(
    r"(experien|esperienz|expérien|erfahrung|ervaring|erfarenhet|background|track record"
    r"|worked|working|hands[- ]on)", re.I)
# A years figure can just as easily be the CONTRACT LENGTH ("TV-L E13, 3 years",
# "a 4 year fixed-term appointment"). That is not an experience bar, and it is the
# single most common way a good doctoral post gets thrown away.
DURCTX = re.compile(
    r"(contract|fixed[- ]term|duration|limited to|for a period|funded for|appointment"
    r"|tenure|the position is|employment is|befristet|tv-?l|\be\s?13\b|scholarship|stipend"
    r"|programme|program lasts|doctoral studies|phd (?:will |is )?(?:last|take)|salary"
    r"|starting date|per year|per annum|within \d)", re.I)
NICE = re.compile(
    r"(nice[- ]to[- ]have|a plus|is a plus|an advantage|advantageous|preferred|bonus"
    r"|beneficial|desirable|welcome|appreciated|ideally|would be great|pluspunt|un plus"
    r"|von vorteil|meriterande|not required|optional)", re.I)

# --- defect 2: a clause break between the "plus" and the requirement means the
# "plus" belongs to something else. ").", a bullet, a newline, a semicolon all break.
CLAUSE_BREAK = re.compile(r"[)\]•·●▪;|\n]|\.\s|\.(?=\d)")


def nice_suppresses(body, start, end):
    """True only when a NICE marker sits in the SAME clause as the match."""
    lo = max(0, start - 220)
    hi = min(len(body), end + 220)
    for m in NICE.finditer(body, lo, hi):
        if m.start() < end and m.end() > start:
            return True
        between = body[m.end():start] if m.end() <= start else body[end:m.start()]
        if CLAUSE_BREAK.search(between):
            continue          # "(PhD is a plus).5+ years" -> the plus does not apply
        return True
    return False


def min_years(body, is_doc):
    hits = []

    def nearest(pat, s, e, win=130):
        lo_i, hi_i = max(0, s - win), min(len(body), e + win)
        best = None
        for m in pat.finditer(body, lo_i, hi_i):
            d = 0 if (m.start() < e and m.end() > s) else min(abs(s - m.end()), abs(m.start() - e))
            if best is None or d < best:
                best = d
        return best

    def consider(lo, hi, s, e):
        if lo > 25:
            return
        de = nearest(EXPCTX, s, e)
        if de is None:
            return
        dd = nearest(DURCTX, s, e, win=60)
        if dd is not None and dd < de:
            return          # contract length, not a requirement on the applicant
        if nice_suppresses(body, s, e):
            return
        hits.append([lo, hi, body[max(0, s - 130):min(len(body), e + 130)].strip()])

    for m in YEARS.finditer(body):
        consider(int(m.group(1)), int(m.group(2)) if m.group(2) else None,
                 m.start(), m.end())
    for m in YEARS_WORD.finditer(body):
        lo = WORDNUM[m.group(1).lower()]
        hi = WORDNUM[m.group(2).lower()] if m.group(2) else None
        consider(lo, hi, m.start(), m.end())
    if not is_doc:
        # 4b: on doctoral ads a "several years" is usually the group's or the
        # supervisor's, so it only counts on industry ads.
        for m in VAGUE_YEARS.finditer(body):
            if nice_suppresses(body, m.start(), m.end()):
                continue
            hits.append([3, None, '[vague] ' + body[max(0, m.start() - 100):m.end() + 100].strip()])
    return hits


# ---------------------------------------------------------------- languages

LANGS = {
 'German': r"(german|deutsch|allemand)",
 'French': r"(french|français|francais|französisch)",
 'Dutch': r"(dutch|nederlands|niederländisch|flemish|vlaams)",
 'Japanese': r"(japanese|日本語|japanisch)",
 'Mandarin': r"(mandarin|chinese|中文|普通话)",
 'Swedish': r"(swedish|svenska)",
 'Norwegian': r"(norwegian|norsk)",
 'Danish': r"(danish|dansk)",
 'Finnish': r"(finnish|suomi|suomen kiel)",
}
REQ = re.compile(
    r"(required|require|fluent|fluency|native|must have|must be|mandatory|proficien"
    r"|business level|verhandlungssicher|\bc1\b|\bc2\b|essential|obligatoire|courant"
    r"|madrelingua|command of)", re.I)

SENT_SPLIT = re.compile(r"(?<=[.;!?])\s+|\s*[•·●▪–—|]\s+|\n+")


def sentence_of(body, start, end):
    left = 0
    for m in SENT_SPLIT.finditer(body, 0, start):
        left = m.end()
    right = len(body)
    m = SENT_SPLIT.search(body, end)
    if m:
        right = m.start()
    left = max(left, start - 200)
    right = min(right, end + 200)
    return body[left:right]


def lang_req(body):
    out = []
    for name, pat in LANGS.items():
        for m in re.finditer(pat, body, re.I):
            if nice_suppresses(body, m.start(), m.end()):
                continue
            sent = sentence_of(body, m.start(), m.end())
            if REQ.search(sent):
                out.append([name, sent.strip()])
                break
    return out


# ---------------------------------------------------------------- location

COUNTRY_ONLY = (
    r"Switzerland|Italy|France|Germany|Sweden|Norway|Denmark|Finland|Belgium|Netherlands"
    r"|Ireland|United Kingdom|United Arab Emirates|Austria|Japan|Singapore|China|Canada"
    r"|Australia|Deutschland|Italia|Nederland|Sverige|Danmark|Suomi|Norge|België|Belgique"
    r"|Schweiz|Suisse|Svizzera|Österreich|Eire|UK|U\.K\.|EU|Europe|European Union|Remote"
    r"|Emirates|Nihon|日本")

# --- defect 5: regions and provinces are just as city-less as a bare country.
REGION_ONLY = (
    r"Île-de-France|Ile-de-France|Auvergne-Rhône-Alpes|Nouvelle-Aquitaine|Occitanie"
    r"|Hauts-de-France|Grand Est|Provence-Alpes-Côte d.Azur|Pays de la Loire|Normandy|Normandie"
    r"|Brittany|Bretagne|Centre-Val de Loire|Bourgogne-Franche-Comté|Corsica"
    r"|North Holland|South Holland|Noord-Holland|Zuid-Holland|North Brabant|Noord-Brabant"
    r"|Gelderland|Utrecht Province|Overijssel|Limburg|Zeeland|Friesland|Groningen Province"
    r"|Flanders|Wallonia|Vlaanderen|Wallonie|Flemish Region|Brussels Region"
    r"|Ontario|Quebec|Québec|British Columbia|Alberta|Manitoba|Saskatchewan|Nova Scotia"
    r"|New Brunswick|Newfoundland and Labrador"
    r"|England|Scotland|Wales|Northern Ireland|Greater London|Greater Manchester"
    r"|West Midlands|South East|South West|North West|North East|Yorkshire(?: and the Humber)?"
    r"|East of England|East Midlands"
    r"|New South Wales|Victoria|Queensland|Western Australia|South Australia|Tasmania"
    r"|Australian Capital Territory|Northern Territory"
    r"|Bavaria|Bayern|Baden-Württemberg|North Rhine-Westphalia|Nordrhein-Westfalen"
    r"|Lower Saxony|Niedersachsen|Hesse|Hessen|Saxony|Sachsen|Rhineland-Palatinate"
    r"|Rheinland-Pfalz|Schleswig-Holstein|Brandenburg|Thuringia|Thüringen|Saarland"
    r"|Mecklenburg-Vorpommern|Saxony-Anhalt|Sachsen-Anhalt"
    r"|Lombardy|Lombardia|Lazio|Veneto|Piedmont|Piemonte|Emilia-Romagna|Tuscany|Toscana"
    r"|Campania|Sicily|Sicilia|Apulia|Puglia|Liguria|Marche|Umbria|Abruzzo|Calabria|Sardinia"
    r"|Trentino-Alto Adige|Friuli[- ]Venezia Giulia"
    r"|Catalonia|Catalunya"
    r"|Upper Austria|Lower Austria|Oberösterreich|Niederösterreich|Styria|Steiermark|Tyrol|Tirol"
    r"|Capital Region(?: of Denmark)?|Hovedstaden|Central Denmark Region|Region Sjælland"
    r"|Uusimaa|Pirkanmaa|Southwest Finland|Ostrobothnia"
    r"|Stockholm County|Västra Götaland(?: County)?|Skåne(?: County)?|Uppsala County"
    r"|Oslo Region|Viken|Vestland|Trøndelag|Rogaland"
    r"|Zurich Metropolitan Area|Espace Mittelland|Northwestern Switzerland|Lake Geneva Region"
    r"|Canton of \w+"
    r"|Kanto|Kansai|Chubu|Kyushu|Hokkaido|Tohoku"
    r"|Guangdong|Zhejiang|Jiangsu|Shandong|Sichuan|Hubei|Fujian|Hunan|Henan|Anhui|Liaoning"
    r"|Abu Dhabi Emirate|Emirate of \w+"
)
# "London Area" / "Helsinki Metropolitan Area" name a real city and are acceptable.
CITY_AREA_OK = re.compile(r"(?i)\b\w[\w .'-]*\s(?:Area|Metropolitan Area)\b")

CITYLESS = re.compile(r"^\s*(?:%s|%s)\s*$" % (COUNTRY_ONLY, REGION_ONLY), re.I)
CITYLESS2 = re.compile(r"^\s*(?:%s)\s*,\s*(?:%s)\s*$" % (REGION_ONLY, COUNTRY_ONLY), re.I)


def cityless(loc):
    if not loc:
        return True
    if CITY_AREA_OK.search(loc) and not re.search(r'(?i)^(remote|anywhere)', loc):
        return False
    return bool(CITYLESS.match(loc) or CITYLESS2.match(loc))


# ---------------------------------------------------------------- other bars

# --- defect 4: LinkedIn sometimes files the internship flag under Seniority level
# (Hatch Sydney: Employment type=Contract, Seniority level=Internship).
INTERN = re.compile(
    r"(?<![a-z])(intern|internship|interns|working student|werkstudent|stage|stagiaire"
    r"|stagiair|tirocin|praktikum|praktikant|thesis|apprentice|apprenticeship|co-op)(?![a-z])",
    re.I)
REMOTE = re.compile(
    r"(fully remote|100\s*%\s*remote|full[- ]remote|work from anywhere|remote[- ]first"
    r"|entirely remote|completely remote|remote position|remote role|work remotely|telecommut"
    r"|100%\s*home\s*office|anywhere in (?:the )?(?:eu|europe|world))", re.I)
REMOTE_LOC = re.compile(r"(?i)remote|work from home|home[- ]based")
UNPAID = re.compile(
    r"(unpaid|equity[- ]only|sweat equity|no salary|volunteer basis|non retribuit)", re.I)

CLEARANCE = re.compile(
    r"(security clearance|sc clearance|dv clearance|\bsc cleared\b|\bdv cleared\b"
    r"|developed vetting|nato secret|baseline personnel security|\bbpss\b"
    r"|must be able to obtain .{0,40}clearance|active clearance|ts/sci)", re.I)
NO_SPONSOR = re.compile(
    r"(no visa sponsorship|not able to sponsor|cannot sponsor|unable to sponsor"
    r"|does not (?:provide|offer) sponsorship|sponsorship (?:is )?not (?:available|provided|offered)"
    r"|without (?:the need for )?sponsorship|we do not sponsor)", re.I)
RIGHT_TO_WORK = re.compile(
    r"(must (?:already )?have the right to work|existing right to work|valid work (?:permit|visa)"
    r"|must hold a valid .{0,25}(?:work permit|work visa)|permanent resident|citizens? only"
    r"|must be a citizen|only .{0,20}nationals)", re.I)
ENROLLED = re.compile(
    r"(must be (?:currently )?enrolled|currently enrolled (?:as )?(?:a |an )?(?:student|university)"
    r"|enrolled at a university|matriculated|immatrikuliert|still studying|current student)", re.I)

# --- section 4b: doctoral posts
PHD_POS = re.compile(
    r"(doctoral candidate|doctoral researcher|doctoral position|doctoral student"
    r"|doctoral qualification|phd position|phd student|phd candidate|phd researcher"
    r"|phd scholarship|phd fellowship|phd vacancy|phd opportunit"
    r"|doktorand|doktorat|dottorato di ricerca|promovendus|promotieplaats|doctorant"
    r"|early stage researcher|\bpre[- ]?doc\b|tv-l\s*e?\s*13|opportunity (?:for|to obtain) "
    r"(?:a )?doctoral)", re.I)
# Split in two. A doctoral ad routinely describes the group it sits in ("more than 100
# PhD candidates and postdoctoral researchers"), and matching that sentence threw away a
# genuine TU Delft PhD position on 2026-09-12. Only a REQUIREMENT on the applicant counts
# once a post is already identified as doctoral.
PHD_ALREADY_REQ = re.compile(
    r"((?:completed|finished|awarded|obtained)\s+(?:a\s+)?(?:phd|ph\.d\.|doctorate|doctoral degree)"
    r"|(?:phd|ph\.d\.|doctorate|doctoral degree)\s*(?:degree\s*)?(?:is\s*)?(?:required|mandatory|essential)"
    r"|must (?:hold|have)\s*(?:a|an|already)?\s*(?:completed\s*)?(?:phd|ph\.d\.|doctorate)"
    r"|requires? a (?:phd|doctorate)"
    r"|you (?:hold|have|must hold)\s+a\s+(?:phd|doctorate)"
    r"|applicants? must (?:hold|have)\s+a\s+(?:phd|doctorate)"
    r"|(?:phd|doctorate) in hand)", re.I)
# Only applied when the post is NOT already identified as a doctoral vacancy.
PHD_ALREADY_ROLE = re.compile(
    r"(postdoctoral (?:position|researcher|fellow|scientist|appointment|role)"
    r"|post[- ]doc(?:toral)? position|\bpostdoc\b(?!s\b))", re.I)
PHD_ALREADY_TITLE = re.compile(r"(?i)(post[- ]?doc|senior researcher|research associate)")


rows = []
for r in jds:
    body = r.get('body', '') or ''
    crit = r.get('criteria', {}) or {}
    loc = (r.get('location') or '').strip()
    title = r['title']
    country = r['country']
    reasons = []
    flags = []

    is_doc = bool(PHD_POS.search(title) or PHD_POS.search(body))

    if r.get('err'):
        reasons.append('JD FETCH FAILED (%s)' % r['err'])
    elif len(body) < 200:
        reasons.append('JD body too short/unavailable')

    lang = detect_lang(body)
    if lang.split('(')[0] not in READABLE:
        reasons.append('JD in %s' % lang)

    yh = min_years(body, is_doc)
    maxmin = max([h[0] for h in yh] or [0])
    if maxmin >= 3:
        reasons.append('%d+ years required' % maxmin)

    lr = lang_req(body)
    if lr:
        reasons.append('%s required' % '/'.join(sorted({x[0] for x in lr})))

    sl = crit.get('Seniority level', '') or ''
    et = crit.get('Employment type', '') or ''
    if sl in ('Director', 'Executive'):
        reasons.append('Seniority: %s' % sl)

    isintern = (et == 'Internship' or sl == 'Internship' or bool(INTERN.search(title)))
    if isintern and country != 'Switzerland':
        if is_doc:
            # 4b: German/Nordic doctoral contracts are often part-time/contract on
            # paper. A doctoral contract is not an internship.
            flags.append('doctoral post tagged %s/%s - kept' % (et or '-', sl or '-'))
        else:
            reasons.append('Internship/working-student (non-CH)')

    if cityless(loc):
        if is_doc:
            flags.append('region-only location on a doctoral post - verify campus city')
        else:
            reasons.append('no office city (country-only location)')

    if REMOTE.search(body):
        reasons.append('full remote')
    elif REMOTE_LOC.search(loc):
        reasons.append('remote in location field')

    if UNPAID.search(body):
        reasons.append('unpaid/equity-only')

    # ---- eligibility bars (hard filter 11)
    if CLEARANCE.search(body):
        reasons.append('security clearance required')
    if NO_SPONSOR.search(body) and country not in (
            'Italy', 'France', 'Germany', 'Austria', 'Sweden', 'Norway', 'Denmark',
            'Finland', 'Belgium', 'Netherlands', 'Ireland', 'Switzerland'):
        reasons.append('no visa sponsorship')
    if RIGHT_TO_WORK.search(body) and country in (
            'United Kingdom', 'Canada', 'Australia', 'Japan', 'Singapore', 'China',
            'United Arab Emirates'):
        reasons.append('existing right to work required (non-EU country)')
    if ENROLLED.search(body) and not is_doc:
        reasons.append('must be currently enrolled')
    already = bool(PHD_ALREADY_TITLE.search(title)) or bool(PHD_ALREADY_REQ.search(body))
    if not is_doc and PHD_ALREADY_ROLE.search(body):
        already = True
    if already:
        reasons.append('requires a completed PhD / postdoctoral')

    rows.append({
        'id': r['id'], 'title': title, 'company': r.get('company', ''), 'location': loc,
        'country': country, 'posted': r.get('posted', ''), 'seniority': sl, 'emptype': et,
        'lang': lang, 'years': yh[:3], 'maxmin': maxmin, 'langreq': lr[:2],
        'reject': reasons, 'flags': flags, 'is_doc': is_doc, 'bodylen': len(body),
        'url': 'https://www.linkedin.com/jobs/view/%s' % r['id'],
    })

surv = [x for x in rows if not x['reject']]
json.dump(rows, open(SP + '/analysis.json', 'w', encoding='utf-8'), ensure_ascii=False)
json.dump(surv, open(SP + '/survivors.json', 'w', encoding='utf-8'), ensure_ascii=False)
print('analyzed', len(rows), 'survivors', len(surv), '| doctoral survivors',
      sum(1 for x in surv if x['is_doc']))
print(collections.Counter(x['country'] for x in surv).most_common())
rc = collections.Counter()
for x in rows:
    for rr in x['reject']:
        rc[re.sub(r'\d+\+ years required', 'N+ years required', rr)] += 1
print('--- rejection reasons (a JD can carry several) ---')
for k, v in rc.most_common(40):
    print('%5d  %s' % (v, k))
