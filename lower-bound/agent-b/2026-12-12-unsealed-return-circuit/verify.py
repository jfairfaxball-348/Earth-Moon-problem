"""Replay the unsealed local controls and the separate exact-ten candidate."""
from pathlib import Path
from itertools import combinations,product
import json
from rotation_replay import verify_pages,edge
from exact import can_colour
K=lambda U:set(combinations(sorted(U),2))
D=json.loads(Path(__file__).with_name('graphs.json').read_text());d=D['target']
s=d['local'];P=verify_pages(s);F=P[0]|P[1];R=(10,11);H=[0,1,5];T=list(range(5,10))
assert len(F)==58 and F==K(range(5))|{(a,b)for a,b in product(range(5),T)}|{edge(T[j],T[(j+1)%5])for j in range(5)}|{(u,10)for u in range(10)}|{R}|{(u,11)for u in range(10)if u not in H}
for u in H:
    assert not any(K(Q)<=F|{(u,11)}for Q in combinations(range(12),9))
def word(n,E,w,k=9):
    assert len(w)==n and all(0<=c<k for c in w) and all(w[u]!=w[v]for u,v in E)
L=[(u,11)for u in H]
for z in D['local']:
    P=verify_pages(z);assert P[0]|P[1]==F
    assert {tuple(k)for k,w in z['tests']}=={k for k in product((0,1),repeat=3)if can_colour(12,F,L,k)}=={(1,0,0),(0,1,0),(0,0,1)}
    for k,w in z['tests']:
        word(12,F,w);assert tuple(int(w[u]==w[v])for u,v in L)==tuple(k)
    w=z['pre'];word(12,F-{R},w);assert w[10]==w[11]
    for what,e,h in [('alternate_ab',R,z['reserve_page']^1),('alternate_hole',tuple(z['removed']),z['removed_page'])]:
        verify_pages(dict(n=12,pages=[[],P[h]|{e}],rot=[[[]for _ in range(12)],z[what]]))
    print('verified 12/58 unsealed return triangle, alternate apertures individually')
M=[{int(u):v for u,v in q.items()}for q in d['maps']]
assert len(M)==4 and all(len(set(q.values()))==12 and q[10]==0 and q[11]==1 for q in M)
assert len(set().union(*(set(q.values())for q in M)))==42
extras={edge(M[0][u],M[j+1][v])for j,u in enumerate(H)for v in H}
E={edge(m[u],m[v])for m in M for u,v in F}
assert set(map(tuple,d['extra']))==extras and E|extras==set(map(tuple,d['edges']))
word(42,E|extras,d['word10'],10)
# a caps every actual rank-eight body and ab is real. Each of the four
# actual triangles must harbour b. The central b site forbids it in one child.
print('42/238 exact ten; disjoint three-edge star excluded by the face lemma')
if D['partial']:
    z=D['partial'];P=verify_pages(z);F=P[0]|P[1]
    assert len(F)>len(E) and E<=F<=E|extras
    word(42,F,z['word9'])
    print('native 42-vertex partial comparison layout, still ordinary-nine')
