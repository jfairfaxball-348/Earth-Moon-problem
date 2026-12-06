"""Verify the remaining three-deficient 20-edge clean tail."""
import argparse,collections,gzip,json
from pathlib import Path
from forest_verify import verify_forests
from list_census import scope
from lifts import census
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);a=p.parse_args()
 base=Path(__file__).parent;F=json.loads((base/'forests.json').read_text())['rows']
 assert len(F)==19 and verify_forests(F)==563
 with gzip.open(base/'evidence.json.gz','rt') as f:Z=json.load(f)
 C=[];T=collections.Counter()
 for i,z in enumerate(F):
   W={};assert scope(z,i,20,60,float('inf'),T,W)
   C.extend(q['edges'] for q in W.values())
 A=Z['representatives'];P=Z['maps']
 assert len(C)==len(P)==30 and len(A)==2 and set(i for i,_ in P)=={0,1}
 for E,(i,X) in zip(C,P):
   assert sorted(X)==list(range(15))
   assert sorted(tuple(sorted((X[u],X[v]))) for u,v in E)==list(map(tuple,A[i]['edges']))
 V=census((i,set(map(tuple,z['edges']))) for i,z in enumerate(A))
 B=Z['colourings'];assert len(B)==len(V['remaining'])==30
 for y,c in zip(V['remaining'],B):
   assert len(c)==y['n'] and all(type(u)==int and 0<=u<9 for u in c)
   assert all(c[u]!=c[v] for u,v in y['edges'])
 print(len(C),len(A),T,V['counts'],len(B),flush=True)
 a.out.write_text(json.dumps(dict(census=T,covers=V['counts'],checked=len(B)),indent=2)+'\n')
