"""Standalone replay for the original identification lead I0, not the apex K4 lead."""
import argparse,gzip,hashlib,itertools as it,json,math,sys,threading,time
from pathlib import Path
import networkx as nx
from pysat.solvers import Solver
HERE=Path(__file__).resolve().parent
for folder in ('2026-12-05-apex-k4-two-fill','2026-12-05-apex-k4-three-fill','2026-12-05-apex-k4-one-two-fill'):
    sys.path.insert(0,str(HERE.parent/folder))
from layer_solver import run
from native_faces import generate as native
from burnside_fill_counts import counts
from fill_tuple_orbits import orbits
def main():
 p=argparse.ArgumentParser()
 p.add_argument('--mode',choices=['03','12','both'],default='both')
 p.add_argument('--start',type=int,default=0);p.add_argument('--limit',type=int)
 p.add_argument('--case-seconds',type=float,default=12);p.add_argument('--deck-seconds',type=float,default=240)
 p.add_argument('--plain-cnf',action='store_true');p.add_argument('--orbits-only',action='store_true')
 a=p.parse_args()
 root=HERE.parent/'2026-12-05-identification-leads'/'graphs.json.gz'
 A=json.loads(gzip.decompress(root.read_bytes()))
 h=next(x for x in A if str(x['lead'])=='0')
 n=h['n'];E={tuple(e) for e in h['edges']};c=h['ten_certificate'];assert n==24 and len(E)==129
 assert len(c)==n and all(c[u]!=c[v] for u,v in E) and all(0<=k<10 for k in c)
 Q=orbits(h,time.monotonic()+a.deck_seconds);G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(E)
 B=counts(G);U=n*(n-1)//2
 assert len(Q['pairs']['03'])==B['three_blue']
 assert len(Q['pairs']['12'])==B['one_red_two_blue']
 assert sum(row['weight'] for row in Q['pairs']['03'])==math.comb(U,3)
 assert sum(row['weight'] for row in Q['pairs']['12'])==U*math.comb(U,2)-len(E)*(U-1)
 print('Checked fill rosters:',{m:len(W) for m,W in Q['pairs'].items()},flush=True)
 print('Pairs SHA256:',hashlib.sha256(json.dumps(Q['pairs'],sort_keys=True,separators=(',',':')).encode()).hexdigest(),flush=True)
 if a.orbits_only:return
 for m,records in Q['pairs'].items():
    if a.mode not in ('both',m):continue
    z=min(len(records),a.start+a.limit) if a.limit is not None else len(records);assert 0<=a.start<=z
    for j in range(a.start,z):
        row=records[j];pin=tuple(tuple(tuple(e) for e in L) for L in row['fills'])
        assert tuple(map(len,pin))==tuple(map(int,m)) and not set(pin[0])&set(pin[1])&E
        sat=None
        if not a.plain_cnf:
            F,X=native(n,E,pin,star=True,lex=True,variant='nativelight')
            with Solver(name='mc',bootstrap_with=F) as S:
                t=threading.Timer(a.case_seconds,S.interrupt);t.daemon=True;t.start()
                try:sat=S.solve_limited(expect_interrupt=True)
                finally:t.cancel();S.clear_interrupt()
        if sat is not False:
            status,_,_,_=run(n,E,pin,a.case_seconds,'g4','seqcounter',star=True,lex=True)
            if status!='UNSAT':raise SystemExit(f'{m}:{j}: {status}, not a certificate')
        if (j-a.start+1)%100==0:print(m,j-a.start+1,z-a.start,flush=True)
    print(f'{m}: verified {z-a.start} of {len(records)} fill representatives',flush=True)
    if a.start==0 and z==len(records):print(f'{m}: entire page-completion mode excluded',flush=True)
if __name__=='__main__':main()
