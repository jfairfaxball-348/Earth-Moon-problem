"""Recompute planar rotations, nine-colouring, and literal comparison cuts."""
from itertools import product
from pathlib import Path
import json,sys

def faces(n,P,R):
    assert len(R)==n and all(len(row)==len(set(row)) for row in R)
    D={(u,v) for u,row in enumerate(R) for v in row}
    assert D=={(u,v) for a,b in P for u,v in ((a,b),(b,a))}
    todo=set(range(n))
    while todo:
        q=[min(todo)];todo.remove(q[0])
        for u in q:
            for v in R[u]:
                if v in todo:todo.remove(v);q.append(v)
        if len(q)==1:continue
        F={(u,v) for u in q for v in R[u]};m=len(F)//2;k=0
        while F:
            x,y=start=min(F);k+=1
            while (x,y) in F:
                F.remove((x,y));x,y=y,R[y][(R[y].index(x)-1)%len(R[y])]
            assert (x,y)==start
        assert len(q)-m+k==2

from itertools import combinations
root=Path(__file__).resolve().parent
def get(f):return json.loads((root/f).read_text())
def e(a,b):return tuple(sorted((a,b)))
def es(d):return set(map(tuple,d['edges']))
def check(d):
    n=d['n'];A=es(d);P=[set(map(tuple,p))for p in d['pages']]
    assert len(A)==len(d['edges']) and len(P)==len(d['rot'])==2 and not P[0]&P[1] and A==P[0]|P[1]
    assert all(0<=a<b<n for a,b in A)
    for p,r in zip(P,d['rot']):faces(n,p,r)
    proper(d['word9'],A,n,9)
    return A,P
def proper(w,A,n,k):
    assert len(w)==n and all(c in range(k)for c in w) and all(w[a]!=w[b]for a,b in A)
d=get('graft-59.json');g=get('native-path.json');h=get('three-linked-and-paired.json')
D,DP=check(d);G,GP=check(g);H,HP=check(h)
assert g['n']==62 and len(G)==317 and h['n']==66 and len(H)==351
assert g['status']==h['status']=='CONTROL'
assert all(p<=q<=r for p,q,r in zip(DP,GP,HP))
mods=[(59,60,61),(62,63),(64,65)]
components=[{(59,60),(60,61)},{(62,63)},{(64,65)}]
assert {e for e in H if e[0]>=59}==set.union(*components)
rows={v:sorted(a for a,b in H if b==v and a<59) for v in range(59,66)}
assert [len(rows[v]) for v in range(59,66)]==[8,7,8,8,8,8,8]
assert [rows[v] for v in mods[0]]==g['taps']
assert {e for e in H if e[1]<62}==G
assert (59,60) in GP[0] and (60,61) in GP[1]
def lists(w,U):return [set(range(9))-{w[v]for v in rows[u]}for u in U]
def lifts(L,U,E):return [dict(zip(U,p)) for p in product(*map(sorted,L)) if all(p[U.index(a)]!=p[U.index(b)] for a,b in E)]
w=g['blocked_parent'];proper(w,D,59,9)
L=lists(w,mods[0]);assert L==[{0},{0,1},{1}]
for edge in components[0]:
    x=lifts(L,mods[0],components[0]-{edge})
    assert len(x)==1
    full=w+[x[0][v] for v in mods[0]]
    proper(full,G-{edge},62,9)
    print('Single path edge removed:',edge,full[59:])
for tag,w in sorted(get('outcomes.json').items()):
    proper(w,D,59,9)
    y=tuple(int(not lifts(lists(w,u),u,F)) for u,F in zip(mods,components))
    assert ''.join(map(str,y))==tag
    if tag=='000':
        full=w[:]
        for u,F in zip(mods,components):
            x=lifts(lists(w,u),u,F)[0]
            full.extend(x[v]for v in u)
        proper(full,H,66,9)
assert set(get('outcomes.json'))=={''.join(p)for p in product('01',repeat=3)}
# The base is K8-free by its source packet. Check new K8s by enumerating seven neighbours.
for v in range(59,66):
    N={a if b==v else b for a,b in H if v in (a,b)}
    assert all(any(e(a,b) not in H for a,b in combinations(C,2)) for C in combinations(N,7))
print('Verified splits and all eight outcomes:',list(map(len,GP)),list(map(len,HP)))
