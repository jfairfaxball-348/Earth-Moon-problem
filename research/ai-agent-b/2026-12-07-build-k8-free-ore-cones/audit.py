import base64,gzip,itertools as it,json,sys
from pathlib import Path
import networkx as nx
def e(u,v):
 assert u!=v
 return tuple(sorted((u,v)))
def clique(V):return set(it.combinations(sorted(V),2))
def pages(z):return [set(map(tuple,z[f'edges_part{i}']))for i in (1,2)]
def plane(P,n):
 assert not P[0]&P[1]
 for E in P:
  G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(E);ok,R=nx.check_planarity(G);assert ok;R.check_structure()
def color(c,k,n,E):
 assert len(c)==n and set(c)<=set(range(k)) and all(c[u]!=c[v]for u,v in E)
def atom(z):
 P=pages(z);n=z['n'];D=set.union(*P);K=set(z['shared_anchors']);V=set(range(14))-K
 assert n==14 and K=={2,3,4}
 A={u for u in V if u<9};B=V-A;X=set(z['left_arm']);Y=set(z['right_arm'])
 assert len(A)==6 and len(B)==5 and X and Y and X|Y==B and not X&Y
 O=clique(A)-{(0,1)}|clique(B)|{e(0,u)for u in X}|{e(1,u)for u in Y}
 assert D==O|clique(K)|{e(u,v)for u,v in it.product(K,V)} and len(D)==65
 plane(P,14);color(z['colouring9'],9,14,D)
 return P,D,K
def network(z):
 if 'splice_steps'in z:
  seed=z['seed'];ref,F,K=atom(seed);P=[set(map(tuple,W))for W in z['seed_bridge_pages']];assert P in (ref,ref[::-1])
  seq=z['splice_steps'];typ=0
 else:
  seed=z['seed'];P,F,K=atom(seed);seq=z['hajos_steps'];typ=1
 n=14
 for d in seq:
  if typ==0:
   e0=e(*d['deleted_bridge']);h=d['deleted_bridge'][0];a,b=d['deleted_new_anchor_edge'];W=[set(map(tuple,V))for V in d['new_chart']];Q=d['anchor_map'];s=d['layer_flip']
   assert set.union(*W)==F;plane(W,14)
  else:
   e0=tuple(d['source_removed']);h=d['source_hinge'];a=d['added_hinge'];b=next(u for u in d['added_lobe_removed']if u!=a);W=atom(seed)[0];Q=[int(d['added_map'][str(x)])for x in range(14)];s=d['layer_flip']
  assert Q[a]==h and h in e0
  assert set(Q)=={h}|set(range(n,n+13)) and len(set(Q))==14
  j=0 if e0 in P[0]else 1;assert e0 in P[j] and e(a,b)in W[j^s]
  P[j].remove(e0)
  for k in (0,1):P[k]|={e(Q[x],Q[y])for x,y in W[k^s]if (x,y)!=e(a,b)}
  g=e(next(u for u in e0 if u!=h),Q[b]);assert g==tuple(d['new_bridge'])
  P[j].add(g);n+=13;plane(P,n)
 assert len(set.union(*P))==65+64*len(seq) and n==14+13*len(seq)
 assert max(map(len,nx.find_cliques(nx.Graph(sorted(set.union(*P))))))<=7
 return P,n

def many(z):
 q=z['donor'];W,N=network(q);P,E,K=atom(q['seed'])
 assert W==[set(map(tuple,V))for V in q['layered_hajos_body']]and N==14+13*len(q['hajos_steps'])
 color(q['hajos_word'],9,N,set.union(*W))
 A=q['actual_split_port_map'];M={int(u):v for u,v in q['body_to_private_map'].items()}
 arms=len(A);n=q['n'];assert arms*2==1+len(q['hajos_steps']) and M.keys()==set(range(N))-{w for w,u,v in A}
 Z=set(range(n));D=[];C=[];H=set.union(*W);early=set(range(14*arms))
 assert set(M.values())==Z-early
 for j in (0,1):
  M0={**M,**{h:(a if j==0 else b)for h,a,b in A}}
  W0={e(M0[u],M0[v])for u,v in W[j]};C.append(W0)
  B=set()
  for k,(h,a,b)in enumerate(A):
   assert (a-14*k,b-14*k)==(2,3)
   B|={e(u+14*k,v+14*k)for u,v in P[j]if (u,v)!=(2,3)}
  D.append(B|W0)
 assert C==[set(map(tuple,W0))for W0 in q['split_port_parts']]
 assert D==pages(q)and len(set.union(*D))==len(H)+64*arms
 plane(D,n);color(q['colouring9'],9,n,set.union(*D));assert max(map(len,nx.find_cliques(nx.Graph(sorted(set.union(*D))))))<=7
 g=z['universal'];assert g==n and z['n']==n+1
 E0=set(map(tuple,z['edges']));assert E0==set.union(*D)|{e(g,u)for u in range(n)}and len(E0)==len(H)+64*arms+n
 color(z['colouring10'],10,n+1,E0);assert max(map(len,nx.find_cliques(nx.Graph(sorted(E0)))))==8
 B=set.union(*C);V0={u for f in B for u in f};assert len(B)+len(V0)==z['central_piece_edges'] and 6*N-6==z['central_inactive_port_combined_cap']
 for h,a,b in A:
  assert all(any(u in f for f in B)for u in (a,b))
 print('actual donor',n,list(map(len,D)),'and exact-ten cone',n+1,len(E0),'central edges',z['central_piece_edges'],'capacity',z['central_inactive_port_combined_cap'])

def n_is(q,n):return q['n']==n

def run(f):
 z=json.loads(gzip.decompress(base64.b64decode(Path(f).read_text())))
 if 'donor' not in z:
  P,n=network(z);assert P==pages(z)and n==z['n'];color(z['colouring9'],9,n,set.union(*P))
  print('exact-nine, no K8:',n,list(map(len,P)));return
 if z['n'] in (197,314):return many(z)
 q=z['donor'];W,N=network(q);assert N==53 and W==[set(map(tuple,V))for V in q['hajos_pages']]
 color(q['hajos_word'],9,N,set.union(*W))
 P,E,K=atom(q['seed']);a,b=q['local_deleted_edge'];s,t=q['split_roles'];d={int(u):v for u,v in q['local_original_to_private'].items()}
 assert d.keys()==set(range(N))-{s,t}and (a,b)in E
 X=[];D=[]
 for j in (0,1):
  M={**d,s:a if j==0 else b,t:a+14 if j==0 else b+14}
  Q={e(M[u],M[v])for u,v in W[j]};X.append(Q)
  D.append(Q|(P[j]-{(a,b)})|{e(u+14,v+14)for u,v in P[j]if (u,v)!=(a,b)})
 assert list(map(sorted,X))==[list(map(tuple,W))for W in q['split_parts']]
 assert D==pages(q)and q['n']==79 and len(set.union(*D))==385
 plane(D,79);color(q['colouring9'],9,79,set.union(*D));assert max(map(len,nx.find_cliques(nx.Graph(sorted(set.union(*D))))))<=7
 g=z['universal'];assert g==79 and z['n']==80
 E=set(map(tuple,z['edges']));assert E==set.union(*D)|{e(g,u)for u in range(79)}and len(E)==464
 color(z['colouring10'],10,80,E);assert max(map(len,nx.find_cliques(nx.Graph(sorted(E)))))==8
 print('actual nine donor',79,list(map(len,D)),'and exact-ten cone',80,464)
if __name__=='__main__':
 for f in sys.argv[1:]:run(f)
