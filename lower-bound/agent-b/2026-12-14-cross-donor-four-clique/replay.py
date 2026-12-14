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
 E={tuple(e)for e in d['old_edges']};old={f for f in E if f[1]<64}
 T=d['old_returns'];S=set(d['old_support'])
 assert T==[41,45,35] and {(v,64)for v in S|set(T)}=={(a,b)for a,b in E if b==64}
 B=set(d['rank_labels']);assert len(B)==25 and all(K(z)&E for z in I.combinations(B,4))
 root=d['strict'];proper(old,64,root,9)
 assert set(range(9))-{root[v]for v in S}=={root[t]for t in T} and len({root[t]for t in T})==3
 g=d['chart'];F,P=draw(g);assert g['n']==66 and len(F)==368
 Q=set(g['tips']);N=set(g['support']);assert Q=={36,41,64} and K(Q|{65})<=F
 assert not Q&N and len(N)==7 and F==E|join([65],N|Q)
 assert N&set(range(39)) and N&set(range(42,64))
 for p,w in g['pair_words']:
  p=set(p);assert len(p)==2 and p<Q;proper(E,65,w,9)
  assert set(range(9))-{w[v]for v in N}=={w[v]for v in p}
  t,=Q-p
  assert w[t] not in {w[v]for v in p}
  for u in p:proper(F-{(u,65)},66,w+[w[u]],9)
 assert {tuple(sorted(p))for p,w in g['pair_words']}==K(Q)
 w=g['triple_word'];proper(E,65,w,9)
 assert set(range(9))-{w[v]for v in N}=={w[v]for v in Q} and len({w[v]for v in Q})==3
 for v in Q:proper(F-{(v,65)},66,w+[w[v]],9)
 for i,t in enumerate(T):
  for r in d['old_exclusive_words'][i]+[root]:
   proper(old,64,r,9)
   if r!=root:
    assert set(range(9))-{r[v]for v in S}=={r[t]} and all(r[u]!=r[t]for u in T if u!=t)
   w=r+[r[t]];L=set(range(9))-{w[v]for v in N|Q};assert L
   proper(F-{(t,64)},66,w+[min(L)],9)
 print('native 66/368, three selective pair vetoes and strict triple; sheets',list(map(len,P)))
if __name__=='__main__':
 check(json.loads(Path(__file__).with_name('graph.json').read_text()))
