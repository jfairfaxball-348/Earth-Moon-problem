"""Check rotations, the old sewing's inherited rank, and actual sparse ports."""
import json
from itertools import combinations
from pathlib import Path
from rotation_replay import verify_pages
d=json.loads(Path(__file__).with_name('charts.json').read_text())
def atom(a,b):return min(a,b),max(a,b)
def cone(V,E):
 assert len(V)==11 and len(E)==50
 A={u:{v for v in V-{u}if atom(u,v)in E}for u in V}
 K={u for u in V if A[u]==V-{u}};assert len(K)==6
 C=V-K;assert len(C)==5 and all(len(A[v]&C)==2 for v in C)
 # Every simple 2-regular graph on five vertices is one 5-cycle.
 return K
def count_clique(V,E,k):
 if not k:return True
 if len(V)<k:return False
 p=min(V)
 return count_clique({v for v in V if atom(v,p)in E},E,k-1) or count_clique(V-{p},E,k)
prior=None;small_base=None
for S0 in d['source']:
 n=S0['n'];r=S0['reader'];x,y=S0['split'];V=set(range(n));F=set(S0['added_body']);P=verify_pages(S0);E=P[0]|P[1]
 assert r==0 and F==set(range(n-9,n)) and x not in F and y not in F and x!=y
 assert atom(x,y) not in E and all(atom(r,u)in E for u in V-{r})
 w=S0['word9'];assert set(w)==set(range(9)) and len(w)==n and all(w[u]!=w[v]for u,v in E)
 left={u for u in V-F}
 old={e for e in E if set(e)<=left}|{atom(x,y)}
 if prior is None:
  K=cone(left,old);assert {r,x,y}<=K
 else:assert old==prior
 R={r,x,y}|F
 Right={e for e in E if set(e)<=R}
 K=lambda a:x if a==y else a

 K0=cone(R-{y},{atom(K(u),K(v))for u,v in Right})
 assert {r,x}<=K0 and len(Right)==51
 # The double occurrence is exactly the two reader seams. Every other
 # edge projects injectively, which is essential to deletion transfer.
 raw_body={f for f in Right if r not in f}
 assert len(raw_body)==len({atom(K(u),K(v))for u,v in raw_body})==40
 guards=K0-{r,x}
 assert len(guards)==4
 s={u for u in guards if atom(x,u)in Right};t={u for u in guards if atom(y,u)in Right}
 assert len(s)==len(t)==2 and not(s&t) and s|t==guards
 assert not any((a in F)!=(b in F)and not ({a,b}&{r,x,y})for a,b in E)
 for i,z in enumerate((x,y)):
  new=[(a,b)for a,b in P[i]if {a,b}&F]
  assert all({a,b}<=F|{r,z}for a,b in new) and atom(r,z)in P[i]
 assert not count_clique(V,E,8)
 print('Replayed the source sewing,',n,len(E),'edges, exact nine and K8-free.')
 prior=E
 if n==29:small_base=E
C=d['control'];P=verify_pages(C);E=P[0]|P[1];r=0;n=C['n'];s,t=C['sites'];h=tuple(C['held'])
assert n==31 and list(map(len,P))==[83,80] and (s,t)==h==(29,30) and h in E
assert {f for f in E if f[1]<29}==small_base
assert [sum(v in e for e in E)for v in h]==[9,9]
assert all((0,v)in E for v in range(1,n))
assert not count_clique(set(range(n)),E,8)
w=C['word9'];w0=C['word9_without_held']
assert len(w)==len(w0)==n and set(w)==set(w0)==set(range(9))
assert all(w[a]!=w[b]for a,b in E)
assert w0[s]==w0[t] and all(w0[a]!=w0[b]for a,b in E-{h})
print('Replayed 31/163, two sparse readers and actual held edge; exact nine, no K8.')
