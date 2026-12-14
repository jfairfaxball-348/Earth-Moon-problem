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

def main(d):
 E=set(map(tuple,d['old_edges']));assert len(E)==358 and all(0<=a<b<65 for a,b in E)
 T=d['old_returns'];assert T==[41,45,35]
 S=set(d['old_support']);assert {(v,64)for v in S|set(T)}=={(a,b) for a,b in E if b==64}
 B=set(d['rank_labels']);assert len(B)==25 and all(K(z)&E for z in I.combinations(B,4))
 old={f for f in E if f[1]<64}
 q=d['strict'];proper(old,64,q,9)
 assert set(range(9))-{q[v]for v in S}=={q[v]for v in T} and len({q[v]for v in T})==3
 for g in d['charts']:
  F,P=draw(g);assert g['n']==66 and len(F)==367
  N=set(g['support']);assert len(N)==7 and N&set(range(39)) and N&set(range(42,64))
  assert F==E|join([65],N|{41,64})
  w=g['old_pair_word'];proper(E,65,w,9);assert w[41]!=w[64]
  assert set(range(9))-{w[v]for v in N}=={w[41],w[64]}
  for t in (41,64):proper(F-{(t,65)},66,w+[w[t]],9)
  for i,t in enumerate(T):
   for r in d['old_exclusive_words'][i]+[q]:
    proper(old,64,r,9)
    if r!=q:
     assert set(range(9))-{r[v]for v in S}=={r[t]} and all(r[u]!=r[t]for u in T if u!=t)
    z=r+[r[t]];L=set(range(9))-{z[v]for v in N|{41,64}}
    assert L
    proper(F-{(t,64)},66,z+[min(L)],9)
  print('native exact-nine, newer joint Hall veto plus all prior witnesses:',len(F),list(map(len,P)))
if __name__=='__main__':
 main(json.loads(Path(__file__).with_name('graph.json').read_text()))
