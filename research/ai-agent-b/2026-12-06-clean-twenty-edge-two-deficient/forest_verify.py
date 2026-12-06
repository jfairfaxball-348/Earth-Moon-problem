"""Verify the full six-label forest census, exact list scopes and literal palettes."""
import argparse,collections,gzip,itertools as it,json
from pathlib import Path

def components_and_blocks(E):
 N={v:set() for v in range(7,13)}
 for u,v in E:N[u].add(v);N[v].add(u)
 enter={};S=[];B=[];C=[]
 def rec(v,parent,acc):
    enter[v]=len(enter);d=enter[v];acc.add(v)
    for w in sorted(N[v]):
       if w==parent:continue
       if w not in enter:
          e=(v,w);S.append(e);l=rec(w,v,acc);d=min(d,l)
          if l>=enter[v]:
             F=set()
             while True:
                x=S.pop();F.update(x)
                if x==e:break
             B.append(sorted(F))
       elif enter[w]<enter[v]:
          S.append((v,w));d=min(d,enter[w])
    return d
 for v in N:
    if v in enter:continue
    M=set();rec(v,-1,M);assert not S
    C.append(sorted(M))
    if not N[v]:B.append([v])
 return sorted(C),sorted(B)

def gallai(E,B):
 for W in B:
    D=collections.Counter(u for u,v in E if u in W and v in W)
    D.update(v for u,v in E if u in W and v in W)
    if all(D[u]==len(W)-1 for u in W):continue
    if len(W)%2 and all(D[u]==2 for u in W):continue
    return False
 return True

def verify_forests(Q):
    A=set();E0=list(it.combinations(range(7,13),2))
    for r in Q:
       E=[tuple(z) for z in r['edges']]
       c,b=components_and_blocks(E)
       assert c==sorted(r['components']) and b==sorted(r['blocks']) and gallai(E,b)
       O={tuple(sorted(tuple(sorted((P[u-7],P[v-7]))) for u,v in E)) for P in it.permutations(range(7,13))}
       assert not O&A;A.update(O)
    assert len(A)==3767
    for m in range(6,16):
       for E in it.combinations(E0,m):
          if E not in A:assert not gallai(E,components_and_blocks(E)[1])
    return len(A)

