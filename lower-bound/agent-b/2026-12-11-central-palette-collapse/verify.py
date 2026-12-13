"""Portable exact check of strengthened, native palette-collapse clauses."""
from pathlib import Path
import itertools as I,json
from rotation_replay import verify_pages,edge
DIR=Path(__file__).parent
def K(S):return set(I.combinations(sorted(S),2))
def proper(E,c):return all(c[u]!=c[v] for u,v in E)
def parts(V):
 if not V:
  yield ();return
 u,*W=V
 for X in parts(W):
  yield ((u,),)+X
  for j,A in enumerate(X):
   yield X[:j]+(tuple(sorted((u,*A))),)+X[j+1:]
def clique_floor(U,E):
 return max(k for k in range(1,7)if any(K(X)<=E for X in I.combinations(U,k)))
def verify(D):
 assert D['n']==26
 P=verify_pages(D);E=set.union(*P)
 a,q=0,1;U=[list(range(2+8*i,8+8*i)) for i in range(3)]
 p=[8+8*i for i in range(3)];s=[x+1 for x in p]
 H=list(map(lambda z:set(map(tuple,z)),D['holes']))
 assert all(H[i]<=K(u)for i,u in enumerate(U))
 F={(a,q)}|K(p)|K(s)
 for i,u in enumerate(U):
  F|=(K(u)-H[i])|{edge(v,w)for v in u for w in (a,q,p[i],s[i])}
  F|={edge(q,p[i]),edge(p[i],s[i]),edge(a,s[i])}
 assert E==F
 assert proper(E,D['word']) and set(D['word'])==set(range(D['chi']))
 rank=[clique_floor(u,E)for u in U]
 if D['chi']==7:assert min(rank)>=3
 if D['chi']==8:assert min(rank)>=4 or sum(r>=5 for r in rank)>=2
 if D['chi']==9:assert min(rank)>=5
 # In a six-word (four anonymous colours), each rank >=3 row would
 # need p=a or s=q. Likewise 7 with floor >=4, or 8 with floor >=5.
 # Three rows cannot fit in two anchor hues on the actual rail triangles.
 # Alternative: two floor-5 rows in seven would BOTH need both anchor hues.
 # In nine, zero collapses gives six distinct body hues in each row,
 # so exactly the same two-rail capacity excludes the zero state.
 C=[[X for X in parts(u)if set().union(*(K(B)for B in X))<=H[i]]for i,u in enumerate(U)]
 count=0
 for XX in I.product(*C):
  b=next((i for i,X in enumerate(XX)if len(X)<6),None)
  if b is None:continue
  c=[None]*26;c[a],c[q]=0,1
  for i,x,y in ((b,2,3),((b+1)%3,0,4),((b+2)%3,5,1)):
   c[p[i]],c[s[i]]=x,y
   avail=sorted(set(range(9))-{0,1,x,y})
   assert len(avail)>=len(XX[i])
   for col,B in zip(avail,XX[i]):
    for u in B:c[u]=col
  assert proper(E,c)
  for i,u in enumerate(U):
   assert all((c[x]==c[y])==any(x in B and y in B for B in XX[i])for x,y in K(u))
  count+=1
 assert count==D['modes']
 print(D['profile'],f"26/{len(E)}",list(map(len,P)),f"chi={D['chi']}",count,'nine-colour palette patterns', 'clique floors',rank)
if __name__=='__main__':
 for D in json.loads((DIR/'drawings.json').read_text()):verify(D)
