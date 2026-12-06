"""Check C5-bank substitutions and every budget-fitting variant in the portfolio."""
import argparse,collections,gzip,itertools as I,json
from pathlib import Path
from replacement import build,edge,cl
from palette_core import data,master,path_int,literal
def bad_geometry(q):
 E=set(map(tuple,q['edges']));D=q['obstruction']
 if q['state']=='triangle-free-density':
    F=set(map(tuple,D['edges']));U={u for e in F for u in e}
    assert F<=E and len(F)>4*len(U)-8 and not any(cl(T)<=F for T in I.combinations(sorted(U),3))
 elif q['state']=='K9-linking':
    a=D['a'];Y=set(D['Y']);C={int(x) for x in D['merged_cliques']}
    assert len(Y)==8 and a not in Y and cl(Y)<=E
    assert C and C=={v for v in Y if edge(a,v) not in E}
    for x,W in D['merged_cliques'].items():
       x=int(x);W=set(W)
       assert len(W)==8 and not W&(Y|{a}) and cl(W)<=E
       assert all(edge(a,v) in E or edge(x,v) in E for v in W)
 else:raise AssertionError(q['state'])
 return E
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('evidence',type=Path);a=p.parse_args()
 with gzip.open(a.evidence,'rt') as f:q=json.load(f)
 parents=q['parents'];closes=q['closures'];F=[bad_geometry(r) for r in closes]
 A={(name,tuple(z)):(i,P) for name,z,i,P in q['aliases']}
 seen=set();S=collections.Counter();assert len(parents)==40
 for name,r in sorted(parents.items()):
    W=tuple(r['weights']);H=tuple(map(tuple,r['threads']))
    if (W,H) in seen:continue
    seen.add((W,H))
    K=tuple(path_int(x,9) for x in data(W,H));assert all(K) and not master(9,W,K)
    n,E,B,Q=literal(W,H,True);assert n==r['n'] and E==set(map(tuple,r['edges']))
    assert B==r['banks'] and Q==list(map(tuple,r['quotient']))
    T=[i for i,w in enumerate(B) if w>=3]
    for j in range(1,min(4,len(T))+1):
       for u in I.combinations(T,j):
          n,E,c=build(r,set(u))
          if len(E)>6*n-12:S['Euler_excluded']+=1;continue
          i,P=A.pop((name,u))
          assert n==closes[i]['n'] and sorted(P)==list(range(n)) and {edge(P[u],P[v]) for u,v in E}==F[i]
          assert len(c)==n and all(type(a)==int and 0<=a<10 for a in c) and all(c[u]!=c[v] for u,v in E)
          S['literal_budget_fitting']+=1
 assert not A
 print(len(seen),'literal parent arrangements',S,collections.Counter(z['state'] for z in closes))
