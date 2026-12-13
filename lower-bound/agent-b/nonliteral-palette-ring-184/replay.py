"""Pure reconstruction, rank and exact induced Euler verification."""
import itertools as I,json
from pathlib import Path
NEG=-10**8
def e(a,b):return tuple(sorted((a,b)))
def table(bound,private,owned,edges):
 V=list(bound)+list(private);J={v:i for i,v in enumerate(V)}
 assert len(J)==len(V)
 q=1<<len(bound);l=len(private)
 pm=[((1<<J[u])|(1<<J[v]))for u,v in edges]
 om=sum(1<<J[u]for u in owned)
 A=[0]*(q<<l);V0=[0]*(q<<l);Z=[[NEG]*4 for _ in range(q)]
 adj=[0]*len(V)
 for u,v in edges:
  a,b=J[u],J[v];adj[a]|=1<<b;adj[b]|=1<<a
 for i in range(q<<l):
  if i:
   z=i&-i;j=z.bit_length()-1;k=i^z
   A[i]=A[k]+(adj[j]&k).bit_count();V0[i]=V0[k]+int(bool(om&z))
  j=i&(q-1);k=min(3,V0[i]);t=A[i]-6*V0[i]
  if t>Z[j][k]:Z[j][k]=t
 return Z
def tr(A,B):
 C=[(0,0,0,0)]*8
 out=[[NEG]*4 for _ in range(8)]
 for j in range(8):
  if max(A[j])==NEG:continue
  for k in range(8):
   F=B[j|k<<3]
   if max(F)==NEG:continue
   for p in range(4):
    if A[j][p]==NEG:continue
    for q in range(4):
     if F[q]==NEG:continue
     r=min(3,p+q);out[k][r]=max(out[k][r],A[j][p]+F[q])
 return out
def addmax(A,B):
 return max((A[p]+B[q]for p in range(4)for q in range(4)if p+q>=3),default=NEG)
def pairs(V):return set(I.combinations(sorted(V),2))
def join(A,B):return {e(a,b)for a in A for b in B}
def cap_check(d):
 B=d['bank'];Z=d['z'];Q=d['z_clique'];R=d['z_rim'];A,O=d['groups'];P=d['probes']
 assert len(B)==3 and len(Q)==2 and len(R)==5 and set(Z)==set(Q+R)
 assert len(set(B+Q+R+A+O+P))==d['n']
 E=pairs(B)|pairs(Q)|{e(R[i],R[(i+1)%5])for i in range(5)}|join(Q,R)|join(B+P,Z)|pairs(P)|pairs(A)|pairs(O)|join(B,A+O)
 assert E==set(map(tuple,d['edges']))
 return E
def parse(D):
 d=D['candidate'];n=d['n'];c=d['c'];S=D['selector'];p=d['marks']
 mats=[{int(k):v for k,v in m.items()}for m in d['caps']]
 sels=[{int(k):v for k,v in m.items()}for m in d['selectors']]
 assert len(mats)==c and len(sels)==c+1 and len(p)==4
 rr=[m[11]for m in sels[:-1]];root=sels[-1][11]
 E=set();A=[];B=[];groups=[]
 for j,M in enumerate(mats):
  C=D['large']if j in p else D['small'];T=cap_check(C)
  assert M[C['probes'][0]]==rr[(j-1)%c] and M[C['probes'][1]]==rr[j]
  U=[[M[u]for u in q]for q in C['groups']]
  groups.append(U);X=[rr[(j-1)%c],*U[0][:2],rr[j],*U[1]]
  if j in p:
   assert X[0]==root and len(U[0])==3;X.append(U[0][2])
  W=[M[u]for u in range(C['n'])if M[u]not in X]
  K={e(M[a],M[b])for a,b in T}
  A.append((X,W,(set(X)|set(W))-{rr[j],rr[(j-1)%c]},K-E));E|=K
 assert all(len(set(x))==len(x)for x,*_ in A)
 # Each flag is attached to exactly one selector, even though four probe
 # labels are identified. The at-most-one count uses flags, not probe sites.
 for j,M in enumerate(sels):
  z=M[11];names=[M[u]for u in S['names']]
  if j<c:
   a,b=groups[j][1];u,v=groups[(j+1)%c][0][:2]
   assert names==[a,u,b,v]
   X=[z,a,b,u,v]
  else:
   assert z==root and names==[groups[i][0][2]for i in p];X=[z,*names]
  W=[M[u]for u in range(11)if u not in S['names']]
  K={e(M[a],M[b])for a,b in S['edges']}
  take=set(W)|(set([z])if j==c or z!=root else set())
  B.append((X,W,take,K-E));E|=K
 joined={u for f in E for u in f};assert joined==set(range(n))
 F={f for a in A+B for f in a[3]};assert F==E
 assert sum(len(a[3])for a in A+B)==len(E)
 assert {u for a in A+B for u in a[2]}==joined
 assert sum(len(a[2])for a in A+B)==n
 return A,B,root,rr,p,E
def exact(A,B,root,rr,marks):
 c=len(A)
 AT=[table(*a)for a in A]
 ST=[]
 for (X,W,P,E)in B[:-1]:
  Z=table(X,W,P,E)
  ST.append([Z[x|((y>>1)<<3)]if (x&1)==(y&1)else[NEG]*4 for y in range(8)for x in range(8)])
 Extra=table(*B[-1])
 Max=NEG
 for env in range(32):
  rb=env&1;mb={j:(env>>(k+1))&1 for k,j in enumerate(marks)}
  for v in range(8):
   if rr[-1]==root and (v&1)!=rb:continue
   X=[[NEG]*4 for _ in range(8)];X[v][0]=0
   for j,Q in enumerate(AT):
    b=mb.get(j,0)
    X=tr(X,Q[b*64:(b+1)*64]);X=tr(X,ST[j])
    if rr[j]==root:
     for u in range(8):
      if (u&1)!=rb:X[u]=[NEG]*4
   Max=max(Max,addmax(X[v],Extra[env]))
 return Max
def main():
 D=json.loads(Path(__file__).with_name('graph.json').read_text())
 d=D['candidate'];n=d['n'];A,B,root,rr,marks,E=parse(D)
 assert n==184 and len(E)==1065
 w=d['word10'];assert len(w)==n and set(w)==set(range(10))and all(w[a]!=w[b]for a,b in E)
 Z=[set()for _ in range(n)]
 for a,b in E:Z[a].add(b);Z[b].add(a)
 assert min(len(Z[a]&Z[b])for a,b in E)>=3
 m=exact(A,B,root,rr,marks)
 print(n,len(E),'proper10 and cap contradiction; exact max induced score',m)
if __name__=='__main__':main()
