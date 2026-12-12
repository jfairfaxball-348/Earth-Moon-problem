"""Replay actual cross comparisons, the cited Ore rank construction, and exact projections."""
import json
from pathlib import Path
from itertools import combinations,product
from rotation_replay import verify_pages,edge
K=lambda U:set(combinations(sorted(U),2))
def circle(L):return {edge(L[i],L[(i+1)%len(L)])for i in range(len(L))}
def join(U,V):return {edge(u,v)for u,v in product(U,V)}
D=json.loads(Path(__file__).with_name('graphs.json').read_text())
def rank8(d):
    X=set().union(*(set(map(tuple,R))for R in d['base']));old=set(range(10))
    all_edges=set(map(tuple,d["edges"]))|{tuple(s["removed"])for s in d["steps"]}
    assert X==K(range(5))|circle(list(range(5,10)))|join(range(5),range(5,10))
    for step in d['steps']:
        u,v=edge(*step['removed']);M=dict(step['map']);p=step['patch'];U=set(p['body'])
        assert set(M)==U and set(M.values())==set(range(len(old),len(old)+len(U))) and (u,v) in X
        F=set().union(*(set(map(tuple,R))for R in p['pages']))
        if 'clique' in p:
            L,J0=p['clique'],p['rim'];assert len(L)==4 and len(J0)==5 and set(L+J0)==U
            assert F==K(L)|circle(J0)|join(L,J0)
        else:assert len(U)==7 and F==K(U)
        C,S=map(set,p['spokes']);assert C|S==U and not C&S
        W={edge(i,j)for i,j in all_edges if set((i,j))&set(M.values()) and set((i,j))<={u,v}|set(M.values())}
        ext={edge(u,M[r])for r in C}|{edge(v,M[r])for r in S}
        alt={edge(v,M[r])for r in C}|{edge(u,M[r])for r in S}
        local={edge(M[i],M[j])for i,j in F}
        assert W==local|ext or W==local|alt
        X.remove((u,v));X|=W;old|=set(M.values())
    assert len(old)==d['n'] and X==set.union(*verify_pages(d))
    return X
for d in D:
    P=verify_pages(d);F=P[0]|P[1];cap=d['cap'];C=set.union(*verify_pages(cap));a,b=cap['anchors'];x,y=cap['output']
    assert (a,b,x,y)==(10,11,7,1)
    # Literal source cap: if a is absent from the body then b must
    # appear. At 5 or 9 that would make b a rim singleton; the other
    # four rim labels, a path using two colours, would make 6=8,
    # contradicting the real chord.
    assert C&K(range(10))==K(range(5))|circle(list(range(5,10)))|join(range(5),range(5,10))|{(6,8)}
    assert {u for u in range(10)if (u,a)not in C}=={x}
    assert {u for u in range(10)if (u,b)not in C}=={1,5,9} and (a,b)in C
    cone=d['cone_source'];v=cone['apex'];B=rank8(cone['base'])
    assert set.union(*verify_pages(cone))==B|{(u,v)for u in range(v)}
    M={int(i):j for i,j in d['assignment'].items()}
    assert set(M)==set(range(v)) and set(M.values())==set(range(12,d['n']))
    Q=[set(map(tuple,W))for W in d['apex_split_pages']]
    assert Q[0]|Q[1]==B|{(u,v)for u in range(v)} and not Q[0]&Q[1]
    old=[set(map(tuple,W))for W in d['old_cap_pages']]
    assert old[0]|old[1]==C and not old[0]&old[1]
    A=[];new=[set(),set()]
    for h,q in enumerate((a,b)):
      J=M|{v:q};A.append({edge(J[i],J[j])for i,j in Q[h]})
    X=set(map(tuple,d['extra']));assert F==C|A[0]|A[1]|X
    L=list(map(tuple,d['marked']));U=[q[1]for q in L[2:]]
    # The literal cap rule is X_a or Y_b. If Y_b holds, the actual
    # comparison edges make all watched b-copies impossible.
    assert L==[(x,a),(y,b)]+[(b,u)for u in U] and X=={(y,u)for u in U}
    assert all((b,u)not in F for u in U)
    expected={(c,e,*w)for c,e in ((1,0),(0,1),(1,1))
      for w in product((0,1),repeat=len(U))
      if (not e or not any(w)) and all(not (w[i]and w[j]and edge(U[i],U[j])in F)for i,j in combinations(range(len(U)),2))}
    assert {tuple(f)for f,w in d['modes']}==expected
    for t,w in d['modes']:
       assert len(w)==d['n'] and all(0<=c<9 for c in w) and all(w[u]!=w[v]for u,v in F)
       assert tuple(int(w[u]==w[v])for u,v in L)==tuple(t)
    print('mixed native',d['n'],len(F),'actual comparisons',len(X),'exact projected modes',len(expected))
