import json
from itertools import combinations
from pathlib import Path
from rotation_replay import verify_pages
r=json.loads(Path(__file__).with_name('source.json').read_text())
n=r['n'];E=verify_pages(r);assert (n,len(E))==(35,185)
w=r['word9'];assert len(w)==n and set(w)==set(range(9)) and all(w[u]!=w[v] for u,v in E)
A=[set() for _ in range(n)]
for u,v in E:A[u].add(v);A[v].add(u)
ends=(3,20,10,16)
assert min(map(len,A))==9
assert [len(A[i]) for i in ends]==[11,11,10,12]
z=sorted((u,v) for u,v in E if not A[u]&A[v])
assert z==[(3,20),(10,16)]
Q=[(u,v) for u,v in sorted(E) if len(A[u]&A[v])==1]
assert Q==[(2,18),(5,16),(5,17),(27,30)]
assert {(u,v) for u,v in E if u in ends and v in ends}=={(3,10),(3,20),(10,16),(16,20)}
V=(1<<n)-1;M=[sum(1<<v for v in a) for a in A]
def independent(U,k):
    if k==0:
        yield 0
        return
    while U.bit_count()>=k:
        x=U&-U;U^=x
        for q in independent(U&~M[x.bit_length()-1],k-1):
            yield x|q
F=list(independent(V,5))
assert len(F)==186 and all(a&b for a,b in combinations(F,2)) and not list(independent(V,6))
K=V
for a in F:K&=a
assert K==0
print('Verified the native 35/185 chart and two disjoint triangleless edges.')
print('Every true 38-site clique expansion has the exact degree/triangle obstruction in README.md.')

for z in json.loads(Path(__file__).with_name('repaired-charts.json').read_text()):
    P=verify_pages(z)
    assert P==(E-set(map(tuple,z['deleted'])))|set(map(tuple,z['added']))
    assert set(map(tuple,z['added']))=={(3,16),(10,20)}
    assert z['n']==n and len(P) in (185,186)
    A1=[set()for _ in range(n)]
    for u,v in P:A1[u].add(v);A1[v].add(u)
    assert all(A1[u]&A1[v]for u,v in P)
    if len(P)==186:
        assert z['deleted']==[[5,17]]
        assert all(len(A1[u]&A1[v])>=2 for u,v in ((3,20),(10,16)))
        assert all((u,v)in P for u,v in combinations(sorted(ends),2))
    M=[sum(1<<v for v in a) for a in A1]
    F=list(independent(V,5))
    assert len(F)==z['five_count'] and all(a&b for a,b in combinations(F,2)) and not list(independent(V,6))
    w=z['word9']
    assert len(w)==n and set(w)==set(range(9))and all(w[u]!=w[v]for u,v in P)
    assert n>5+7*4
    print(f'Verified native {n}/{len(P)} triangle-pocket repair; exact nine, {len(F)} intersecting fives.')
