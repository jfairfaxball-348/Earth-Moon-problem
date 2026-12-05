"""Replay exact-ten marked-capacity claims, aliases and filled geometry."""
import argparse,gzip,itertools as it,json,sys,threading
from pathlib import Path
from pysat.solvers import Solver
D=Path(__file__).resolve().parent
for p in ('2026-12-05-apex-k4-two-fill','2026-12-05-apex-k4-one-two-fill'):sys.path.insert(0,str(D.parent/p))
from layer_solver import run
from native_faces import generate as native
def edge(u,v):return tuple(sorted((u,v)))
def ind(A,S,k):
    if k==0:return True
    while S.bit_count()>=k:
        b=S&-S;S^=b;v=b.bit_length()-1
        if ind(A,S&A[v],k-1):return True
    return False
def structure(g,label):
 n=g['n'];E=set(map(tuple,g['edges']));c=g['ten_certificate'];M=g['markers'];s=g['capacities']
 assert n==32 and len(c)==n and all(0<=x<10 for x in c) and all(c[u]!=c[v] for u,v in E)
 assert sorted(s)==[2,2,3] and set(it.combinations(sorted(M),2))<=E
 U=(1<<n)-1;A=[U^(1<<u) for u in range(n)]
 for u,v in E:A[u]&=~(1<<v);A[v]&=~(1<<u)
 assert not ind(A,U,5) and all(not ind(A,A[v],t) for v,t in zip(M,s))
 if 'removed' in g:
    B=set(map(tuple,g['source_edges']));e=tuple(g['removed']);f=tuple(g['inserted'])
    assert e in B and f not in B and E==(B-{e})|{f}
 return E
def geometry(E,rows,perms,a):
 d=180-len(E)
 if d==0:assert len(rows)==1 and rows[0]['fill'] is None
 else:
    assert d==1;V=list(range(32));U=set(it.combinations(V,2))
    assert perms and all(sorted(p)==V and {edge(p[u],p[v]) for u,v in E}==E for p in perms)
    for row in rows:
        e=tuple(row['fill']);W={e};Q=[e]
        for u,v in Q:
            for p in perms:
                w=edge(p[u],p[v])
                if w not in W:W.add(w);Q.append(w)
        assert W<=U and len(W)==row['orbit_size']
        U-=W
    assert not U
 for j,row in enumerate(rows):
    q=((),() if row['fill'] is None else (tuple(row['fill']),));v=None
    if not a.plain_cnf:
      F,_=native(32,E,q,star=True,lex=True,variant='nativelight')
      with Solver(name='mc',bootstrap_with=F) as S:
        t=threading.Timer(a.case_seconds,S.interrupt);t.daemon=True;t.start()
        try:v=S.solve_limited(expect_interrupt=True)
        finally:t.cancel();S.clear_interrupt()
    if v is not False:
      z,_,_,_=run(32,E,q,a.case_seconds,'g4','seqcounter',star=True,lex=True)
      if z!='UNSAT':raise SystemExit(f'Fill case {j}: {z}; not a certificate')
def main():
 p=argparse.ArgumentParser();p.add_argument('--only');p.add_argument('--plain-cnf',action='store_true')
 p.add_argument('--case-seconds',type=float,default=12);a=p.parse_args()
 h=json.loads(gzip.decompress((D/'seeds.json.gz').read_bytes()));M={}
 for q in h['graphs']:
    k=q['label'];E=structure(q,k);M[k]=E
    if not a.only or a.only==k:
       geometry(E,q['fill_cases'],q['permutations'],a)
       print(k,'verified',len(q['fill_cases']),'geometry cases',flush=True)
 for x in h['aliases']:
    p=x['mapping'];assert sorted(p)==list(range(32))
    assert {edge(p[u],p[v]) for u,v in x['edges']}==M[x['to']]
 F=D/'exchanges.json.gz'
 if F.is_file():
   Q=json.loads(gzip.decompress(F.read_bytes()))
   for q in Q:
       k='X'+str(q['id']);E=structure(q,k)
       if not a.only or a.only==k:
          geometry(E,[{'fill':None,'orbit_size':1}],[],a);print(k,'verified zero-fill geometry',flush=True)
if __name__=='__main__':main()
