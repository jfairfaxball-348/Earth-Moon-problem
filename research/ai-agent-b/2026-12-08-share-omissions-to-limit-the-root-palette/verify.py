from pathlib import Path
from itertools import combinations,product
import json
D=Path(__file__).with_name('three.json').parent
def E(rows):
 s={tuple(sorted(q))for q in rows};assert len(s)==len(rows)and all(u<v for u,v in s);return s
def joinrot(n,W,R):
 assert len(R)==n
 A=[set()for _ in range(n)]
 for u,v in W:
  assert 0<=u<v<n;A[u].add(v);A[v].add(u)
 for S,L in zip(A,R):assert set(L)==S and len(L)==len(S)
 V=set(range(n))
 while V:
  u=V.pop();S={u};A0=[u]
  while A0:
   v=A0.pop()
   for x in A[v]&V:V.remove(x);A0.append(x);S.add(x)
  D={(u,v)for u in S for v in A[u]};m=len(D)//2
  if not m:continue
  f=0
  while D:
   a=min(D);t=a;f+=1
   while True:
    D.remove(t);u,v=t;R0=R[v];t=(v,R0[(R0.index(u)-1)%len(R0)])
    if t==a:break
  assert len(S)-m+f==2
def verify(z,r):
 S=z['source'];assert S['n']==12 and S['apex']==11
 a,b=S['omitted'];h=tuple(sorted((a,b)))
 P=list(map(E,S['pages']));assert [len(W)for W in P]==[30,29] and h in P[0] and h not in P[1] and not P[0]&P[1]
 for T,R in zip(P,S['seam_rotations']):joinrot(12,T|{h},R)
 U=P[0]|P[1];K=set(combinations(range(11),2))
 C=K-U;V={v for W in C for v in W}
 assert len(C)==len(V)==5 and all(sum(v in W for W in C)==2 for v in V)
 assert ((a in V) != (b in V))
 assert {u for u in range(11)if (u,11)not in U}=={a,b}
 # K6 joined to the complement of a pentagon (another pentagon)
 # needs 6+3=9; the probe can only use the colours of a or b.
 n=z['n']; assert n==10*r+2
 M=z['maps'];assert len(M)==r and all(len(m)==len(set(m))==12 for m in M)
 assert all((m[a],m[b])==(0,1)for m in M) and z['seam']==[0,1]
 assert all(set(A)&set(B)=={0,1}for A,B in combinations(M,2))
 assert set.union(*(set(m)for m in M))==set(range(n))
 Q=list(map(E,z['pages']));assert len(Q)==2 and not Q[0]&Q[1] and len(Q[0]|Q[1])==58*r+1
 for j,(X,R)in enumerate(zip(Q,z['rotations'])):
  assert X=={tuple(sorted((m[u],m[v])))for m in M for u,v in P[j]}
  joinrot(n,X,R)
 ports=z['root'];assert ports==[m[11]for m in M] and len(set(ports))==r
 F=z['all_binary_assignments']
 assert set(F)=={''.join(k)for k in product('01',repeat=r)}
 for k,w in F.items():
  assert len(w)==n and set(w)<=set(range(9))and all(w[u]!=w[v]for u,v in Q[0]|Q[1])
  assert w[:2]==[0,1] and ''.join(str(w[v])for v in ports)==k
 print('VERIFIED',n,len(Q[0]|Q[1]),list(map(len,Q)),'exact nine and two-hue root table',r,len(F))
for f,k in [('three.json',3),('four.json',4)]:verify(json.loads((D/f).read_text()),k)
