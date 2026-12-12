"""Independent replay of the whole board and both exact guarded projections."""
from pathlib import Path
import itertools as I
import json
import runpy
D=Path(__file__).resolve().parent
D0=D.parent/'2026-12-09-route-a-shared-fork-through-a-rank-nine-donor'
v=runpy.run_path(str(D0/'verify.py'))
q=json.loads((D/'33-168.json').read_text())
edge=v['edge']
E=v['geometry'](q)
assert len(E)==168 and list(map(len,q['pages']))==[83,85]
B=v['geometry'](json.loads((D0/'26-124-open.json').read_text()))
DB=v['donor19'](json.loads((D0/'26-120.json').read_text()))
t=q['source_a']; f={int(a):b for a,b in q['fold'].items()}
assert set(f)==set(range(12)) and len(set(f.values()))==12
assert set(f.values())&set(range(26))=={0,13,19,24,25}
a,r=t['holes']; p=t['apex']
assert (f[a],f[r],f[p])==(24,32,29)
rim=[r,*t['rim_order']]
assert len(set(rim))==5 and not {a,p}&set(rim)
K=set(range(12))-{p}
T={e for e in I.combinations(sorted(K),2)if not set(e)<=set(rim)}
T|={edge(u,w)for u,w in zip(rim,rim[1:]+rim[:1])}
T|={edge(u,p)for u in K-{a,r}}
assert T=={tuple(e)for page in t['pages']for e in page}
F={edge(f[u],f[w])for u,w in T}
guard=tuple(q['guard'])
assert guard==(22,29) and guard not in B|F
cuts=set(map(tuple,q['cuts']))
assert cuts<=B and not cuts&DB
assert E==F|(B-cuts)|{guard}
P=[edge(f[u],f[w])for u,w in t['ports']]
assert P[:2]==[(24,29),(29,32)] and (0,19)in P[2:]
assert set(P[2:])=={edge(f[rim[i]],f[rim[i+2]])for i in (1,2)}
A=set(f.values());H={0,*range(19,26)};B0=H|{12,13}
legacy=[(0,19),(20,23),(21,22)]
tested=[(0,20),(0,22),(0,23),(12,23),(12,24)]
escapes=[(19,22),(22,24)]
assert list(map(tuple,q['old']))==legacy and list(map(tuple,q['comparisons']))==tested
assert q['mask']==31
assert set(I.combinations(sorted(H),2))-E==set(legacy+tested[:3]+escapes)
assert {edge(a,b)for a in (12,13)for b in H}-E==set(tested[-2:])
assert {(12,13),(19,24)}<=E
assert (A|B0)&set(range(19))=={0,12,13}
assert (A|B0)|set(range(19))==set(range(33))
assert E=={e for e in E if set(e)<=A|B0}|DB

def words(U,F,initial=None,canonical=False):
    c=dict(initial or {})
    N={u:{w for w in U if edge(u,w)in F}for u in U}
    if any(c[u]==c[w]for u,w in F if u in c and w in c):
        return
    order=sorted(U-c.keys())
    def rec(j,t):
        if j==len(order):
            yield c.copy()
            return
        u=order[j]
        forbidden={c[v]for v in N[u]if v in c}
        for k in range(min(t+1,9)if canonical else 9):
            if k not in forbidden:
                c[u]=k
                yield from rec(j+1,max(t,k+1))
        c.pop(u,None)
    yield from rec(0,max(c.values(),default=-1)+1)

def key(c):
    return tuple(sum((c[u]==c[w])<<i for i,(u,w)in enumerate(L))for L in (P,legacy,tested,escapes))
baseline=set(); live=set()
Eb={e for e in E if set(e)<=B0}
Fc={e for e in E-{guard} if set(e)<=A|B0}
for a in words(A,F,canonical=True):
    for b in words(B0,Eb,{u:a[u]for u in A&B0}):
        c=a|b
        if all(c[u]!=c[w]for u,w in Fc):
            baseline.add(key(c))
            if c[22]!=c[29]:
                live.add(key(c))
assert baseline==set(map(tuple,q['baseline_profile'])) and len(baseline)==148
assert live==set(map(tuple,q['live_profile'])) and len(live)==128
for field,edges,allowed in [('words',E,live),('ablation',E-{guard},baseline)]:
    part={s for s in allowed if s[1]==s[2]==0}
    assert part=={tuple(map(int,k.split(',')))for k in q[field]}
    for k,w in q[field].items():
        v['proper'](edges,w,33,9)
        assert key(w)==tuple(map(int,k.split(',')))
assert {s[3]for s in live if s[1]==s[2]==0}=={1}
assert {s[3]for s in baseline if s[1]==s[2]==0}=={1,2}
print('33/168; exact nine; 148 to 128 exact signal modes; quiet escape chosen without comparing 22 and 24')
