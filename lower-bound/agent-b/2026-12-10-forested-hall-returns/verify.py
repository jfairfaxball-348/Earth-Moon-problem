#!/usr/bin/env python3
"""Check literal rotations, labelled overlaps and exact profile, without SAT."""
import base64, gzip, json, itertools as I
from pathlib import Path
from previous_fork import verify_pages,receiver,check_hall,w9,edge,p2,modes

def rows(d):
    E=verify_pages(d)
    got=set()
    for a,w in d['mode_words']:
        w9(w,E,d['n'])
        assert tuple(a)==tuple(int(w[u]==w[v])for u,v in d['pairs'])
        got.add(tuple(a))
    return got,E

def verify(p):
    H=p['previous'];A=verify_pages(H); backbone=receiver(p['receiver'])
    B,M=check_hall(p['hall']); R=[{int(a):b for a,b in f.items()}for f in H['roles']]
    marks=[[edge(f[a],f[b])for a,b in M]for f in R]
    assert A==backbone|set.union(*({edge(f[a],f[b])for a,b in B}for f in R))
    assert list(map(tuple,H['pairs']))==[marks[0][0],marks[1][0],*marks[0][1:],*marks[1][1:]]
    J=p['one_share'];C=verify_pages(J)
    tag,a,b=J['move'];assert tag=='share' and a>=21 and b>=21
    U={u:i for i,u in enumerate(sorted(set(range(H['n']))-{b}))}
    f={u:U[a if u==b else u] for u in range(H['n'])}
    assert C=={edge(f[a],f[b])for a,b in A}
    assert list(map(tuple,J['pairs']))==[edge(f[a],f[b])for a,b in H['pairs']]
    for d in p['graphs']:
        D=H if d['old_n']==H['n'] else J
        base=A if D is H else C
        T=d['tile'];E0=verify_pages(T); marks=[m for m in T['copies']if len(m)==2]
        assert T['j']==d['tile_j'] and sorted(sum(T['copies'],[]))==list(range(T['n']))
        Q={u:j for j,M in enumerate(T['copies'])for u in M}
        assert {edge(Q[a],Q[b])for a,b in E0}==p2(range(10))
        X={int(a):b for a,b in d['map'].items()}
        assert len(X)==T['n'] and len(set(X.values()))==T['n']
        roots=[edge(X[a],X[b])for a,b in marks]
        ports=list(map(tuple,d['actual_inputs']))
        assert roots[:2]==ports[:2] and ports[2] in roots[2:] and len({u for s in ports for u in s})==6
        assert set(X.values())&set(range(D['n']))=={u for s in ports for u in s}
        fresh=[f for f in roots[2:] if f!=ports[2]]
        assert fresh==list(map(tuple,d['extra_ports']))
        for h,L in enumerate(T['pages']):
            G=[{u}for u in range(T['n'])]
            for a,b in L:
                Z=G[a]|G[b]
                for u in Z:G[u]=Z
            a,b=marks[0];c,d0=marks[1]
            assert all(any(u in e for e in L)for u in [a,b,c,d0])
            assert G[a]!=G[b] and G[c]!=G[d0]
            assert {frozenset(G[a]),frozenset(G[b])}!={frozenset(G[c]),frozenset(G[d0])}
            assert len({frozenset(G[u])for u in [a,b,c,d0]})==3
        seen,E=rows(d);assert E==base|{edge(X[a],X[b])for a,b in E0}
        old=list(map(tuple,D['pairs']));assert list(map(tuple,d['pairs']))==old+fresh
        ids=[old.index(f)for f in ports]
        W={t+v for t in modes() for v in I.product((0,1),repeat=len(fresh))
           if not(all(t[i]for i in ids) and all(v))}
        # Necessity: old receiver OR + two old Hall clauses, and one new
        # literal K10 quotient if all three old and all fresh marks agree.
        # Sufficiency: the exact proper-nine words above.
        assert W==seen and len(seen)==len(d['mode_words'])==d['expected']
        assert len(W) in (129,261) and len(set(t[:6]for t in W))==33
        if 'open_extension' in d:
            F=d['open_extension'];f=fresh[1];h=F['owner']
            assert tuple(F['edge'])==f and f not in E and F['n']==d['n']
            assert verify_pages(F)==E|{f}
            for j in range(2):
                assert set(map(tuple,F['pages'][j]))==set(map(tuple,d['pages'][j]))|({f}if j==h else set())
        print('verified three-old-pair Hall return',d['n'],len(E),[len(q)for q in d['pages']],len(W))
if __name__=='__main__':verify(json.loads(gzip.decompress(base64.b64decode(Path(__file__).with_name('certificate.json.gz.b64').read_bytes()))))
