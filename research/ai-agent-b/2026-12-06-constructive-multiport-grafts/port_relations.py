"""Project proper nine-colourings onto a literal ordered interface."""
import argparse,itertools,json
from pathlib import Path
from pysat.solvers import Solver

def relation(n,E,P,cap=2000):
    k=9;X=lambda v,c:k*v+c+1;F=[]
    for v in range(n):
        L=[X(v,c) for c in range(k)];F.append(L)
        F.extend([-x,-y] for x,y in itertools.combinations(L,2))
    F.extend([-X(u,c),-X(v,c)] for u,v in sorted(E) for c in range(k))
    for i,v in enumerate(P):
        for c in range(1,k):
            F.append([-X(v,c),*[X(w,c-1) for w in P[:i]]])
    results={}
    with Solver(name='cadical195',bootstrap_with=F) as S:
        while len(results)<cap:
            S.conf_budget(15000);b=S.solve_limited()
            if b is None:return results,False
            if not b:return results,True
            W=set(S.get_model())
            c=tuple(next(i for i in range(k) if X(v,i) in W) for v in range(n))
            assert all(c[u]!=c[v] for u,v in E)
            q=tuple(c[v] for v in P);assert q not in results
            results[q]=c;S.add_clause([-X(v,c[v]) for v in P])
    return results,False

def all_partitions(k,forbidden):
    def gen(a,m):
        i=len(a)
        if i==k:yield a;return
        for z in range(m+1):
            if all(z!=a[j] or (j,i) not in forbidden for j in range(i)):
                yield from gen((*a,z),max(m,z+1))
    return tuple(gen((),0))

def main():
    p=argparse.ArgumentParser();p.add_argument('left');p.add_argument('right');p.add_argument('--left-ports',required=True);p.add_argument('--right-ports',required=True)
    p.add_argument('--out',required=True,type=Path);a=p.parse_args()
    def data(path,ports):
        z=json.loads(Path(path).read_text());n=z['n'];P=tuple(map(int,ports.split(',')))
        E={tuple(e) for j in (1,2) for e in z[f'edges_part{j}']}
        U={(i,j) for i,j in itertools.combinations(range(len(P)),2) if tuple(sorted((P[i],P[j]))) in E}
        return relation(n,E,P),len(all_partitions(len(P),U))
    (A,d),a0=data(a.left,a.left_ports);(B,e),b0=data(a.right,a.right_ports)
    z=dict(left_exact=d,right_exact=e,left_patterns=len(A),right_patterns=len(B),left_direct=a0,right_direct=b0,
           common=sorted(A.keys()&B.keys()))
    if z['common']:
        v=z['common'][0];z.update(left_colouring=A[v],right_colouring=B[v])
    a.out.write_text(json.dumps(z));print({k:v if k!='common' else len(v) for k,v in z.items() if 'colouring' not in k},flush=True)
if __name__=='__main__':main()
