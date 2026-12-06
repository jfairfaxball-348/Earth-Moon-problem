"""Check the four two-deficient 21-edge clean tail profiles."""
import argparse,collections,gzip,json
from pathlib import Path
from forest_verify import verify_forests
from list_census import scope
from lifts import census
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);a=p.parse_args()
 base=Path(__file__).parent;F=json.loads((base/'forests.json').read_text())['rows']
 assert len(F)==23 and verify_forests(F)==3767
 with gzip.open(base/'evidence.json.gz','rt') as f:D=json.load(f)
 R=[]
 for m,d1,d2,want,wrep,wpal in ((58,1,1,0,0,0),(59,1,2,0,0,0),(60,1,3,646,11,141),(60,2,2,546,9,126)):
    C=[];T=collections.Counter()
    for i,z in enumerate(F):
       W={};assert scope(z,i,float('inf'),T,W,21,m,d1,d2)
       C.extend(q['edges'] for q in W.values())
    Z=D[f'{m}/{d1}/{d2}'];A=Z['representatives'];P=Z['maps']
    assert len(C)==len(P)==want and len(A)==wrep and set(i for i,_ in P)==set(range(wrep))
    for E,(i,X) in zip(C,P):
       assert sorted(X)==list(range(15))
       assert sorted(tuple(sorted((X[u],X[v]))) for u,v in E)==list(map(tuple,A[i]['edges']))
    V=census((i,set(map(tuple,z['edges']))) for i,z in enumerate(A))
    B=Z['colourings'];assert len(B)==len(V['remaining'])==wpal
    for y,c in zip(V['remaining'],B):
       assert len(c)==y['n'] and all(type(u)==int and 0<=u<9 for u in c)
       assert all(c[u]!=c[v] for u,v in y['edges'])
    print(m,d1,d2,len(C),len(A),T,V['counts'],len(B),flush=True)
    R.append(dict(m=m,counts=V['counts'],proper_nine=len(B)))
 a.out.write_text(json.dumps(R,indent=2)+'\n')
