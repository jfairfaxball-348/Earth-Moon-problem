"""Check both rotations and the exact positive weighted nine-colour certificates."""
import itertools as I
import json
from pathlib import Path

def plane(n, F, R):
    D = {(u,v) for u,a in enumerate(R) for v in a}
    assert len(R) == n and len(D) == sum(map(len,R))
    assert D == {(a,b) for u,v in F for a,b in ((u,v),(v,u))}
    todo = set(range(n))
    while todo:
        root = min(todo)
        todo.remove(root)
        A = [root]
        for u in A:
            for v in R[u]:
                if v in todo:
                    todo.remove(v)
                    A.append(v)
        E = {(u,v) for u in A for v in R[u]}
        if not E:
            continue
        m = len(E)//2
        faces = 0
        while E:
            z = t = min(E)
            faces += 1
            while z in E:
                E.remove(z)
                u,v = z
                z = (v,R[v][(R[v].index(u)-1)%len(R[v])])
            assert z == t
        assert len(A)-m+faces == 2

for d in json.loads(Path(__file__).with_name('graphs.json').read_text()):
    n = d['n']
    E = set(map(tuple,d['edges']))
    P,Q = (set(map(tuple,a)) for a in d['pages'])
    assert len(E)==len(d['edges']) and all(0<=u<v<n for u,v in E)
    assert not P&Q and P|Q==E
    for page, r in zip((P,Q),d['rotations'],strict=True):
        plane(n,page,r)
    w = d.get('weights',d.get('weight'))
    k = d.get('independent_weight_cap',d.get('cap'))
    c = d['word9']
    assert len(w)==len(c)==n and min(w)>0 and sum(w)==9*k
    assert set(c)==set(range(9)) and all(c[u]!=c[v] for u,v in E)
    # If any heavier independent set exists, a minimal one has at most k+1 sites.
    for size in range(1,k+2):
        for S in I.combinations(range(n),size):
            if sum(w[u] for u in S)>k:
                assert any(f in E for f in I.combinations(S,2))
    assert all(sum(w[u] for u in range(n) if c[u]==i)==k for i in range(9))
    print(f'{n}/{len(E)}: two planar layers, exact chromatic number nine, weight {sum(w)}/{k}')
