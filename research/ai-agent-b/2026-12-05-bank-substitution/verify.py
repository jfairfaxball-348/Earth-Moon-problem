"""Check the finite bank-substitution obstructions from independent constraints."""
import argparse,gzip,itertools,json
from collections import defaultdict
from pathlib import Path
from boolean_solver import Solver

def edge(a,b):return (a,b) if a<b else (b,a)
def enumeration(n,E):
    N=[set() for _ in range(n)]
    for u,v in E:N[u].add(v);N[v].add(u)
    def grow(P,A,k):
        if not k:yield tuple(P);return
        while len(A)>=k:
            u=min(A);A.remove(u)
            yield from grow(P+[u],A&N[u],k-1)
    return N,grow
def lower(G,ms):
    n=G['n'];E={tuple(e) for e in G['edges']};C=G['ten_certificate']
    assert len(C)==n and all(0<=v<10 for v in C) and all(C[u]!=C[v] for u,v in E)
    N,cliques=enumeration(n,E);q=[]
    for k in range(9,0,-1):
        p=next(cliques([],set(range(n)),k),None)
        if p is not None:q=p;break
    with Solver(9*n,ms,[]) as S:
       for i in range(n):
          P=list(range(9*i+1,9*i+10));S.clause(P);S.bound(P,1)
       for a,b in E:
          for k in range(1,10):S.clause([-9*a-k,-9*b-k])
       for j,u in enumerate(q,1):S.clause([9*u+j])
       return S.solve()[0]
def face_model(h,ms):
    n=h['n'];E={tuple(e) for e in h['edges']};q={e:i+1 for i,e in enumerate(sorted(E))};D=6*n-12-len(E)
    N,cliques=enumeration(n,E)
    T=list(cliques([],set(range(n)),3));slot={t:len(E)+2*i+1 for i,t in enumerate(T)}
    F=[list(itertools.combinations(t,2)) for t in T];hits=defaultdict(list)
    for t,L in zip(T,F):
       for e in L:hits[e].append(slot[t])
    with Solver(len(E)+2*len(T),ms,[]) as S:
       plus=S.pool.id
       Q=[]
       for k,s in enumerate((1,-1)):
         for t,L in zip(T,F):
            v=slot[t]+k
            for e in L:S.clause([-v,s*q[e]])
         for e,L in hits.items():S.bound([x+k for x in L],2)
         S.bound([s*x for x in q.values()],3*n-6)
         S.weight_max([s*x for x in q.values()]+[-(slot[t]+k) for t in T],[2]*len(E)+[1]*len(T),4*n-8+len(T))
         for a in range(n):
            I=[s*q[edge(a,b)] for b in N[a]]
            for j in (1,2,3):
               z=plus()
               # z records failure of minimum degree j.
               S.weight_max(I+[z],[1]*len(I)+[len(I)+1],len(I)+j)
               S.weight_max([-x for x in I]+[-z],[1]*len(I)+[len(I)+4],2*len(I)+4-j)
               Q.append(z)
         for L in cliques([],set(range(n)),4):
             S.clause([-(slot[t]+k) for t in itertools.combinations(L,3)])
         for L in cliques([],set(range(n)),5):
             S.clause([-s*q[t] for t in itertools.combinations(L,2)])
         for scope in h['scopes']:
             T0=set(scope['vertices']);D0={tuple(e) for e in scope['triangle_free_edges']}
             assert D0<=E and all(set(e)<=T0 for e in D0)
             _,C0=enumeration(n,D0)
             assert next(C0([],T0.copy(),3),None) is None
             S.bound([s*q[e] for e in E if set(e)<=T0],3*len(T0)-6)
             S.bound([s*q[e] for e in D0],2*len(T0)-4)
       S.bound(Q,2*D)
       # Independent simple symmetry rule: fix red to contain
       # at least half of the original edges.
       S.bound([-x for x in q.values()],len(E)//2)
       return S.solve()[0]

def main():
 p=argparse.ArgumentParser();p.add_argument('evidence');p.add_argument('--ms',type=int,default=24000);a=p.parse_args()
 h=json.loads(gzip.decompress(Path(a.evidence).read_bytes()));R=h['representatives']
 for i,u in enumerate(R):
     k=lower(u,a.ms);p=face_model(u,a.ms)
     if k!='UNSAT' or p!='UNSAT':raise SystemExit(f'case {i}: nine-colour {k}; two-page face model {p}')
 for x in h['aliases']:
     r=R[x['representative']];A=x['mapping'];E={tuple(e) for e in x['edges']}
     assert set(A)==set(range(r['n'])) and len(A)==r['n']
     assert {edge(A[u],A[v]) for u,v in E}=={tuple(e) for e in r['edges']}
 print(f'VERIFIED: {len(R)} exact-ten nonbiplanar graphs and {len(h["aliases"])} explicit isomorphisms')
if __name__=='__main__':main()
