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

def check(d):
 F,P=draw(d);assert d['n']==72 and len(F)==414
 S=set(d['rank_labels']);assert len(S)==25 and all(K(z)&F for z in I.combinations(S,4))
 J={(68,69),(69,70),(70,71),(12,69),(22,69),(30,71)}
 assert J<=F
 H={f for f in F if f[1]<68};w=d['strict'];proper(H,68,w,9)
 L=[set(range(9))-{w[a]for a,b in F-J if b==v and a<68}for v in range(68,72)]
 assert L==[{0},{0,1,2,3},{2,4},{4,5}] and [w[i]for i in [12,22,30]]==[1,3,5]
 assert not any(all((w+list(c))[u]!=(w+list(c))[v]for u,v in J)for c in I.product(*L))
 for h in sorted(J):
  G=F-{h};assert any(all((w+list(z))[u]!=(w+list(z))[v]for u,v in G)for z in I.product(*L))
 for name in ['first_cut','second_cut']:
  e0,z=d[name];proper(F,72,z,9);assert tuple(e0)not in F and z[e0[0]]==z[e0[1]]
 print('native exact-nine; all six constraints necessary on one old word:',list(map(len,P)))

if __name__=='__main__':
 check(json.loads(Path(__file__).with_name('graph.json').read_text()))
