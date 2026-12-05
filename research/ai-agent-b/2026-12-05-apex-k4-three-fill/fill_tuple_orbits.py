"""Tuple-fill orbits by canonical augmentation of a true-twin quotient."""
import argparse,functools,itertools as it,json,math,time
from pathlib import Path
import networkx as nx
def collapse(G):
    classes={}
    for u in sorted(G):classes.setdefault(frozenset([u,*G[u]]),[]).append(u)
    B=list(classes.values());D={u:i for i,L in enumerate(B) for u in L}
    Q=nx.Graph();Q.add_nodes_from(range(len(B)));Q.add_edges_from((D[u],D[v]) for u,v in G.edges if D[u]!=D[v])
    # A pair of equal closed neighbourhoods are adjacent and
    # have identical neighbours outside their class.
    return Q,B


def dump(f,x):Path(f).write_text(json.dumps(x,indent=2)+'\n')



def ce(a,b):return tuple(sorted((a,b)))
def orbits(h,limit):
    E=set(map(tuple,h['edges']));n=h['n'];G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(E)
    Q,B=collapse(G);A=list(range(len(B)));W=list(map(len,B))
    nx.set_node_attributes(Q,dict(enumerate(W)),"size")
    A0=[tuple(m[i] for i in A) for m in nx.algorithms.isomorphism.GraphMatcher(Q,Q,node_match=lambda a,b:a["size"]==b["size"]).isomorphisms_iter()]
    M=n*(n-1)//2
    @functools.lru_cache(maxsize=120000)
    def canon_intr(p):
        z=None
        for perm in it.product(*(it.permutations(L) for L in p)):
            R=perm[0]+perm[1]
            for order in it.product((0,1),repeat=len(R)):
                C={};D=[0]*len(W);S=[]
                for (x,y),i in zip(R,order):
                    if i:x,y=y,x
                    for v in (x,y):
                        if v not in C:
                            b=v[0];C[v]=(b,D[b]);D[b]+=1
                    S.append(ce(C[x],C[y]))
                ell=len(perm[0]);key=(tuple(sorted(S[:ell])),tuple(sorted(S[ell:])))
                if z is None or key<z:z=key
        return z
    def trans(p,P):
        return tuple(tuple(ce((P[a[0]],a[1]),(P[b[0]],b[1])) for a,b in U) for U in p)
    def canon(p):
        S=canon_intr(p)
        return min(S,*(canon_intr(trans(S,P)) for P in A0))
    def weight(S):
        U=[set() for w in W]
        obs0=[set(x) for x in S]
        for L in S:
            for a,b in L:U[a[0]].add(a[1]);U[b[0]].add(b[1])
        k=math.prod(math.perm(w,len(V)) for w,V in zip(W,U))
        actual=0;nonempty=[(i,sorted(V)) for i,V in enumerate(U) if len(V)>1]
        for r in it.product(*(it.permutations(V) for _,V in nonempty)):
            C={(i,j):(i,p) for (i,V),Z in zip(nonempty,r) for j,p in zip(V,Z)}
            new=[{ce(C.get(a,a),C.get(b,b)) for a,b in L} for L in S]
            if new==obs0:actual+=1
        assert actual and k%actual==0
        quotient=len({canon_intr(trans(S,P)) for P in A0})
        return k//actual*quotient
    def original(x):
        a,b=x
        return (a[0]==b[0] or Q.has_edge(a[0],b[0]))
    def expand(A1,k):
        D=set()
        for row in A1:
            if time.monotonic()>limit:raise TimeoutError
            N=[0]*len(W)
            for U in row:
                for a,b in U:
                    for x in (a,b):N[x[0]]=max(N[x[0]],x[1]+1)
            V=[(i,j) for i,z in enumerate(W) for j in range(min(z,N[i]+2))]
            for b in it.combinations(V,2):
                if b in row[k] or (b in row[1-k] and original(b)):continue
                # If it uses exactly one unused vertex in a bank, take the first.
                if any(x[1]>N[x[0]] and (x[0],N[x[0]]) not in b for x in b):continue
                D.add(canon((row[0]+(b,),row[1]) if k==0 else (row[0],row[1]+(b,))))
        return D
    d=6*n-12-len(E);assert d in (2,3)
    result={};cur={((),())}
    for lens in ([(0,3),(1,2)] if d==3 else [(0,2),(1,1)]):
        S=cur
        for k,count in enumerate(lens):
            for _ in range(count):S=expand(S,k)
        expected=(math.comb(M,lens[1]) if lens[0]==0 else M*math.comb(M,lens[1])-len(E)*math.comb(M-1,lens[1]-1))
        if d==2 and lens==(1,1):
            # These are ordered here, before the final page-swap quotient.
            pass
        out=[]
        for p in sorted(S):
            f=[tuple(sorted(ce(B[a[0]][a[1]],B[b[0]][b[1]]) for a,b in U)) for U in p]
            out.append({'fills':f,'weight':weight(p)})
        assert sum(x['weight'] for x in out)==expected,(lens,sum(x['weight'] for x in out),expected)
        result[''.join(map(str,lens))]=out
        print('mode',lens,'orbits',len(out),'labelled choices',expected,flush=True)
    return {'d':d,'n':n,'bank_sizes':W,'pairs':result,'q_automorphisms':len(A0)}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('input');p.add_argument('--out',required=True);p.add_argument('--seconds',type=float,default=190);a=p.parse_args()
 h=json.load(open(a.input));z=orbits(h,time.monotonic()+a.seconds);dump(a.out,z)
