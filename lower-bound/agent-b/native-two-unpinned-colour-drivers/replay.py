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
def has8(V,E):
 J={v:{b if a==v else a for a,b in E if v in (a,b)}for v in V}
 W={}
 def step(q):
  if len(W)==len(V):return True
  z={v:{W[u]for u in J[v]if u in W}for v in V if v not in W};v=max(z,key=lambda v:(len(z[v]),len(J[v]),-v))
  for c in range(min(8,q+1)):
   if c in z[v]:continue
   W[v]=c
   if step(max(q,c+1)):return True
   W.pop(v)
  return False
 return step(0)
def geom(d):
 n=d['n'];E=set(map(tuple,d['edges']));P=[set(map(tuple,p))for p in d['pages']]
 assert len(E)==len(d['edges']) and all(0<=u<v<n for u,v in E)
 assert len(P)==len(d['rot'])==2 and not(P[0]&P[1]) and P[0]|P[1]==E
 for a,b in zip(P,d['rot']):rot(a,b,n)
 proper(E,n,d['word9'],9)
 return E,P
def body():
 C=list(range(4));R=list(range(4,9))
 return K(C)|join(C,R)|{e(u,v)for u,v in zip(R,R[1:]+R[:1])}
def driver(d):
 E={tuple(e)for e in d['edges']};H=body()
 p=d['common'];a,b=d['guards'];Q=d['gates']
 assert (p,a,b)==(9,10,11)
 assert E==H|K([p,a,b])|join(range(9),[a,b])|join(set(range(9))-set(Q),[p])
 assert K(Q)<=E
 return E,p,set(Q)
def dual(d):
 E,P=geom(d);H=body()
 assert (d['n'],len(E),list(map(len,P)))==(13,65,[33,32])
 p,q=d['p'],d['q'];a,b=d['guards'];A=d['p_choices'];B=d['q_choices']
 assert len({p,q,a,b})==4 and {p,q,a,b}==set(range(9,13))
 assert E==H|K([p,q,a,b])|join(range(9),[a,b])|join(set(range(9))-set(A),[p])|join(set(range(9))-set(B),[q])
 assert K(A)<=E and K(B)<=E
 # The rank-seven reader avoids a,b. If either p or q were absent,
 # only six colours would remain. Each can be used at only one
 # site of its allowed clique. They cannot use the same site.
 # If both sites are rim sites, the four core sites and a remaining
 # rim edge would need six colours, but only five remain.
 X={(u,v)for u in A for v in B if u!=v and (u<4 or v<4)}
 assert len(X)==11
 T=set()
 for u,v,w in d['table']:
  proper(E,13,w,9)
  assert [i for i in A if w[i]==w[p]]==[u]
  assert [i for i in B if w[i]==w[q]]==[v]
  T.add((u,v))
 assert T==X
 print('native simultaneous two-hue choice, 11 exact pairs')
def coupled(d):
 E,P=geom(d);assert(d['n'],len(E),list(map(len,P)))==(21,112,[57,55])
 F,p,U=driver(d['source_1']);G,q0,V=driver(d['source_2']);M={int(u):v for u,v in d['map_2'].items()}
 q=M[q0];W={M[u]for u in V};g=e(p,q)
 assert set(M)==set(range(12)) and len(set(M.values()))==12
 assert set(M.values())&set(range(12))==set(d['shared'])
 assert len(d['shared'])==3 and U&W==set(d['shared_gates']) and len(U&W)==2
 assert E==F|{e(M[u],M[v])for u,v in G}|{g}
 assert g==tuple(d['held']) and g in P[d['comp']]
 w=d['phase_word'];proper(E-{g},21,w,9)
 assert w[p]==w[q] and any(w[v]==w[p]for v in U&W)
 X=set()
 for a,b,w in d['choice_pairs']:
  proper(E,21,w,9)
  assert [i for i in sorted(U)if w[i]==w[p]]==[a]
  assert [i for i in sorted(W)if w[i]==w[q]]==[b]
  X.add((a,b))
 assert X=={(a,b)for a in U for b in W if a!=b}and len(X)==14
 print('two actual overlapping four-choice drivers, 14 exact pairs and a real held comparison')
if __name__=='__main__':
 z=json.loads(Path(__file__).with_name('graph.json').read_text());dual(z['dual']);coupled(z['coupled'])
