# -*- coding: utf-8 -*-
"""End-of-run bookkeeping.

  seen_job_ids.json    += every id collected this run (so the next r86400 sweep,
                          which overlaps heavily, does not re-read them)
  applied_job_ids.json += every id an application was actually built for

Run this only once the batch is generated, compiled and audited.
"""
import json, io, os, sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
SP = os.path.dirname(os.path.abspath(__file__))
RUN = os.path.join(os.path.dirname(SP), 'pm')

SEEN = os.path.join(SP, 'seen_job_ids.json')
APPLIED = os.path.join(SP, 'applied_job_ids.json')

seen = set(json.load(io.open(SEEN, encoding='utf-8')))
applied = set(json.load(io.open(APPLIED, encoding='utf-8')))
before_seen, before_applied = len(seen), len(applied)

cards = json.load(io.open(os.path.join(RUN, 'cards.json'), encoding='utf-8'))
seen |= {c['id'] for c in cards}

acc_path = os.path.join(RUN, 'accepted_links.json')
new_applied = set()
if os.path.exists(acc_path):
    new_applied = {jid for _folder, jid in json.load(io.open(acc_path, encoding='utf-8'))}
    clash = new_applied & applied
    if clash:
        print('REFUSING: these ids were already applied to: %s' % sorted(clash))
        raise SystemExit(1)
    applied |= new_applied

json.dump(sorted(seen), io.open(SEEN, 'w', encoding='utf-8'))
json.dump(sorted(applied), io.open(APPLIED, 'w', encoding='utf-8'))

print('seen_job_ids   : %d -> %d  (+%d)' % (before_seen, len(seen), len(seen) - before_seen))
print('applied_job_ids: %d -> %d  (+%d)' % (before_applied, len(applied),
                                            len(applied) - before_applied))
