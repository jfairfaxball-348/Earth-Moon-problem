"""Check certified rank-nine donor, native fold, and genuinely joint comparison."""
import argparse,json
from itertools import combinations,product
from pathlib import Path
R=Path(__file__).resolve().parent
def load(path):return json.loads(path.read_text())
def E(rows):return set(map(tuple,rows))
def key(u,v):return tuple(sorted((u,v)))
def geometry(d):
 n=d['n'];edges=E(d['edges']);P=list(map(E,d['pages']))
 assert not P[0]&P[1] and P[0]|P[1]==edges
 for p,R in zip(P,d['rot'],strict=True):
  assert len(R)==n
  D={(a,b)for u,v in p for a,b in ((u,v),(v,u))}
  assert {(u,v)for u,L in enumerate(R)for v in L}==D
  assert all(len(L)==len(set(L))for L in R)
  V=set(range(n))
  while V:
   comp=[min(V)];V.remove(comp[0])
   for u in comp:
    for v in R[u]:
     if v in V:comp.append(v);V.remove(v)
   if len(comp)==1:continue
   Q={(a,b)for a in comp for b in R[a]};m=len(Q)//2;faces=0
   while Q:
    a,b=z=min(Q);faces+=1
    while (a,b)in Q:
     Q.remove((a,b));a,b=b,R[b][(R[b].index(a)+1)%len(R[b])]
    assert (a,b)==z
   assert len(comp)-m+faces==2
 N=[set()for _ in range(n)]
 for a,b in edges:N[a].add(b);N[b].add(a)
 def clique(V,k):
  while len(V)>=k:
   a=min(V);V.remove(a)
   if k==1 or clique(V&N[a],k-1):return True
  return False
 assert not clique(set(range(n)),8)
 proper(d['word9'],n,edges)
 return P

def proper(w,n,E):
 assert len(w)==n and all(isinstance(c,int) and 0<=c<9 for c in w)
 assert all(w[a]!=w[b]for a,b in E)


def nine_seed(U,n):
 missing=set(combinations(range(n),2))-U
 if n==9:assert not missing;return
 assert n==11
 X={u for e in missing for u in e};assert len(X)==len(missing)==5
 assert all(sum(u in e for e in missing)==2 for u in X)

def donor():
 d=load(R/'sparse134-donor.json');U=E(d['base_edges']);X=set(range(11));nine_seed(U,11)
 assert len(d['steps'])==2
 for q in d['steps']:
  T=E(q['local_edges']);m=dict(q['new_map']);a,b=q['local_gap'];e=tuple(q['old_edge'])
  n=q['local_order'];assert sorted(m)==list(range(n)) and len(set(m.values()))==n
  assert key(a,b)not in T and e in U;nine_seed(T|{key(a,b)},n)
  x,=X&set(m.values());assert x in e and x in (m[a],m[b])
  y,=set(e)-{x};z,={m[a],m[b]}-{x}
  assert key(y,z)==tuple(q['bridge'])
  U=(U-{e})|{key(m[i],m[j])for i,j in T}|{key(y,z)};X|=set(m.values())
 assert len(U)==134 and X==set(range(29)) and U==E(d['edges'])
 proper(d['word9'],29,U)
 return U

def lists(n,E,w):
 return [sorted(set(range(9))-{w[u]for u,v in E if v==b and u<29})for b in range(29,n)]

def all_ends(n,E,w):
 if any(w[u]==w[v]for u,v in E if v<29):return []
 T=[(u-29,v-29)for u,v in E if u>=29]
 return [q for q in product(*lists(n,E,w))if all(q[u]!=q[v]for u,v in T)]

def run(src):
 U=donor();old=load(src/'rank9-linked-triangles-35-188.json');O=geometry(old);E0=O[0]|O[1]
 assert {e for e in E0 if e[1]<29}==U
 d=load(R/'rank9-fold-34-182.json');b=load(R/'rank9-coupled-spokes-34-184.json')
 P=geometry(d);Q=geometry(b)
 assert d['n']==b['n']==34 and list(map(len,P))==[91,91] and list(map(len,Q))==[92,92]
 B=d['blocks'];assert [sorted(q)for q in B if len(q)>1]==[[16,34]]
 m={u:i for i,Z in enumerate(B)for u in Z}
 assert len(m)==35 and all(m[i]==i for i in range(34))
 F=P[0]|P[1];G=Q[0]|Q[1];assert F=={key(m[u],m[v])for u,v in E0}
 assert all(U&O[j]<=P[j]<={key(m[u],m[v])for u,v in O[j]}for j in (0,1))
 assert {e for e in F if e[1]<29}==U|{(5,16)}
 L=(0,32);H=(14,32);assert b['spokes']==[list(L),list(H)]
 assert Q==[P[0]|{L},P[1]|{H}] and G-F=={L,H}
 w=d['blocked_parent_word'];proper(w,35,E0)
 assert w[5]!=w[16] and not all_ends(34,F,w[:29])
 S=lists(34,F,w)
 assert S==[[2,6,8],[0,1],[0],[0,1],[1]]
 x,y=b['left_word'],b['right_word'];assert x[:29]==y[:29]
 proper(x,34,F|{L});proper(y,34,F|{H})
 w=x[:29]
 assert lists(34,F,w)==[[3,6,8],[8],[0,8],[0,1,4],[0,1,5]]
 assert not all_ends(34,G,w)
 assert lists(34,G,w)[3]==[0] and (31,32)in G
 print('VERIFIED 34/182 and 34/184: exact rank nine; the first fold cut and the joint two-spoke cut are strict.')

if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('source1508',type=Path)
 run(p.parse_args().source1508)
