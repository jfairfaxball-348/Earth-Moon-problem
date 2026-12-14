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
 B=d['rank_labels']; B=set(B)
 a=d['path_chart'];b=d['tree_chart'];E,P=draw(a);F,Q=draw(b)
 assert a['n']==b['n']==72 and len(E)==len(F)==414
 assert len(B)==25 and all(K(R)&F for R in I.combinations(B,4))
 assert all(e[1]<68 for e in K(B))
 assert F==E-{(3,14)}|{(12,69)} and (3,14) not in K(B)
 U={(68,69),(69,70),(70,71),(30,71)};J=(12,69)
 A0=set(map(tuple,d['old_path_edges']));assert E==A0|{(30,71)}
 old={e for e in E if e[1]<68};old2={e for e in F if e[1]<68}
 for w,x,core,F0,edges0 in [
    (d['A_word'],d['A_deleted_words'],A0,F,U-{(30,71)}),
    (a['strict'],a['deleted_words'],E,F,U),
    (b['strict'],b['deleted_words'],F,F,U|{J})]:
  proper({e for e in core if e[1]<68},68,w,9)
  N=[set(range(9))-{w[v]for v in range(68)if e(v,u)in core-{J,(30,71)}}for u in range(68,72)]
  if core==A0: assert N==[{1},{1,7},{2,7},{2}]
  if core==E: assert N==[{0},{0,1},{1,2},{2,3}] and w[30]==3
  if core==F: assert N==[{0},{0,1,2},{2,3},{3,4}] and w[12]==1 and w[30]==4
  assert all(N)
  assert not any(all((w+list(z))[u]!=(w+list(z))[v] for u,v in edges0)for z in I.product(*N))
  indicated={tuple(e)for e,c in x};assert indicated==edges0
  for h,c in x:proper(F0-{tuple(h)},72,w+c,9)
 h,w=b['cut_tied'];assert tuple(h)==(3,14)and w[3]==w[14];proper(F,72,w,9)
 assert all((u,v) in E for u,v in U)
 print('exact-nine old outlet path and branched tree:',len(E),list(map(len,P)),len(F),list(map(len,Q)))
if __name__=='__main__':
 check(json.loads(Path(__file__).with_name('graph.json').read_text()))
