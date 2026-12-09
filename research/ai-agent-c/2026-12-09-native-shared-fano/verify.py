"""Solver-free verification of the native shared-body OR stars and the cyclic partial.
Run: python verify.py (with certificate.json in the same directory).
"""
from pathlib import Path
from itertools import combinations
import json

PORTS = [(0,3),(4,7),(5,6)]
SHARED = {0,1,3}
LOCAL = set(combinations(range(10),2)) - set(PORTS)
def e(u,v):
    assert u != v
    return tuple(sorted((u,v)))
def mapped(m): return {e(m[u],m[v]) for u,v in LOCAL}
def star_maps(r):
    maps=[dict(enumerate(range(10)))]
    n=10
    for _ in range(r-1):
        m={v:v for v in SHARED}
        for v in range(10):
            if v not in m:
                m[v]=n; n+=1
        maps.append(m)
    return maps

def rotation_check(n, E, R):
    assert len(R)==n
    darts={(u,v) for u,row in enumerate(R) for v in row}
    assert len(darts)==sum(map(len,R))
    assert {e(u,v) for u,v in darts}==E
    assert all((v,u) in darts for u,v in darts)
    unseen=set(range(n))
    while unseen:
        root=unseen.pop(); vertices=[root]
        for u in vertices:
            for v in R[u]:
                if v in unseen:
                    unseen.remove(v); vertices.append(v)
        todo={(u,v) for u in vertices for v in R[u]}
        m=len(todo)//2; faces=int(not todo)
        while todo:
            u,v=first=min(todo)
            while True:
                todo.remove((u,v))
                u,v=v,R[v][(R[v].index(u)+1)%len(R[v])]
                if (u,v)==first:break
            faces+=1
        assert len(vertices)-m+faces==2

def graph_check(row,maps,partial=False):
    n=row['n']; U=set().union(*(mapped(m) for m in maps))
    s=row['assignment']; assert len(s)==len(U)
    assert set(s)<=set('012' if partial else '01')
    assert all(0<=u<v<n for u,v in U)
    F=[{uv for uv,c in zip(sorted(U),s) if c==str(j)} for j in range(2)]
    for j,p in enumerate(F): rotation_check(n,p,row['rotations'][j])
    assert not F[0]&F[1]
    assert len(F[0]|F[1])+s.count('2')==len(U)
    return U,F

def verify_star(row):
    n=row['n']; r=(n-3)//7
    assert n==7*r+3 and r in (2,3,4)
    maps=star_maps(r)
    for a,b in combinations(maps,2):assert set(a.values())&set(b.values())==SHARED
    assert set().union(*(set(m.values()) for m in maps))==set(range(n))
    U,F=graph_check(row,maps)
    assert len(U)==40*r+2
    ports=[PORTS[0]]+[e(m[u],m[v]) for m in maps for u,v in PORTS[1:]]
    assert len({v for p in ports for v in p})==2*len(ports)
    assert all(p not in U for p in ports)
    for j,m in enumerate(maps):
        S=set(m.values())
        assert U & set(combinations(sorted(S),2)) == mapped(m)
        assert {e(m[u],m[v]) for u,v in PORTS} == {ports[0],ports[2*j+1],ports[2*j+2]}
    # In a proper nine-colouring of each K10 minus three disjoint edges,
    # at least one of its missing pairs must have equal colours.
    # Conversely construct a literal nine-word for every allowed mask,
    # fixing colours on the common triple across all tiles.
    words={}
    for mask in range(1<<len(ports)):
        if not all(mask & (1|(1<<(2*j+1))|(1<<(2*j+2))) for j in range(r)):continue
        par=list(range(n)); w=[-1]*n
        for i,(u,v) in enumerate(ports):
            if mask>>i&1:par[v]=u
        for m in maps:
            V=set(m.values())
            C={par[v]:w[v] for v in V if w[v]>=0}
            free=iter(c for c in range(9) if c not in C.values())
            for v in sorted(V):
                if par[v] not in C:C[par[v]]=next(free)
                w[v]=C[par[v]]
        assert all(0<=c<9 for c in w)
        assert all(w[u]!=w[v] for u,v in U)
        assert sum((w[u]==w[v])<<i for i,(u,v) in enumerate(ports))==mask
        words[str(mask)]=w
    assert len(words)==4**r+3**r
    print(f'NATIVE {n}/{len(U)}: {len(F[0])}+{len(F[1])}; {len(words)} exact modes; ports {ports}')
    return words

def main():
    cert=json.loads((Path(__file__).parent/'certificate.json').read_text())
    assert [r['n'] for r in cert['stars']]==[17,24,31]
    for row in cert['stars']:verify_star(row)
    row=cert['cyclic_partial']; maps=[{int(k):v for k,v in m.items()} for m in row['maps']]
    U,F=graph_check(row,maps,partial=True)
    assert row['n']==24 and len(U)==126 and len(F[0]|F[1])==124
    for j,m in enumerate(maps):
        assert {e(m[u],m[v]) for u,v in PORTS}=={tuple(row['ports'][i]) for i in row['lines'][j]}
    print('CYCLIC PARTIAL',len(F[0]),len(F[1]),'of',len(U),'missing',sorted(U-F[0]-F[1]))
    print('PASS: exact colour modes and independent combinatorial planar rotations of three native boards; one unresolved partial.')
if __name__=='__main__':main()
