"""Exact disjoint two-colour switch-pack lower bound on palette multiplicity."""
import argparse,functools,itertools,json
from pathlib import Path

def audit(n,E,c,k=9):
 assert k>=2 and len(c)==n and set(c)==set(range(k));assert all(c[u]!=c[v] for u,v in E)
 ad=[set() for _ in range(n)]
 for u,v in E:ad[u].add(v);ad[v].add(u)
 d={};arcs={};sizes={}
 for a,b in itertools.combinations(range(k),2):
  W={j for j in range(n) if c[j] in (a,b)}
  sizes[a,b]=len(W);arcs[a,b]=sum(len(ad[j]&W) for j in W)//2
  comps=0
  while W:
   k0=min(W);Q=[k0];W.remove(k0);comps+=1
   for u in Q:
    for v in ad[u]&W:W.remove(v);Q.append(v)
  d[a,b]=comps-1
  assert d[a,b]>=sizes[a,b]-arcs[a,b]-1
 assert sum(sizes.values())==(k-1)*n and sum(arcs.values())==len(E)
 delta=sum(d.values());assert delta>=(k-1)*n-len(E)-k*(k-1)//2
 @functools.cache
 def best(U):
  if not U:return 0,()
  a,*V=U
  Q=[best(tuple(V))]
  for b in V:
   z,L=best(tuple(v for v in V if v!=b))
   Q.append((z+d[a,b],((a,b),)+L))
  return max(Q)
 L,M=best(tuple(range(k)))
 den=(k if k%2 else k-1);assert L*den>=delta
 return dict(order=n,edges=len(E),colour_pair_deficit=delta,bound_from_size=max(0,((k-1)*n-len(E)-k*(k-1)//2+den-1)//den),
             exact_best_switch_exponent=L,pack=[[u,v,d[u,v]+1] for u,v in M])

def main():
 p=argparse.ArgumentParser();p.add_argument('sources',nargs='+');p.add_argument('--out',required=True);a=p.parse_args();R=[]
 for f in a.sources:
  h=json.load(open(f));E=set(map(tuple,h['edges_part1']))|set(map(tuple,h['edges_part2']))
  R.append(dict(source=Path(f).name,**audit(h['n'],E,h['colouring9'])))
 Path(a.out).write_text(json.dumps(R,indent=2)+'\n')
 print('verified',len(R),'fixed-clique palette exponents',min(q['exact_best_switch_exponent'] for q in R),
       max(q['exact_best_switch_exponent'] for q in R))
if __name__=='__main__':main()
