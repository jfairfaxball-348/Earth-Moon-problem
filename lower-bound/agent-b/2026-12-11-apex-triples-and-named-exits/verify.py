#!/usr/bin/env python3
"""Replay A/B apex charts and the full native five-terminal exit relation."""
from pathlib import Path
from functools import lru_cache
from itertools import combinations
import json
from rotation_replay import verify_pages
from exit_projection import projection,partitions

def good(n,E,w):
    assert len(w)==n and set(w)==set(range(9)) and all(w[x]!=w[y]for x,y in E)

def triple_modes(d):
    E=verify_pages(d);r=d['root'];B=set(range(18))-{r}
    assert len(B)==17 and all(tuple(sorted((u,r)))in E for u in B)
    good(18,E,d['word9'])
    def indep(T):return all(e not in E for e in combinations(T,2))
    assert not any(indep(q)for q in combinations(sorted(B),4))
    S=[t for t in combinations(sorted(B),3)if indep(t)]
    @lru_cache(None)
    def pairing(T):
        if not T:return 0
        a,*R=T
        return max([pairing(tuple(R))]+[1+pairing(tuple(x for x in R if x!=b))
                   for b in R if (a,b)not in E])
    ok=[]
    for k in range(1,len(S)+1):
        for ids in combinations(range(len(S)),k):
            U={v for i in ids for v in S[i]}
            if len(U)==3*k and 2*k+pairing(tuple(sorted(B-U)))>=9:
                ok.append(ids)
    return E,S,ok

def main():
    K=json.loads(Path(__file__).with_name('certificate.json').read_text())
    for key,m,nt,ns in (('A_base_universal',92,9,22),('B_remount_universal',94,5,11)):
        d=K[key];E,T,M=triple_modes(d)
        assert (len(E),len(T),len(M))==(m,nt,ns)
        assert set(x for t in M for x in t)==set(range(nt))
        t0=d.get('independent_triples',d.get('triangles'))
        m0=d.get('supported_triple_packs',d.get('support_patterns'))
        assert T==list(map(tuple,t0))
        assert set(M)==set(map(tuple,m0))
        print('actual universal donor',len(E),len(T),'triples',len(M),'exact supports')
    d=K['A_two_exits'];E=verify_pages(d);a,x,y,u,v=d['marked']
    assert len(E)==103 and (a,x)in E and (u,v)in E
    M=projection(20,E,d['marked'])
    A={tuple(map(int,w.split(','))):v for w,v in d['full_projection'].items()}
    assert len(M)==21 and set(M)==set(A)
    for w,z in A.items():
        assert len(z)==20 and tuple(map({c:i for i,c in enumerate(dict.fromkeys(z[j]for j in d['marked']))}.get,
            (z[j]for j in d['marked'])))==w
        good(20,E,z)
    B=set(range(20))-set(d['marked'])
    for t in (u,v):
        assert all(any(tuple(sorted((b,i)))in E for i in (x,y,t))for b in B)
    # When controls agree, their colour is not the root shade, so both
    # three-site covering conditions give two different native NAE rules.
    assert all(w[1]!=w[2] or (w[1]!=w[3] and w[1]!=w[4])for w in M)
    print('actual named exit gate: all 21 exact boundary patterns; both overlapping NAE constraints')
    marked=d['marked'];site_to_i={x:i for i,x in enumerate(marked)}
    ruled=[]
    for p in partitions(5):
        h={u:marked[p.index(p[site_to_i[u]])] if u in site_to_i else u for u in range(20)}
        if any(h[a]==h[b]for a,b in E):continue
        if any(all(p[i]!=p[j] or w[i]==w[j] for i,j in combinations(range(5),2))for w in M):continue
        n=len(set(h.values()))
        size=len({tuple(sorted((h[a],h[b])))for a,b in E})
        assert size>6*n-12
        ruled.append((p,n,size))
    assert len(ruled)==4
    print('all non-nine loopless marked quotients exceed the two-layer Euler cap:',ruled)
if __name__=='__main__':main()
