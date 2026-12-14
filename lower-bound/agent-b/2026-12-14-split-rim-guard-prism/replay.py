"""Verify the split-rim nine-colour relations and the literal planar drawings."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import json
def e(a,b):return tuple(sorted((a,b)))
def rotations(P,R,n):
 assert len(R)==n and { (u,v) for u,N in enumerate(R) for v in N} == {(a,b) for x,y in P for a,b in ((x,y),(y,x))}
 assert all(len(set(r))==len(r) for r in R)
 U=set(range(n));D={(a,b) for a,N in enumerate(R) for b in N}
 while U:
  S={min(U)};Q=list(S);f=0
  for v in Q:
   for u in R[v]:
    if u not in S:S.add(u);Q.append(u)
  U-=S
  if len(S)==1:continue
  for a in S:
   for b in R[a]:
    if (a,b) not in D:continue
    f+=1;t=(a,b);x,y=t
    while (x,y) in D:
     D.remove((x,y));x,y=y,R[y][(R[y].index(x)-1)%len(R[y])]
    assert (x,y)==t
  assert len(S)-sum(len(R[v])for v in S)//2+f==2
 assert not D
def extend(E, pins):
    adj=[{v for v in range(13) if e(u,v) in E} for u in range(13)]
    W=dict(pins)
    if any(W[u]==W[v] for u,v in E if u in W and v in W):
        return False
    def rec():
        if len(W)==13:
            return True
        L=[(set(range(9))-{W[v] for v in adj[u] if v in W},u)
           for u in range(13) if u not in W]
        A,u=min(L,key=lambda z:(len(z[0]),-len(adj[z[1]]),z[1]))
        for c in A:
            W[u]=c
            if rec():
                return True
            del W[u]
        return False
    return rec()

def graph(d):
    n=d['n']; E={tuple(z) for z in d['edges']};P=[{tuple(z) for z in p} for p in d['pages']]
    assert P[0]|P[1]==E and not P[0]&P[1] and len(E)==len(d['edges'])
    assert all(0<=a<b<n for a,b in E)
    for p,R in zip(P,d['rot']):
        rotations(p,R,n)
    w=d['word9'];assert len(w)==n and all(0<=c<9 for c in w) and all(w[u]!=w[v] for u,v in E)
    return E,P

def verify(d,dual):
    E,P=graph(d)
    r=d['root'] if dual else d['apex']
    a,b=d['ports']
    K=set(d['clique']);C=set(d['cycle'])
    assert len(K)==len(C)==5 and K.isdisjoint(C) and K|C==set(range(13))-{r,a,b}
    ring={z for z in E if set(z)<=C}
    assert len(ring)==5 and all(sum(v in edge for edge in ring)==2 for v in C)
    H=set(combinations(sorted(K),2))|{e(u,v) for u in K for v in C}|ring
    assert all(e(r,u) in E for u in K|C)
    taps={}
    for u,(h,v) in d['second_contacts']:
        assert v in [a,b] and e(u,v) in P[h] and u not in taps
        taps[u]=v
    assert set(taps)==K|C and set(taps.values())=={a,b}
    fixed={e(r,a),e(r,b)} if dual else {e(r,a)}
    assert E==H|fixed|{e(r,u) for u in K|C}|{e(u,v) for u,v in taps.items()}
    assert e(a,b) not in E
    if dual:
        assert d['guard_pages'] in [[0,1],[1,0]]
        assert all(e(r,v) in P[h] for v,h in zip([a,b],d['guard_pages']))
    else:
        assert e(r,a) in P[d['guard_page']]
    assert extend(E,{r:0,a:1,b:2})
    assert not extend(E,{r:0,a:1,b:1})
    assert extend(E,{r:0,a:1,b:0}) is not dual
    print('three distinct port hues' if dual else 'spare port distinct from pinned port',len(E),list(map(len,P)))
    return E,P

def prism(d):
    E,P=graph(d)
    x=d['module'];F,Q=verify(x,True)
    r=x['root'];a,b=x['ports']
    M=[{int(u):v for u,v in D.items()} for D in d['maps']]
    assert len(M)==3 and all(set(D)==set(range(13)) and D[r]==0 and len(set(D.values()))==13 for D in M)
    assert all(set(A.values())&set(B.values())=={0} for A,B in combinations(M,2))
    for h,u in enumerate((a,b)):
        T={e(D[i],D[j]) for D in M for i,j in Q[h]}
        T|={e(A[u],B[u]) for A,B in combinations(M,2)}
        assert P[h]==T
    w=d['word9']
    assert all(len({w[D[v]] for v in (r,a,b)})==3 for D in M)
    print('native shared-root prism',d['n'],len(E),list(map(len,P)))

if __name__=='__main__':
    import sys
    assert len(sys.argv)==4
    for i,s in enumerate(sys.argv[1:]):
        d=json.loads(Path(s).read_text())
        if i<2: verify(d,i==1)
        else: prism(d)
