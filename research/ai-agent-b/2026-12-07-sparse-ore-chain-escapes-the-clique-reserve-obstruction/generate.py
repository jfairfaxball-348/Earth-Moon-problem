"""Grow arbitrarily many Ore blocks without retaining any seven-clique."""
import argparse,itertools as it,json
from pathlib import Path
import networkx as nx
def e(u,v):return tuple(sorted((u,v)))
def es(X):return {e(*f)for f in X}
def K(X):return es(it.combinations(X,2))
def join5(V):
 a=V[:5];b=V[5:]
 return K(a)|es(it.product(a,b))|es(zip(b,b[1:]+b[:1]))
def build(t):
 assert t>=1
 E=join5(list(range(10)));pending=(0,1);n=10;steps=[];blocks=[];block=E.copy();previous=None
 word=[0,1,2,3,4,5,6,5,6,7]
 for i in range(t+1):
  x,y=pending;assert pending in E
  E.remove(pending);block.remove(pending)
  blocks.append(dict(edges=sorted(block),ghosts=[p for p in (previous,pending) if p]))
  if i<t:
   V=list(range(n,n+7));L=V[:3];R=V[3:];B=K(V)
   # Give the earlier x colour to the split tip of an abstract K8;
   # then place y at the different colour of one x-side neighbour.
   hue=[c for c in range(8)if c!=word[x]];hue.remove(word[y]);hue.insert(0,word[y])
   replacement=hue
   future=(V[0],V[1]);new=7;kind='split_K8'
  else:
   V=list(range(n,n+9));L=V[:2]+V[4:6];R=V[2:4]+V[6:9]
   # Four unsplit clique vertices, then the C5.
   B=K(V[:4])|es(it.product(V[:4],V[4:]))|es(zip(V[4:],V[5:]+V[4:5]))
   hue=[c for c in range(8)if c!=word[x]];hue.remove(word[y]);hue.insert(0,word[y])
   replacement=hue[:4]+[hue[4],hue[5],hue[4],hue[5],hue[6]]
   future=None;new=9;kind='split_K5_join_C5'
  assert not set(L)&set(R) and set(L+R)==set(V)
  block=B|es(it.product([x],L))|es(it.product([y],R))
  assert not E&block
  E|=block
  steps.append(dict(deleted=[x,y],split_kind=kind,vertices=V,attach_left=L,attach_right=R,edges_added=sorted(block)))
  word+=replacement;assert all(word[u]!=word[v]for u,v in E)
  previous=pending;pending=future;n+=new
 blocks.append(dict(edges=sorted(block),ghosts=[previous]))
 assert n==19+7*t and len(E)==79+27*t
 assert max(map(len,nx.find_cliques(nx.Graph(E))))==6
 return dict(n=n,edges=sorted(E),colouring8=word,steps=steps,start_edges=sorted(join5(list(range(10)))),blocks=blocks)
def make_dual_rail(D):
 d=D['n'];n=2+3*d
 E={(0,1)};A=[];B=[];body=[];ten=[8,9]
 for j in range(3):
  M={u:2+j*d+u for u in range(d)}
  h=[M[0],M[1]]
  E|=es((M[u],M[v])for u,v in D['edges']);E|=es((p,M[u])for p,H in zip((0,1),h)for u in range(d)if M[u]!=H)
  A.append(h[0]);B.append(h[1]);c=D['colouring8'];shift={c[0]:j,c[1]:j+3}
  assert len(shift)==2
  shift.update(zip(sorted(set(range(8))-set(shift)),sorted(set(range(8))-set(shift.values())),strict=True))
  ten += [shift[v]for v in c]
  body.append(dict(vertices=sorted(M.values()),holes=h))
 E|=K(A)|K(B)
 assert len(ten)==n and all(ten[u]!=ten[v]for u,v in E)
 return dict(n=n,edges=sorted(E),colouring10=ten,probes=[0,1],rails=[A,B],bodies=body,deficit=6*n-12-len(E))
def main():
 p=argparse.ArgumentParser();p.add_argument('--length',type=int,default=4);p.add_argument('--out',type=Path,required=True);a=p.parse_args()
 z=build(a.length);q=make_dual_rail(z)
 a.out.write_text(json.dumps(dict(donor=z,rail_exact_target=q)))
 print(z['n'],len(z['edges']),q['n'],len(q['edges']),q['deficit'])
if __name__=='__main__':main()
