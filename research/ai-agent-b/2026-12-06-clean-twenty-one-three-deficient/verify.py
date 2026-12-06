"""Replay both three-deficient 21-edge tail profiles."""
import argparse,collections,json
from pathlib import Path
from forest_verify import verify_forests
from list_census import scope
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);a=p.parse_args()
 base=Path(__file__).parent;F=json.loads((base/'forests.json').read_text())['rows']
 assert len(F)==19 and verify_forests(F)==563
 A=[]
 for m,d in ((59,(1,1,1)),(60,(1,1,2))):
    D=collections.Counter()
    for i,W in enumerate(F):
       S=collections.Counter();R={};assert scope(W,i,21,m,float('inf'),S,R,d)
       assert not R;D.update(S)
    print(m,d,D,'no surviving critical factors',flush=True)
    A.append(dict(factor_edges=m,deficits=d,counts=D))
 a.out.write_text(json.dumps(A,indent=2)+'\n')
