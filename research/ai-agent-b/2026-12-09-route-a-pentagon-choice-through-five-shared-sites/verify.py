"""Check native geometry, both parents, and exact mixed colour projections."""
import itertools as I
import json
from pathlib import Path
import runpy
D=Path(__file__).resolve().parent
Bdir=D.parent/'2026-12-09-route-a-shared-fork-through-a-rank-nine-donor'
v=runpy.run_path(str(Bdir/'verify.py'))
edge=v['edge']
P0=json.loads((Bdir/'26-120.json').read_text())
B=v['geometry'](json.loads((Bdir/'26-124-open.json').read_text()))
donor=v['donor19'](P0)
x=json.loads((D/'33-170.json').read_text())
y=json.loads((D/'33-172.json').read_text())
V=set(range(33))
A=x['source_a']
f={int(k):u for k,u in x['fold'].items()}
assert set(f)==set(range(12)) and len(set(f.values()))==12
assert set(f.values())&set(range(26))=={0,13,19,24,25}
assert x['fold']==y['fold'] and x['source_a']==y['source_a']
Old=set(range(12))-{A['apex']}
p=A['apex']; a,r=A['holes']; rim=[r,*A['rim_order']]
assert len(rim)==len(set(rim))==5 and set(rim)<=Old and a not in rim
cycle={edge(u,w)for u,w in zip(rim,rim[1:]+rim[:1])}
local={e for e in I.combinations(sorted(Old),2)if not set(e)<=set(rim)}|cycle
local|={edge(p,u)for u in Old-{a,r}}
assert local==set().union(*(set(map(tuple,q))for q in A['pages']))
assert [tuple(q)for q in A['ports']]==[edge(a,p),edge(p,r)]+sorted([edge(rim[1],rim[3]),edge(rim[2],rim[4])],
       key=lambda u:[tuple(t)for t in A['ports']].index(u))
EA={edge(f[u],f[w])for u,w in local}
F=v['geometry'](x);E=v['geometry'](y)
cuts=set(map(tuple,x['cuts']))
ret=set(map(tuple,y['returned']))
assert F==(B-cuts)|EA and E==F|ret
assert cuts=={(0,20),(13,22),(19,22),(22,24)}
assert ret=={(0,20),(13,22)}
assert [len(p)for p in x['pages']]==[84,86] and [len(p)for p in y['pages']]==[84,88]
X,Y=v['pages'](x),v['pages'](y)
assert X[0]-Y[0]=={(20,25)} and not (X[1]-Y[1])
assert set.union(*(Y[i]-X[i]for i in range(2)))==ret|{(20,25)}
assert donor<=F and all(e in donor for e in E if set(e)<=set(range(19)))
assert all(set(e)<=set(f.values()) or set(e)<=set(range(26)) for e in E)
portA=[edge(f[u],f[w])for u,w in A['ports']]
assert portA==list(map(tuple,y['ports_a']))==[(28,29),(29,31),(30,32),(0,19)]
H=set(y['support'])
# The two B probe roles are 12 and 13 in this open layout.
assert H=={0,*range(19,26)}
assert {(12,13)}|{edge(u,w)for u in (12,13)for w in H} <= E
ports=[(0,19),(20,23),(21,22),(19,22),(22,24)]
assert set(I.combinations(sorted(H),2))-E==set(ports)
assert (19,24)in E

def assignments(U, F, initial=None, canonical=False):
    C=dict(initial or {})
    order=sorted(U-set(C))
    adj={u:{w for w in U if edge(u,w)in F}for u in U}
    if any(C[a]==C[b]for a,b in F if a in C and b in C):return
    def walk(j,top):
        if j==len(order):
            yield C.copy()
            return
        u=order[j]
        denied={C[w]for w in adj[u]if w in C}
        for t in range(min(9,top+1)if canonical else 9):
            if t in denied:continue
            C[u]=t
            yield from walk(j+1,max(top,t+1))
        C.pop(u,None)
    yield from walk(0,max(C.values(),default=-1)+1)

def key(c,m):
    a=sum((c[u]==c[w])<<k for k,(u,w) in enumerate(portA))
    b=sum((c[u]==c[w])<<k for k,(u,w) in enumerate(m))
    h=len({c[u]for u in H})
    return a,b,h

def verify(board, edges, ps):
    assert list(map(tuple,board['ports_b']))==ps
    AA=set(f.values());BB=H|{12,13}
    A0={e for e in edges if set(e)<=AA}
    B0={e for e in edges if set(e)<=BB}
    active={e for e in edges if set(e)<=AA|BB}
    # The unchanged 19-vertex donor meets the active graph only in
    # the actual triangle {0,12,13}. Any proper palette on that triangle
    # extends to the donor by permuting one known donor word.
    assert AA|BB|set(range(19))==V and (AA|BB)&set(range(19))=={0,12,13}
    assert edges==active|donor
    exact=set()
    for u in assignments(AA,A0,canonical=True):
        for w in assignments(BB,B0,{z:u[z]for z in AA&BB}):
            c=u|w
            if all(c[a]!=c[b]for a,b in active):
                exact.add(key(c,ps))
    assert exact=={tuple(map(int,k.split(',')))for k in board['words']}
    for k,w in board['words'].items():
        v['proper'](edges,w,len(V),9)
        assert key(w,ps)==tuple(map(int,k.split(',')))
    return exact

baseline=verify(x,F,ports[:3])
fine=verify(y,E,ports)
coarse={(a,b&7,h)for a,b,h in fine}
assert len(baseline)==34 and len(fine)==32 and len(coarse)==28 and coarse<baseline
quiet=[(a,b,h)for a,b,h in fine if not b&7]
assert {b for a,b,h in quiet}=={8,16}
assert all(a&1 and not a&2 and h==7 for a,b,h in quiet)
assert all(b&1 and a&12==12 for a,b,h in fine if a&2)
print('33/170 and 33/172, exact nine; 34 to 28 coarse states, 32 fine states')
