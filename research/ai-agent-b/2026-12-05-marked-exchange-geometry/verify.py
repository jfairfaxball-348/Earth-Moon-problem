"""Portable exact-capacity and fixed-fill replay for the completed catalogued graphs."""
import argparse,gzip,itertools as it,json,sys,threading
from pathlib import Path
from pysat.solvers import Solver
HOME=Path(__file__).resolve().parent
for p in ('2026-12-05-apex-k4-two-fill','2026-12-05-apex-k4-one-two-fill'):
 sys.path.insert(0,str(HOME.parent/p))
from layer_solver import run
from native_faces import generate as native
def edge(u,v):return tuple(sorted((u,v)))
def independent(A,S,k):
 if k==0:return True
 while S.bit_count()>=k:
    t=S&-S;S^=t;v=t.bit_length()-1
    if independent(A,S&A[v],k-1):return True
 return False
def check_colour(W):
 n=W['n'];E=set(map(tuple,W['edges']));q=W['alpha_upper'];M=W['markers'];C=W['capacities'];c=W['ten_certificate']
 assert n>9*q-sum(q-x for x in C)
 assert set(it.combinations(sorted(M),2))<=E
 assert len(c)==n and all(0<=x<10 for x in c) and all(c[u]!=c[v] for u,v in E)
 S=(1<<n)-1;B=[S^(1<<v) for v in range(n)]
 for u,v in E:B[u]&=~(1<<v);B[v]&=~(1<<u)
 assert not independent(B,S,q+1)
 assert all(not independent(B,B[v],k) for v,k in zip(M,C))
 if W.get('source_edges') is not None:
    P=set(map(tuple,W['source_edges']));x=W['removed'];y=W['inserted']
    if y is not None and isinstance(x[0],int):x=[x];y=[y]
    X=set(map(tuple,x));Y=set(map(tuple,y)) if y is not None else set()
    assert X<=P and not Y&P and E==(P-X)|Y
 return n,E
def orbit_rows(n,E,W):
 d=6*n-12-len(E);R=W['cases']
 if d==0:
    assert len(R)==1 and R[0]['fill'] is None
    return R
 assert d==1
 A=W['permutations'];V=list(range(n));P=set(it.combinations(V,2))
 assert A and all(sorted(p)==V and {edge(p[u],p[v]) for u,v in E}==E for p in A)
 for r in R:
    e=tuple(r['fill']);X={e};Y=[e]
    for u,v in Y:
       for p in A:
         z=edge(p[u],p[v])
         if z not in X:X.add(z);Y.append(z)
    assert X<=P and len(X)==r['orbit_size']
    P-=X
 assert not P
 return R
def verify(args,n,E,C):
 for j,x in enumerate(C):
    f=((),() if x['fill'] is None else (tuple(x['fill']),));q=None
    if not args.plain_cnf:
       P,_=native(n,E,f,star=True,lex=True,variant='nativelight')
       with Solver(name='mc',bootstrap_with=P) as S:
          t=threading.Timer(args.case_seconds,S.interrupt);t.daemon=True;t.start()
          try:q=S.solve_limited(expect_interrupt=True)
          finally:t.cancel();S.clear_interrupt()
    if q is not False:
       st,_,_,_=run(n,E,f,args.case_seconds,'g4','seqcounter',star=True,lex=True)
       if st!='UNSAT':raise SystemExit(f'Case {j}: {st}, not a proof')
def main():
 p=argparse.ArgumentParser();p.add_argument('--only');p.add_argument('--case-seconds',type=float,default=12)
 p.add_argument('--plain-cnf',action='store_true');p.add_argument('--orbits-only',action='store_true');a=p.parse_args()
 T=0
 for k in sorted(HOME.glob('part-*.json.gz')):
    for g in json.loads(gzip.decompress(k.read_bytes())):
       if a.only and g['id']!=a.only:continue
       n,E=check_colour(g);R=orbit_rows(n,E,g)
       if not a.orbits_only:verify(a,n,E,R)
       print(g['id'],len(R),'geometry scopes checked' if not a.orbits_only else 'geometry scopes covered',flush=True);T+=1
 assert T,"No matching graph records"
 print(T,'graph records checked',flush=True)
if __name__=='__main__':main()
