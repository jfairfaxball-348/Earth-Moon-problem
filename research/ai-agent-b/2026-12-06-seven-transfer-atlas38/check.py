"""Verify every surviving seven-transfer assignment and all literal obstruction masks."""
import argparse,collections,gzip,itertools,json,math,subprocess
from pathlib import Path
import networkx as nx

def read(p):return json.loads(gzip.decompress(Path(p).read_bytes()))
def bits(m):
    while m:
        w=m&-m;m-=w;yield w.bit_length()-1
def e(u,v):return (u,v) if u<v else (v,u)
def subdivision(W):
    H=collections.defaultdict(set)
    for u,v in W:H[u].add(v);H[v].add(u)
    B={u for u,A in H.items() if len(A)!=2};assert len(B) in (5,6)
    k=4 if len(B)==5 else 3
    assert all(len(H[u])==k for u in B)
    C=set();R=set()
    for u in sorted(B):
        for v in H[u]:
            if e(u,v) in C:continue
            p,q=u,v
            while q not in B:
                t=e(p,q);assert t not in C;C.add(t)
                p,q=q,next(iter(H[q]-{p}))
            t=e(p,q);w=e(u,q)
            assert t not in C and u!=q and w not in R
            C.add(t);R.add(w)
    assert C==W and len(R)==len(B)*k//2
    if len(B)==6:
        G=nx.Graph();G.add_edges_from(R);assert nx.is_bipartite(G)

def main():
    p=argparse.ArgumentParser();p.add_argument('base');p.add_argument('third');p.add_argument('fourth');p.add_argument('fifth');p.add_argument('sixth');p.add_argument('seventh');p.add_argument('screen');a=p.parse_args()
    z=read(a.base)['root'];I=read(a.third);Z=read(a.fourth);J=read(a.fifth);R=read(a.sixth);Q=read(a.seventh)
    assert I['state']==Z['state']==J['state']==R['state']==Q['state']=='complete'
    n=z['n'];P=[set(map(tuple,z[f'edges_part{j}'])) for j in (1,2)];E=sorted(P[0]|P[1]);m=len(E)
    assert n==38 and m==193 and not P[0]&P[1];B=[0 if u in P[0] else 1 for u in E]
    copies=[list(dict.fromkeys(X+Y+V+W+U)) for X,Y,V,W,U in zip(I['obstruction_masks'],Z['new_obstructions'],J['new_obstructions'],R['new_obstructions'],Q['new_obstructions'],strict=True)]
    for j,ob in enumerate(copies):
        for W in ob:
            assert type(W)==int and 0<W<1<<m
            K=list(bits(W));assert any(B[i]!=j for i in K)
            subdivision({E[i] for i in K})
    data=f'{m} 7\n'+' '.join(map(str,B))+'\n'+' '.join(str(len(X)) for X in copies)+'\n'
    for C in copies:
        for z in C:data+=' '.join(map(str,[z.bit_count(),*bits(z)]))+'\n'
    r=subprocess.run([a.screen],input=data,text=True,check=True,capture_output=True)
    X=sorted(tuple(map(int,w.split())) for w in r.stdout.splitlines());N=math.comb(m,7)
    assert r.stderr.startswith(f'{N} enumerated; {len(X)} unrefuted; ')
    assert X==list(map(tuple,Q['feasible_moves']))==sorted(set(X))
    T={tuple(x) for x in R['feasible_moves']};species=0
    for i,A in enumerate(X):
        if i and i%20000==0:print(i,'planar assignments independently verified',flush=True)
        assert len(A)==7 and list(A)==sorted(set(A)) and 0<=A[0]<A[-1]<m
        S={E[v] for v in A}
        for j in (0,1):
            H=P[j]^S;G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(sorted(H))
            assert nx.check_planarity(G)[0]
        if not any(x in T for x in itertools.combinations(A,6)):species+=1
    assert species==Q['counts'].get('no-feasible-sextuple',0)
    print('all',N,'seven-transfer subsets; feasible',len(X),'without any feasible sextuple',species,'independent explicit cuts',list(map(len,copies)))
if __name__=='__main__':main()
