import itertools as I,subprocess,collections,sys,json
import networkx as nx
N=9;FULL=(1<<N)-1
def decode(s):
 a=[0]*N
 for k,(i,j)in enumerate((i,j)for j in range(1,N)for i in range(j)):
  if (ord(s[1+k//6])-63)>>(5-k%6)&1:a[i]|=1<<j;a[j]|=1<<i
 return a
def comps(a,S):
 while S:
  R=S&-S
  while True:
   x=R
   for u in range(N):
    if R>>u&1:R|=a[u]&S
   if x==R:break
  yield R;S^=R
def gallai(a,S):
 if S.bit_count()<=2:return True
 C=list(comps(a,S))
 if len(C)>1:return all(gallai(a,x)for x in C)
 for u in range(N):
  if S>>u&1:
   C=list(comps(a,S^(1<<u)))
   if len(C)>1:return all(gallai(a,x|(1<<u))for x in C)
 d=[(a[u]&S).bit_count()for u in range(N)if S>>u&1]
 return all(x==len(d)-1 for x in d)or(len(d)%2 and all(x==2 for x in d))
def cl(a,k):
 return [S for S in range(1<<N)if S.bit_count()==k and all((a[u]&S).bit_count()==k-1 for u in range(N)if S>>u&1)]
def main():
 G=subprocess.check_output(['/tmp/nauty2_8_9/geng','-q','-D3','9']).decode().splitlines()
 count=collections.Counter();out=[]
 for name in G:
  D=decode(name);a=[FULL^D[i]^(1<<i)for i in range(N)]
  if cl(a,8):count['K8']+=1;continue
  Ks=cl(a,7)
  if any(sum((a[v]&K).bit_count()>=5 for v in range(N)if not(K>>v&1))>=2 for K in Ks):count['heavy']+=1;continue
  force=0;prohibit=0;bothnot=0
  for v in range(N):
   d=a[v].bit_count()
   if d==8:force|=1<<v
   if d==5:prohibit|=1<<v
   if d==6:bothnot|=1<<v
  # K8-e and K7-e forces core high in each member.
  for u,v in I.combinations(range(N),2):
   if not(D[u]>>v&1):continue
   X=a[u]&a[v]
   for S in I.combinations([i for i in range(N)if X>>i&1],5):
    if all(a[i]>>j&1 for i,j in I.combinations(S,2)):force|=sum(1<<i for i in S)
  if force&prohibit:count['flags']+=1;continue
  flags=[H for H in range(1<<N)if H&force==force and not(H&prohibit)and gallai(a,FULL^H)]
  pairs=[(X,Y)for X,Y in I.combinations_with_replacement(flags,2)if not(X&Y&bothnot)]
  if not pairs:count['nopair']+=1;continue
  # canonical each flag under D automorphisms.
  g=nx.Graph();g.add_nodes_from(range(N));g.add_edges_from((u,v)for u,v in I.combinations(range(N),2)if D[u]>>v&1)
  autos=[tuple(p[u]for u in range(N))for p in nx.algorithms.isomorphism.GraphMatcher(g,g).isomorphisms_iter()]
  def canon(H):return min(sum(1<<p[u]for u in range(N)if H>>u&1)for p in autos)
  Ps=sorted(set(tuple(sorted((canon(X),canon(Y))))for X,Y in pairs));Hs=sorted(set(x for p in Ps for x in p))
  count['graphs']+=1;count['flags_orbit']+=len(Hs);count['pair_orbit_superset']+=len(Ps)
  out.append(dict(g=name,H=Hs,P=Ps))
 print('total',len(G),count,file=sys.stderr,flush=True)
 for d in out:print(json.dumps(d))
if __name__=='__main__':main()
