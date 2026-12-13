"""Actual old phase vacancies and an A/B shared-K8 veto, verified without external solvers."""
from itertools import combinations
from pathlib import Path
import base64,gzip,json
from rotcheck import e,planar_rotation
D=json.loads(gzip.decompress(base64.b64decode(Path(__file__).with_name('signed.b64').read_bytes())))
def check(d):
    n=d['n'];Q=[set(map(tuple,p))for p in d['pages']];assert len(Q)==2 and not Q[0]&Q[1]
    for p,r in zip(Q,d['rot']):planar_rotation(n,p,r)
    return set.union(*Q)
def proper(n,F,w,k=9):
    assert len(w)==n and all(0<=c<k for c in w)and all(w[u]!=w[v]for u,v in F)
def has(V,F,k):
    A={u:set()for u in V}
    for u,v in F:A[u].add(v);A[v].add(u)
    K=next(X for j in reversed(range(1,k+1))for X in combinations(sorted(V),j)if all(e(u,v)in F for u,v in combinations(X,2)))
    C=dict(zip(K,range(len(K))))
    def tour(U):
        if not U:return True
        L={u:set(range(k))-{C[v]for v in A[u]&C.keys()}for u in U}
        u=min(U,key=lambda u:(len(L[u]),-len(A[u]),u))
        for c in sorted(L[u]):
            C[u]=c
            if tour(U-{u}):return True
            del C[u]
        return False
    return tour(set(V)-C.keys())
for d in D['holes']:
    F=check(d);old=d['old_body'];m=old['n'];Q=set(range(m));B={p for p in F if set(p)<=Q};a,b=d['holes'];U,V=map(set,d['groups'])
    assert B==set(map(tuple,old['edges'])) and not has(Q,B,8)
    proper(m,B,old['word9'])
    assert U|V|Q==set(range(d['n'])) and not U&V and not (U|V)&Q
    assert all(set(e)&Q for e in F)
    for S,z in ((U,a),(V,b)):
        assert {x for x in Q if any(e(x,u)in F for u in S)}==Q-{z}
    for u,h in d['port_owners'].items():
        assert all(int(u)not in p for p in d['pages'][1-h])
    proper(d['n'],F,d['word9'])
    t=d['armed_mode'];w=d['armed_word']
    if t=='equal-only':
        assert a==b
        proper(d['n'],F,w);assert len({w[u]for u in U|V})==1
        # Different colours are both absent from the rank-eight deletion.
        assert not has(Q-{a},{p for p in B if a not in p},7)
    elif t=='different-only':
        assert a!=b
        proper(d['n'],F,w);assert len({w[u]for u in U})==len({w[u]for u in V})==1
        assert w[min(U)]!=w[min(V)]
    else:
        assert t=='both-mono-forbidden' and a!=b and w is None
        assert not has(Q-{a,b},{p for p in B if a not in p and b not in p},7)
    # For distinct holes a common monochrome hue is forbidden at every
    # old vertex, so the rank-nine body would have only eight.
    print('Native actual phase-hole relation',d['n'],len(F),d['holes'],t)
for d in D['overlap']:
    E=check(d);s=d['source_b'];F=check(s);n=d['n']
    assert E-F==set(map(tuple,d['added'])) and F<=E
    proper(n,E,d['word9']);w=d['old_host_both_match'];proper(n,F,w)
    L=d['flags'];assert all(w[u]==w[v]for u,v in L)
    Q={u:u for u in range(n)};r=next(iter(set(L[0])&set(L[1])))
    for p in L:
        assert r in p
        Q[next(v for v in p if v!=r)]=r
    G={e(Q[u],Q[v])for u,v in E}
    K=next((t for t in combinations(sorted(set(Q.values())),10)if set(combinations(t,2))<=G),None)
    assert K is not None or not has(set(Q.values()),G,9)
    print('Native shared-K8 branch veto',n,len(E),L,'literal ten-clique in colour quotient',bool(K))
for d in D['opposite']:
    F=check(d);a=d['sourceA'];b=d['sourceB'];J=d['mapB']
    assert a['armed_mode']=='equal-only' and b['armed_mode']=='different-only'
    assert a['holes'][0]==a['holes'][1] and b['holes'][0]!=b['holes'][1]
    assert len(J)==len(set(J))==b['n'] and set(range(a['n']))|set(J)==set(range(d['n']))
    assert {frozenset(J[u]for u in t)for t in b['groups']}=={frozenset(t)for t in a['groups']}
    AA=check(a);BB=check(b)
    assert F==AA|{e(J[u],J[v])for u,v in BB}
    port=set(sum(a['groups'],[]));old=set(range(a['n']))&set(J)-port
    assert len(old)==int(d['oldshare']is not None)
    if old:assert old=={a['holes'][0]} and J[d['oldshare']]==a['holes'][0]
    ownerA={int(u):h^(int(u)in d['phase_moves'][0])for u,h in a['port_owners'].items()}
    ownerB={J[int(u)]:h^d['flip']^(int(u)in d['phase_moves'][1])for u,h in b['port_owners'].items()}
    for h,Q0 in enumerate(d['pages']):
        assert all(all(ownerA[u]==h or ownerB[u]==h for u in p if u in port)for p in Q0)
        for u,v in Q0:
            if u in port and v in set(range(a['n']))-port-old:assert ownerA[u]==h
            if v in port and u in set(range(a['n']))-port-old:assert ownerA[v]==h
            if u in port and v in set(J)-port-old:assert ownerB[u]==h
            if v in port and u in set(J)-port-old:assert ownerB[v]==h
    assert all(ownerA[u]!=ownerB[u]for u in port)
    proper(d['n'],F,d['word9'])
    # The restrictions to the two literal subgraphs are the individually
    # verified sign types, hence the same two groups cannot both be mono.
    print('Native opposite signs on eight common sites',d['n'],len(F),'shared old',len(old))
