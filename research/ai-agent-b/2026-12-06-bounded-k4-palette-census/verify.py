"""Complete finite palette/density screen for the six K4 threads."""
from collections import Counter
from itertools import combinations_with_replacement,product
import argparse,gzip,json
from pathlib import Path
from palette_core import K,controls,data,literal,path_int
from profile_core import chamber
from words import words

def census():
 w=list(combinations_with_replacement(range(1,8),4));w.sort(key=lambda x:(-sum(x),x))
 S=Counter();P=[]
 for W in w:
    T=Counter()
    assert chamber(W,T,float('inf'),lambda a,b:P.append([a,[r[0] for r in b],[r[1:] for r in b]]))
    S.update(T)
 assert len(w)==210
 return S,P

def literal_front(Q):
 S=Counter();seen=set();H={}
 for i,(W,V,_) in enumerate(Q):
    B=[words(W[u],W[v],*R) for R,(u,v) in zip(V,K)]
    for (u,v),R,X in zip(K,V,B):
        assert X and all(path_int((W[u],*z[0],W[v]),9)==tuple(R) for z in X)
    for W0 in product(*B):
        S['literal_products']+=1
        X=tuple(y[0] for y in W0)
        if not controls(data(W,X)):S['failed_density_or_cycle']+=1;continue
        n,E,w,q=literal(W,X,True);F=frozenset(E)
        if F in seen:S['literal_alias']+=1;continue
        seen.add(F);H[F]=dict(n=n,weights=W,threads=X)
        S['literal_to_audit']+=1
 return S,H

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);a=p.parse_args()
 d=Path(__file__).parent
 with gzip.open(d/'profiles.json.gz','rt') as f:Z=json.load(f)
 S,V=census()
 assert json.loads(json.dumps(V))==Z and len(Z)==77
 print(S,flush=True)
 T,E=literal_front(Z);print(T,flush=True)
 a.out.write_text(json.dumps(dict(counts=S,literal_counts=T,possible=[dict(**z,edges=sorted(e)) for e,z in E.items()]),indent=2)+'\n')
