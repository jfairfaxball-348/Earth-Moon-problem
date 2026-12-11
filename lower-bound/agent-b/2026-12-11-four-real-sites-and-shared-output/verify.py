#!/usr/bin/env python3
"""Independent rotations, exact chromatic ranks and source selector checks."""
import itertools
import json
from pathlib import Path
from rotation_replay import edge,verify_pages

def words(n,edges,k):
    adj=[set() for _ in range(n)]
    for u,v in edges:
        adj[u].add(v);adj[v].add(u)
    at=[-1]*n
    def walk(left,used):
        if not left:
            yield tuple(at);return
        seen={v:{at[u] for u in adj[v] if at[u]>=0} for v in left}
        v=max(left,key=lambda v:(len(seen[v]),len(adj[v]),v))
        for c in range(min(k,used+1)):
            if c not in seen[v]:
                at[v]=c
                yield from walk(left-{v},max(c+1,used))
        at[v]=-1
    yield from walk(set(range(n)),0)

def is_word(w,n,F,k):
    return len(w)==n and all(0<=x<k for x in w) and all(w[u]!=w[v]for u,v in F)

def clique(s):
    return set(itertools.combinations(sorted(s),2))

def verify_native(mouth,A):
    R=verify_pages(mouth);ref=mouth['ref'];tips=mouth['outputs']
    modes={tuple(i for i in tips if w[i]==w[ref])for w in words(mouth['n'],R,9)}
    assert modes=={(i,)for i in tips}
    size=set()
    for z in A:
       F=verify_pages(z);n=z['n'];base=z['cone'];K=verify_pages(base);n0=base['n'];x=z['root']
       assert x==n0-1==base['apex']
       assert is_word(base['word9'],n0,K,9)
       assert {edge(i,x)for i in range(n0-1)}<=K
       assert next(words(n0-1,{e for e in K if x not in e},7),None) is None
       assert is_word(z['word9'],n,F,9)
       M0=dict(z['shared']);assert len(M0)==len(set(M0.values()))==4
       assert n==n0+mouth['n']-len(M0)
       assert set(M0)==set(mouth['portal'])|{i for i in tips if i in M0}
       assert len(set(M0)&set(tips))==1
       assert x in {M0[i]for i in mouth['portal']}
       M=M0|dict(zip(sorted(set(range(mouth['n']))-M0.keys()),range(n0,n),strict=True))
       mapped={edge(M[a],M[b])for a,b in R}
       assert F==K|mapped|{edge(x,M[ref])}
       assert edge(x,M[ref]) in F
       assert z['tips']==[M[i]for i in tips] and z['reference']==M[ref]
       p=z['separating_page'];S0={M[i]for i in mouth['portal']}
       Q={tuple(e)for e in z['pages'][p] if not S0.intersection(e)}
       seen={M[ref]};stack=[M[ref]]
       for v in stack:
          for e in Q:
             if v in e:
                (w,)=set(e)-{v}
                if w not in seen:seen.add(w);stack.append(w)
       assert not seen.intersection(z['tips'])
       for i,t in enumerate(z['tips']):
          w=z['modes'][str(1<<i)]
          assert is_word(w,n,F,9) and [j for j in z['tips']if w[j]==w[M[ref]]]==[t]
       size.add((n,len(F)))
       print(n,len(F),'actual four-site overlap; 3 surviving exact choice modes')
    assert size=={(29,147),(35,179),(37,192)}

def verify_obstruction(z):
    d=z['graph'];c=z['certificate'];F={tuple(e)for e in d['edges']};n=d['n'];a=c['a']
    assert is_word(d['word10'],n,F,10)
    assert next(words(n,F,9),None) is None
    Y=set(c['Y']);M={int(u):set(K)for u,K in c['merged_cliques'].items()}
    assert len(Y)==8 and a not in Y and clique(Y)<=F
    assert M.keys()=={u for u in Y if edge(a,u)not in F}
    for u,K in M.items():
       assert len(K)==8 and not K&(Y|{a}) and clique(K)<=F
       assert all(edge(a,v)in F or edge(u,v)in F for v in K)
    print(n,len(F),'exact ten, excluded by simultaneous private return contraction')

if __name__=='__main__':
    D=json.loads(Path(__file__).with_name('certificate.json').read_text())
    verify_native(D['mouth'],D['charts'])
    for x in D['excluded']:verify_obstruction(x)
