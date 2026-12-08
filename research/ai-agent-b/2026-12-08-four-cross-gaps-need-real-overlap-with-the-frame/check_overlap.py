import itertools as it,json
from pathlib import Path
def e(u,v):return tuple(sorted((u,v)))
def es(W):return {e(*f)for f in W}
def K(W):return es(it.combinations(W,2))
def hereditary(T,P,E):
 k=len(T);assert P[0]==-1 and all(0<=P[j]<j for j in range(1,k))
 Kids=[[]for _ in T];owned=[set()for _ in T];present=set()
 for j,V in enumerate(T):
  sep=V&T[P[j]]if P[j]>=0 else set();assert V&present==sep
  present|=V
  if j:Kids[P[j]].append(j)
 edge_rem=E.copy()
 for j,V in enumerate(T):
  owned[j]=K(sorted(V))&edge_rem;edge_rem-=owned[j]
 assert not edge_rem
 tab=[None]*k;low=-10**9
 for b in reversed(range(k)):
  V=sorted(T[b]);idx={u:i for i,u in enumerate(V)};p=sorted(T[b]&T[P[b]])if b else [];ptr=[idx[u]for u in p]
  kidmaps=[(j,[idx[u]for u in sorted(T[j]&T[b])])for j in Kids[b]]
  def proj(M,A):return sum(((M>>j)&1)<<q for q,j in enumerate(A))
  fresh=sum(1<<i for i,u in enumerate(V)if u not in p)
  W=[0]*len(V)
  for u,v in owned[b]:W[idx[v]]|=1<<idx[u];W[idx[u]]|=1<<idx[v]
  val=[0]*(1<<len(V));out=[[low]*4 for _ in range(1<<len(p))]
  for m in range(1<<len(V)):
   if m:
    b0=m&-m;i=b0.bit_length()-1;S=m^b0;val[m]=val[S]+(W[i]&S).bit_count()
   f=(fresh&m).bit_count();A=[low]*4;A[min(3,f)]=val[m]-6*f
   for j,J in kidmaps:
    B=tab[j][proj(m,J)];C=[low]*4
    for u in range(4):
     if A[u]<=low:continue
     for v in range(4):
      if B[v]>low:
       w=min(3,u+v);C[w]=max(C[w],A[u]+B[v])
    A=C
   C=out[proj(m,ptr)]
   for u in range(4):C[u]=max(C[u],A[u])
  tab[b]=out
 return tab[0][0]

z=json.loads(Path(__file__).with_name('actual-overlap-30-165.json').read_text());a=z['original']['target'];M={int(u):v for u,v in z['original_map'].items()};F=es(a['edges']);E=es(z['edges'])
assert len(set(M.values()))==30 and len(E)==165
assert all(M[u]!=M[v]for u,v in F) and E=={e(M[u],M[v])for u,v in F}
D=[set(d['donor'])for d in a['arms']]
for body in D:assert len({M[u]for u in body})==len(body) and {M[u]for u in body}&{M[u]for u in range(10)}=={M[0]}
t=z['ten'];assert len(t)==30 and all(t[u]!=t[v]for u,v in E) and max(t)==9
d=hereditary(list(map(set,z['bags'])),z['parents'],E);assert d==[0,-6,-11,-13]
print('actual 30/165 simple quotient, exact-ten proof lifts, inherited Euler -13')
