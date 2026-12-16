"""Recount the cut roster and verify the 21 Kuratowski subgraphs (stdlib only)."""
import json
from pathlib import Path
from itertools import combinations
reduce = __import__('reduce-roster').reduce
p = Path(__file__).parent
g = json.loads((p/'group-rung.json').read_text())
R = reduce(g,json.loads((p/'separation-rows-192.json').read_text()))
tight = [m for m,c in R if c == 63]
S = [m for m in tight if 1 < m.bit_count() < 22]
assert len(tight) == 81 and len(S) == 80
assert all(3 < m.bit_count() < 21 for m in S)
def kar(E):
    D = {}
    for a,b in E:
        D.setdefault(a,set()).add(b)
        D.setdefault(b,set()).add(a)
    while any(len(s)==2 for s in D.values()):
        v=next(v for v,s in D.items() if len(s)==2)
        a,b=D.pop(v)
        assert b not in D[a]
        D[a].remove(v); D[a].add(b)
        D[b].remove(v); D[b].add(a)
    if len(D)==5:
        return all(s==set(D)-{v} for v,s in D.items())
    if len(D)==6:
        u=next(iter(D)); X=D[u]; Y=set(D)-X
        return len(X)==len(Y)==3 and all(D[v]==Y for v in X) and all(D[v]==X for v in Y)
    return False
F=json.loads((p/'forbidden-pairs.json').read_text())
assert len(F)==7
for mask,rows in F.items():
    mask=int(mask)
    assert mask in S and len(rows)==3
    Q={tuple(e) for e in g['edges'] if 7 not in e and ((mask>>e[0]^mask>>e[1])&1)}
    for (a,b),W in zip(combinations((6,14,21),2),rows):
        W=set(map(tuple,W))
        assert W<=Q|{(a,24),(b,24)} and kar(W)
large=[(m,c) for m,c in R if 3 <= m.bit_count() <= 20]
assert len(large)==101 and sum(c==60 for m,c in large)==16
assert all(63==c for m,c in large if str(m) in F)
short=((1<<24)-1)^16760639
assert short==sum(1<<v for v in (6,7,14))
assert not any(short>>a&short>>b&1 for a,b in g['edges'])
assert (16760639,60) in R
print("101 masks lose 60+66; all 17 cap-60 and seven cap-63 masks close:",list(F))
