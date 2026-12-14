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
def positive(d,k):
 E,P=geom(d);assert d['n']==12 and len(E)==61-k
 g=d['common'];a,b=d['guards'];U=d['gates'];C=list(range(4));R=list(range(4,9))
 H=K(C)|join(C,R)|{e(u,v)for u,v in zip(R,R[1:]+R[:1])}
 assert (g,a,b)==(9,10,11) and set(map(tuple,d['reader']))==H
 assert E==H|K([g,a,b])|join(range(9),[a,b])|join(set(range(9))-set(U),[g])
 assert len(U)==k and K(U)<=E
 # The old triangle uses three colours. If no escape site uses
 # g's hue, K4 join C5 has only six colours, not the required seven.
 # The gates form a clique, so exactly one can match g.
 done=set()
 for u,w in d['individual_cases']:
  proper(E,12,w,9);assert [v for v in U if w[v]==w[g]]==[u];done.add(u)
 assert done==set(U)
 print('ordinary unpinned exactly one of',k,'actual gates; layers',list(map(len,P)))
def negative(d):
 E,P=geom(d);assert d['n']==18 and len(E)==77
 H=set(map(tuple,d['rank_floor']));V=sorted({u for f in H for u in f});assert H<=E and not has8(V,H)
 A=d['groups'];S=d['names'];r=A[0][0];assert len(A)==len(S)==len(set(S))==3
 assert all(u[0]==r and u.count(r)==1 for u in A)
 assert len(set(A[2]))==2 and len(set(A[0]))==len(set(A[1]))==3
 for a,g in zip(S,A):
  assert a in V and not any(e(a,u)in E for u in g)
  assert all(any(e(v,u)in E for u in g)for v in V if v!=a)
 # Distinct old names cannot each be the only wearer of the same
 # shared probe hue. The last group is a genuine one-site switch.
 L=[]
 for i,w in d['mode_words']:
  proper(E,18,w,9)
  assert [j for j,u in enumerate(A)if len({w[v]for v in u})==1]==([]if i==-1 else[i]);L.append(i)
 assert set(L)=={-1,0,1,2}
 q=tuple(d['held']);p=d['phase_word'];assert q in E
 proper(E-{q},18,p,9);assert p[q[0]]==p[q[1]]
 assert [j for j,u in enumerate(A)if len({p[v]for v in u})==1]==[0,2]
 print('ordinary at most one of three shared named groups; one literal single-site switch')

def held_driver(d,full):
 E,P=geom(d);h,=map(tuple,d['installed']);u,=set(d['original_gates'])-set(d['gates']);g=d['common']
 assert h==e(u,g)
 assert E-{h}==set(map(tuple,full['edges']))
 w=d['phase_word'];proper(E-{h},12,w,9)
 assert w[u]==w[g] and all(w[v]!=w[g]for v in d['gates'])
 T=[]
 for t,z in d['individual_cases']:
  proper(E,12,z,9);assert [v for v in d['gates']if z[v]==z[g]]==[t];T.append(t)
 assert set(T)==set(d['gates']) and len(T)==3
 j,=[i for i,p in enumerate(P)if h in p]
 assert not any(u in a for a in P[j]-{h})
 print('real reserved edge suppresses precisely the detached fourth choice')

if __name__=='__main__':
 d=json.loads(Path(__file__).with_name('graph.json').read_text());positive(d['3'],3);positive(d['4'],4);negative(d['shared']);held_driver(d['held_driver'],d['4'])
