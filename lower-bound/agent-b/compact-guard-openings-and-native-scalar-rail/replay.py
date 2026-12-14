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
def norm(s):
 T={}
 return tuple(T.setdefault(u,len(T))for u in s)
def floor(E,F):
 V=sorted({u for a in F for u in a})
 assert F<=E and len(V)==11 and len(F)==50 and not has8(V,F)
def guard(d):
 E,P=geom(d);assert(d['n'],len(E))==(13,60)
 F=set(map(tuple,d['rank_floor']));floor(E,F)
 g,u,v=d['three_ports'];O=set(range(11))
 assert g in O and {u,v}=={11,12}
 assert sum(e(g,a)in E for a in (u,v))==0
 assert all(sum(e(t,a)in E for a in (u,v))==1 for t in O-{g})
 assert E==F|{e(t,a)for t in O for a in (u,v)if e(t,a)in E}
 T=[]
 for q,w in d['port_table']:
  proper(E,13,w,9);assert norm(w[t]for t in (g,u,v))==tuple(q);T.append(tuple(q))
 assert set(T)=={(0,0,0),(0,0,1),(0,1,0),(0,1,2)}
 return E,P
def split(d):
 E,P=geom(d);assert (d['n'],len(E))==(14,61)
 C=d['probes'];a,x,y=C;h=d['quiet_probe_page'];g=d['original_guard']
 assert e(g,a)in P[h]
 assert all(not ({x,y}&set(t))for t in P[h])
 assert all(a not in t for t in P[1-h])
 F=set(map(tuple,d['rank_floor']));floor(E,F)
 assert all(sum(e(u,s)in E for s in C)==1 for u in range(11))
 R=[]
 for q,w in d['port_table']:
  proper(E,14,w,9);assert norm(w[u]for u in C)==tuple(q);R.append(tuple(q))
 assert set(R)=={(0,0,1),(0,1,0),(0,1,1),(0,1,2)}
 return E
def scalar_rail(d,S,Q):
 E,P=geom(d);assert (d['n'],len(E),list(map(len,P)))==(37,183,[89,94])
 r=d['root'];R=d['rails'];X=[{int(u):v for u,v in j.items()}for j in d['maps']]
 F=[]
 for i,x in enumerate(X):
  assert [x[u]for u in Q]==[r,R[i],R[(i+1)%3]]
  F.append({e(x[u],x[v])for u,v in S})
 assert E==set.union(*F)
 C=[]
 for t,w in d['mode_words']:
  proper(E,d['n'],w,9);assert t==[u for u in R if w[u]==w[r]];C.append(tuple(t))
 assert set(C)=={(),(1,),(2,),(3,)}
def triang(L):
 if len(L)<3:return [frozenset(zip(L,L[1:]))]
 a,b=L[0],L[-1]
 return [A|B|{e(a,b)}for i in range(1,len(L)-1)for A in triang(L[:i+1])for B in triang(L[i:])]
def kuratowski(F):
 A={}
 for u,v in F:
  A.setdefault(u,set()).add(v);A.setdefault(v,set()).add(u)
 branch={u for u in A if len(A[u])!=2}
 assert len(branch)in (5,6)
 H=set();seen=set()
 for u in branch:
  for v in A[u]:
   if e(u,v)in seen:continue
   prev=u;seen.add(e(prev,v))
   while v not in branch:
    nxt,=A[v]-{prev};prev,v=v,nxt
    assert e(prev,v)not in seen;seen.add(e(prev,v))
   assert v!=u and e(u,v)not in H
   H.add(e(u,v))
 assert seen==F
 if len(branch)==5:assert H==K(branch)
 else:
  u=min(branch);X={v for v in branch if e(u,v)in H};Y=branch-X
  assert len(X)==len(Y)==3 and H==join(X,Y)
def heptagons(Z):
 T=triang(tuple(range(7)));O=K(range(7));star=join(range(7),[7])
 assert len(T)==len(Z)==42
 for a,b in zip(T,Z):
  F=set(map(tuple,b));assert F<=(O-a)|star
  kuratowski(F)
 print('42 heptagon complements independently excluded by topological certificates')
if __name__=='__main__':
 z=json.loads(Path(__file__).with_name('graph.json').read_text())
 a=z['live_return'];E,P=guard(a);g,u,v=a['three_ports'];j=a['genuine_live_port'];q=a['quiet_port'];h=a['quiet_page'];r=tuple(a['live_virtual'])
 assert j!=q and j in (u,v)and q in (u,v)and r==e(g,j)and r not in E
 assert all(any(j in t for t in a0)for a0 in P) and all(q not in t for t in P[h])
 for t,b in zip(P,a['augmented_rot']):rot(t|{r},b,13)
 a=z['two_quiet'];E,P=guard(a);h=a['two_quiet_sheet'];g,u,v=a['three_ports']
 assert all(u not in t and v not in t for t in P[h])
 b=z['split'];S=split(b);scalar_rail(z['rail'],S,b['probes'])
 heptagons(z['heptagon_kuratowski'])
 print('two compact guard openings, split three-star NAE, and complete scalar rail with four exact modes')
