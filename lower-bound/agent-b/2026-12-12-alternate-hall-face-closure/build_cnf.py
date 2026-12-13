#!/usr/bin/env python3
"""Deterministic standard-library CNF for the necessary triangular-face conditions."""
from argparse import ArgumentParser
from collections import defaultdict
from itertools import combinations, product
import json
from pathlib import Path

BASE=Path(__file__).parent

def build(d):
    n=d['n'];V=tuple(range(n));F={tuple(e)for e in d['edges']}
    E=sorted(F);X={e:i+1 for i,e in enumerate(E)}
    adj={u:set()for u in V}
    for u,v in E:adj[u].add(v);adj[v].add(u)
    cap=3*n-6;delta=2*cap-len(F)
    assert n>=5 and delta in (0,1)
    C=[];top=len(E)
    def var():
        nonlocal top
        top+=1;return top
    def atmost(lits,k):
        L=list(lits)
        if k<0:C.append([]);return
        if k>=len(L):return
        if k==0:C.extend([[-a]for a in L]);return
        if k<=2 and len(L)<=45:
            C.extend([-a for a in q]for q in combinations(L,k+1));return
        # Forward threshold variables: R[j] is forced if the processed
        # prefix has at least j+1 true entries. An actual prefix count
        # always satisfies all implications, so no valid assignment is lost.
        prev=[]
        for a in L:
            R=[var()for _ in range(min(k+1,len(prev)+1))]
            C.append([-a,R[0]])
            C.extend([-p,R[j]]for j,p in enumerate(prev))
            C.extend([-a,-prev[j-1],R[j]]for j in range(1,len(R)))
            prev=R
        C.append([-prev[k]])
    def atleast(lits,k):
        L=list(lits)
        if k<=0:return
        if k>len(L):C.append([]);return
        if k<=3:
            for q in combinations(range(len(L)),k-1):
                C.append([a for i,a in enumerate(L)if i not in q])
            return
        atmost((-a for a in L),len(L)-k)
    def exact(L,k):
        L=list(L);atmost(L,k);atleast(L,k)
    # Page 0 can be taken to have the maximum number of edges.
    exact(X.values(),cap)
    quad={}
    if delta:
        for e in E:
            quad[e]=var();C.append([-quad[e],-X[e]])
        exact(quad.values(),4)
        for u in V:
            L=[quad[e]for e in E if u in e]
            atmost(L,2)
            C.extend([-a]+[b for b in L if b!=a]for a in L)
    faces=defaultdict(list)
    for Q in combinations(V,3):
        T=list(combinations(Q,2))
        if not all(e in F for e in T):continue
        for h in (0,1):
            a=var()
            for e in T:
                C.append([-a,X[e]*(1 if h==0 else -1)])
                faces[e].append(a)
    for e in E:exact(faces[e]+([quad[e]]if delta else []),2)
    for u in V:
        L=[X[e]for e in E if u in e]
        atleast(L,3);atleast([-a for a in L],3-delta)
    def cliques(k):
        def go(U,S):
            if not k-len(S):yield S;return
            for j,u in enumerate(U):
                if len(U)-j<k-len(S):break
                yield from go([v for v in U[j+1:]if v in adj[u]],S+(u,))
        yield from go(list(V),())
    def forbidden_same(R):
        Q=[X[e]for e in sorted(R)]
        C.extend([Q,[-a for a in Q]])
    for T in cliques(5):forbidden_same(combinations(T,2))
    for P in combinations(V,3):
        R=adj[P[0]]&adj[P[1]]&adj[P[2]]
        for Q in combinations(sorted(R),3):
            if min(P)<min(Q):forbidden_same(tuple(sorted((u,v)))for u,v in product(P,Q))
    # K8 linking. If an edge outside K8 collectively covers its vertices,
    # the opposite layer must connect the ends inside those ten labels.
    # Otherwise contract the real edge in its layer and merge the two
    # disconnected vertices in the opposite layer, drawing literal K9.
    for T in cliques(8):
        U=set(T)
        for a,b in E:
            if a in U or b in U or not U<=(adj[a]|adj[b]):continue
            F0=[e for e in E if set(e)<=U|{a,b}]
            for mask in range(256):
                side={a}|{v for i,v in enumerate(T)if mask>>i&1}
                forbidden_same(e for e in F0 if len(set(e)&side)==1)
    return top,C

def main():
    p=ArgumentParser();p.add_argument('index',type=int);p.add_argument('output',type=Path);a=p.parse_args()
    d=json.loads((BASE/'candidates.json').read_text())[a.index];n,C=build(d)
    with a.output.open('w')as f:
        print('p cnf',n,len(C),file=f)
        for L in C:print(*L,0,file=f)
    print(a.index,n,len(C))
if __name__=='__main__':main()
