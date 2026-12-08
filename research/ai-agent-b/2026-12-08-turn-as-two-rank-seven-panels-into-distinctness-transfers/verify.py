import itertools as it,json
from pathlib import Path
def e(a,b):return tuple(sorted((a,b)))
def es(U):return set(map(tuple,U))
def K(V):return set(it.combinations(sorted(V),2))
def planar(n,P,R):
 T={(a,b)for a,S in enumerate(R)for b in S};assert len(T)==2*len(P) and {e(*f)for f in T}==P
 assert len(R)==n and all(len(S)==len(set(S))and all(a in R[b]for b in S)for a,S in enumerate(R))
 z=sum(not S for S in R)
 while T:
  a,b=s=min(T)
  while (a,b)in T:
   T.remove((a,b));S=R[b];a,b=b,S[(S.index(a)+1)%len(S)]
  assert (a,b)==s;z+=1
 c=0;V=set(range(n))
 while V:
  A=[V.pop()];c+=1
  for u in A:
   for v in set(R[u])&V:V.remove(v);A.append(v)
 assert n-len(P)+z==2*c

for i in range(2):
 z=json.loads(Path(__file__).with_name(f'actual-17-82-transfer-{i}.json').read_text())
 p,q,u,v=z['ports'];U=set(range(4,17));b=z['body'];H=b['head'];T=b['tail'];s,t,w=b['hinge']
 assert z['n']==17 and b['ports']==z['ports']==[0,1,2,3] and set(H)|set(T)==U
 P=list(map(es,z['pages']));Q=list(map(es,z['origin']['pages']));F=P[0]|P[1]
 assert not P[0]&P[1] and len(F)==82 and Q[0]|Q[1]==es(z['origin']['edges'])
 assert P[1]==Q[1]|{(p,u)}|({(q,v)} if i==0 else set())
 assert P[0]==Q[0]|({(q,v)} if i else set())
 B=F&K(U);head=K(H)-{e(s,t)}
 assert len(H)==7
 if b['hajos']:
  assert set(H)&set(T)=={s} and len(T)==7
  assert B==head|(K(T)-{e(s,w)})|{e(t,w)}
 else:
  assert not set(H)&set(T) and len(T)==6
  assert B==head|K(T)|{e(a,x)for a in(s,t)for x in T if e(a,x)in B}
  assert all(len({e(s,x),e(t,x)}&B)==1 for x in T)
 # Rank seven: head K7 minus one edge forces s=t in six.
 # Ore makes the K6 tail avoid that hue. Hajós forces s=w,
 # and the actual connecting bridge then conflicts with t=w.
 assert all(e(x,p) in F and e(x,q) in F and {e(x,u),e(x,v)}&F for x in U)
 assert e(p,u) in F and e(q,v) in F and e(p,q) not in F
 for W,R in zip(P,z['rotations'],strict=True):planar(17,W,R)
 c=z['nine'];assert len(c)==17 and all(0<=a<9 for a in c) and all(c[a]!=c[b]for a,b in F)
 # If p,q differ and u=v, cross contacts make the latter hue a
 # third distinct hue avoided by every interior vertex. Impossible.
 print('Verified 17/82, page sizes',list(map(len,P)),', rank-seven interior and distinctness transfer',i)
