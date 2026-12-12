"""Verify both held graphs and their different packing mechanisms."""
import json
from itertools import combinations
from pathlib import Path
import sys
BASE = Path(__file__).resolve().parent
PRIOR = BASE.parent / '2026-12-12-crossed-alpha4-held-pair'
if not PRIOR.is_dir():
    PRIOR = BASE.parent / 'crossed_alpha4_hold_checkpoint'
sys.path.insert(0, str(PRIOR))
from verify import verify

a, b = json.loads((BASE / 'targets.json').read_text())
for d in (a, b):
    verify(d)
assert (len(a['edges']),len(a['alpha_fours'])) == (155,72)
assert all(set(A)&set(B) for A,B in combinations(a['alpha_fours'],2))
assert (len(b['edges']),len(b['alpha_fours'])) == (161,128)
assert sum(not (set(A)&set(B)) for A in b['eligible'][0] for B in b['eligible'][1]) == 1344
print('Replayed both the elementary packing obstruction and the strictly joint obstruction.')
