"""Replay the three-blue-fill mode only, or a range of its checked cases."""
import argparse,json,gzip,sys,time
from pathlib import Path
base=Path(__file__).resolve().parent
sys.path.insert(0,str(base.parent/'2026-12-05-apex-k4-two-fill'))
from layer_solver import run
from burnside_fill_counts import counts
from fill_tuple_orbits import orbits
import networkx as nx
def main():
 p=argparse.ArgumentParser();p.add_argument('deck');p.add_argument('--start',type=int,default=0)
 p.add_argument('--limit',type=int);p.add_argument('--case-seconds',type=float,default=8);a=p.parse_args()
 c=base.parent/'2026-12-05-apex-k4'/'frontier.json.gz'
 h=next(x for x in json.loads(gzip.decompress(c.read_bytes())) if x['id']=='prior-0');n=h['n'];E={tuple(e) for e in h['edges']}
 D=json.load(open(a.deck));assert D['n']==n and D['d']==3
 generated=orbits(h,time.monotonic()+180)
 assert json.dumps(generated['pairs'],sort_keys=True)==json.dumps(D['pairs'],sort_keys=True)
 W=nx.Graph();W.add_nodes_from(range(n));W.add_edges_from(E);q=counts(W)
 P=D['pairs']['03'];assert len(P)==q['three_blue']==3130
 assert sum(x['weight'] for x in P)==3466100
 assert len(D['pairs']['12'])==q['one_red_two_blue']==8725
 assert sum(x['weight'] for x in D['pairs']['12'])==10438725
 m=len(P) if a.limit is None else min(len(P),a.start+a.limit)
 for j in range(a.start,m):
    x=P[j];Z=tuple(tuple(map(tuple,U)) for U in x['fills']);assert [len(U) for U in Z]==[0,3]
    r,_,_,_=run(n,E,Z,a.case_seconds,'g4','seqcounter',star=True,lex=True)
    if r!='UNSAT':raise SystemExit(f'03 case {j} {r}; no exclusion follows')
    if (j-a.start+1)%100==0:print('checked',j-a.start+1,'of',m-a.start,flush=True)
 print(f'VERIFIED ONLY {m-a.start} cases of the three-blue-fill mode')
if __name__=='__main__':main()
