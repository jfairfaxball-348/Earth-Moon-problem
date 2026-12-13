"""Standard-library verification of the 2x2 selector contact budget."""
import json
from itertools import combinations
from pathlib import Path
from rotation_replay import verify_pages
D=json.loads(Path(__file__).with_name('data.json').read_text())
P=tuple(map(tuple,D['support']));F=tuple(map(tuple,D['frame']));E=P+F
assert P==tuple((v,6+2*i+j)for i in range(2)for j in range(2)for v in (0,1,2+i,4+j))
assert F==tuple(combinations(range(2,6),2))+((0,1),(0,4),(0,5),(1,2),(1,3))
def subdiv(mask):
    adj=[set()for _ in range(10)]
    for i,(u,v)in enumerate(E):
        if mask>>i&1:adj[u].add(v);adj[v].add(u)
    K={u for u in range(10)if adj[u] and len(adj[u])!=2}
    H={u:set()for u in K};used=set()
    for u in K:
        for v in adj[u]:
            start=u;prev=u
            while v not in K:
                e=tuple(sorted((prev,v)))
                assert len(adj[v])==2 and prev in adj[v]
                used.add(e)
                prev,v=v,next(iter(adj[v]-{prev}))
            used.add(tuple(sorted((prev,v))))
            assert v!=start and v not in H[start]
            H[start].add(v)
    assert len(used)==mask.bit_count()
    if len(K)==5:return all(len(H[u])==4 for u in K)
    if len(K)!=6 or any(len(H[u])!=3 for u in K):return False
    A=H[min(K)];B=K-A
    return len(A)==len(B)==3 and all(H[u]==B for u in A) and all(H[u]==A for u in B)
bad=D['forbidden']
assert len(bad)==len(set(bad)) and all(0<m<1<<len(E) and subdiv(m)for m in bad)
Pfull=(1<<16)-1;Ffull=(1<<11)-1
supers=[]
for j in range(Ffull+1):
    n=Ffull^j;l=n;s=0
    while True:
        s|=1<<(j|l)
        if not l:break
        l=(l-1)&n
    supers.append(s)
constraints=[(m&Pfull,supers[m>>16])for m in bad]
all_options=(1<<(Ffull+1))-1
allowed=[]
for k in range(4):
    U=0
    for ids in combinations(range(16),k):
        missing=sum(1<<j for j in ids);ban=0
        for q,upper in constraints:
            if not q&missing:ban|=upper
        U|=all_options^ban
    allowed.append(U)
for k in range(4):
    for i in range(k+1):
        assert not any((allowed[i]>>j&1) and (allowed[k-i]>>(Ffull^j)&1)for j in range(Ffull+1))
S=D['feasible'];Q=[set(map(tuple,B))for B in S['frame']];O=[set(map(tuple,B))for B in S['omitted']]
assert sum(map(len,O))==4 and all(B<=set(P)for B in O)
assert Q[0].isdisjoint(Q[1]) and Q[0]|Q[1]==set(F)
for i,c in enumerate(S['page_tests']):
    assert verify_pages(c)==[(set(P)-O[i])|Q[i],set()]
print('3 or fewer missing contacts are impossible; exact 4-contact-loss pair replays.')
