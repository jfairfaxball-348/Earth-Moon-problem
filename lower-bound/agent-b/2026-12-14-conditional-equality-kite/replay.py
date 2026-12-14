from pathlib import Path
import json,itertools as I

def e(a,b):return tuple(sorted((a,b)))
def K(V):return set(I.combinations(sorted(V),2))
def join(A,B):return {e(a,b)for a,b in I.product(A,B)}
def proper(E,n,w,k):
 assert len(w)==n and all(0<=a<k for a in w)
 assert all(w[u]!=w[v]for u,v in E)
def rot(P,R,n):
 assert len(R)==n and all(len(x)==len(set(x))for x in R)
 T={(u,v)for u,N in enumerate(R)for v in N}
 assert T=={(a,b)for u,v in P for a,b in ((u,v),(v,u))}
 C=set(range(n));U=set(T)
 while C:
  j=min(C);S={j};C.remove(j);Q=[j]
  for v in Q:
   for u in R[v]:
    if u in C:C.remove(u);S.add(u);Q.append(u)
  if len(S)==1:continue
  F=0;E0=sum(len(R[v])for v in S)//2
  for v in S:
   for u in R[v]:
    if (v,u) not in U:continue
    F+=1;t=(v,u);i,j=t
    while (i,j) in U:
     U.remove((i,j));i,j=j,R[j][(R[j].index(i)-1)%len(R[j])]
    assert (i,j)==t
  assert len(S)-E0+F==2
 assert not U


def draw(d):
 n=d['n'];E=set(map(tuple,d['edges']));P=[set(map(tuple,p))for p in d['pages']]
 assert all(0<=a<b<n for a,b in E) and len(E)==len(d['edges'])
 assert len(P)==2 and not P[0]&P[1] and P[0]|P[1]==E
 for p,r in zip(P,d['rot']):rot(p,r,n)
 proper(E,n,d['word9'],9)
 return E,P

def case(d):
 B=set(d['rank_labels']);assert len(B)==25
 for g in d['charts']:
  E,P=draw(g);kind=g['kind'];assert g['n']==70 and len(E)==(397 if kind=='triangle' else 398)
  assert all(K(z)&E for z in I.combinations(B,4))
  H={e for e in E if e[1]<68}
  U=set(g['anchors']);assert U==({3}if kind=='triangle'else{3,16})
  J={(68,69)}|join(U,[68,69]);assert J<=E and all(q not in E for q in K(U))
  S=[set(v for v,k in E-J if k==u and v<68)for u in (68,69)]
  assert S==[set(z)for z in g['supports']]
  w=g['strict'];proper(H,68,w,9)
  D=set(range(9))-{w[v]for v in S[0]}
  assert D==set(range(9))-{w[v]for v in S[1]}
  assert D==({7,8}if kind=='triangle'else{6,7,8})
  assert {w[v]for v in U}<=D and len({w[v]for v in U})==len(U)
  L=D-{w[v]for v in U};assert len(L)==1
  for e0,cs in g['one_edge_deleted']:
   assert tuple(e0)in J;proper(E-{tuple(e0)},70,w+cs,9)
  assert {tuple(e0)for e0,_ in g['one_edge_deleted']}==J
  if kind!='triangle':
   q=g['equal_word'];proper(E,70,q,9);assert q[3]==q[16]==6
   assert all(set(range(9))-{q[v]for v in s}==D for s in S)
  print('native exact-nine',kind,len(E),list(map(len,P)),len(J),'strict comparison edges')
if __name__=='__main__':
 case(json.loads(Path(__file__).with_name('graph.json').read_text()))
