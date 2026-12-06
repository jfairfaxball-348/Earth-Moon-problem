#!/usr/bin/env python3
"""Check all 210 singleton ninth-colour witnesses."""
from pathlib import Path
import json
P=Path(__file__).resolve().parent
R=json.loads((P.parent/'2026-12-06-saturated-two-terminal-cuts'/'roots.json').read_text())
D=json.loads((P/'palettes.json').read_text())
assert len(D)==len(R)==10 and {r['name'] for r in R}==set(D)
total=0
for r in R:
    E={tuple(e) for L in r['old_pages'] for e in L}
    assert len(E)==99
    V=D[r['name']];assert len(V)==21
    for v,c in enumerate(V):
        assert c[v]==8 and len(c)==21 and c.count(8)==1
        assert all(0<=x<=8 for x in c) and all(c[i]!=c[j] for i,j in E)
        total+=1
print('verified singleton ninth-colour palettes:',total)
