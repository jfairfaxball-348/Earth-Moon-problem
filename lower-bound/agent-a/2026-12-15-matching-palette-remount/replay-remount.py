"""Standard-library replay. Arguments: #1406 JSON and replay .py, then #1407 projection JSON."""
from itertools import combinations
from pathlib import Path
import json,runpy,sys
def load(f):return json.loads(Path(f).read_text())
src=load(sys.argv[1]);lib=runpy.run_path(sys.argv[2]);base=load(sys.argv[3])
new=load(Path(__file__).with_name('remount.json'))
A,P=lib['check'](base);C,T=lib['check'](new)
M=src['new']['map'];h=base['anchors'];assert h==new['anchors']
K={tuple(sorted((u,v)))for u in [h[i]for i in [0,2,3,4]]for v in h[5:]}
# The two adjacent complete neighbours and the central anchor form the literal K3.
F={M[23],M[27],h[1]}
assert len(F)==3 and all(tuple(sorted((u,v))) in A for u,v in combinations(F,2))
assert all(tuple(sorted((u,v))) in A for u in F for v in set(h)-F)
pats={tuple(r['pattern']):[r['word'][M.index(i)]for i in range(45)]
      for r in base['projection'] if r['word']}
assert len(pats)==72
def live(E):
 R={p:w for p,w in pats.items() if all(p[h.index(a)]!=p[h.index(b)]for a,b in K&E)}
 assert all(all(w[a]!=w[b] for a,b in E)for w in R.values())
 return R
counts=[len(live(A))]
for s in new['steps']:
 edge=tuple(s['e']);assert edge in K-P[0]-P[1]
 for f in s['moves']:
    f=tuple(f);i=int(f in P[1]);P[i].remove(f);P[1-i].add(f)
 P[s['page']].add(edge);counts.append(len(live(P[0]|P[1])))
assert P==T and not lib['clique8'](45,C)
D=K-C;Q=[set(F) for F in combinations(sorted(D),3)if len({u for e in F for u in e})==6]
assert len(Q)==1 and Q[0]=={(25,33),(11,32),(22,34)}
assert D-Q[0]=={(22,32),(25,32)}
assert {q for q in D if not lib['clique8'](45,C|{q})}==D-Q[0]
print('Verified palette counts',counts,'and planar split',list(map(len,T)))

# Optional: independently checked B #1409 joint-palette.json.
if len(sys.argv)>4:
 b=load(sys.argv[4]);U=b['H'];V=b['J']
 assert U==list(range(22,30)) and V==h
 def norm(w):
    d={};return tuple(d.setdefault(c,len(d))for c in w)
 ok=set(live(C))
 assert len(b['W'])==len({tuple(p) for p in b['W']})==10
 assert len(b['P'])==len({tuple(p) for p in b['P']})==31 and len(b['words'])==10
 pairs=set()
 for k,row in zip(b['W'],b['words']):
    assert len(row)==31
    for z,w in zip(b['P'],row):
        assert len(w)==45 and set(w)==set(range(9)) and all(w[a]!=w[c]for a,c in A)
        assert norm(w[u]for u in U)==tuple(k) and norm(w[v]for v in V)==tuple(z)
        if tuple(z) in ok:
            assert all(w[a]!=w[c]for a,c in C)
            pairs.add((tuple(k),tuple(z)))
 assert len(pairs)==110
 print('B product replay: 310 source lifts and all 110 remounted lifts.')
