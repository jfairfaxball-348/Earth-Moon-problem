import itertools as I,json,sys,subprocess,tempfile,hashlib
from collections import Counter
import networkx as nx
N=8
def decode(s):
 a=[0]*8
 for k,(i,j)in enumerate((i,j)for j in range(1,8)for i in range(j)):
  if (ord(s[1+k//6])-63)>>(5-k%6)&1:a[i]|=1<<j;a[j]|=1<<i
 return a
def desc(D):
 G=nx.Graph();G.add_nodes_from(range(8));G.add_edges_from((i,j)for i,j in I.combinations(range(8),2)if D[i]>>j&1)
 return tuple(sorted((len(C),int(len(C)>=3 and all(d==2 for _,d in G.subgraph(C).degree())))for C in nx.connected_components(G)))
def canonical(desc):
 D=[0]*8;start=0
 for n,c in desc:
  for i in range(start,start+n-1):D[i]|=1<<(i+1);D[i+1]|=1<<i
  if c:D[start]|=1<<(start+n-1);D[start+n-1]|=1<<start
  start+=n
 return D
def graph_components(adj,S):
 C=[]
 while S:
  r=S&-S
  while True:
   t=r
   for i in range(8):
    if r>>i&1:r|=adj[i]&S
   if t==r:break
  C.append(r);S^=r
 return C
def gallai(a,S):
 if S.bit_count()<=2:return True
 C=graph_components(a,S)
 if len(C)>1:return all(gallai(a,c)for c in C)
 for u in range(8):
  if S>>u&1:
   C=graph_components(a,S^(1<<u))
   if len(C)>1:return all(gallai(a,c|(1<<u))for c in C)
 d=[(a[v]&S).bit_count()for v in range(8)if S>>v&1]
 return all(x==len(d)-1 for x in d)or(len(d)%2 and all(x==2 for x in d))
def candidates(D):
 a=[255^D[i]^(1<<i)for i in range(8)]
 # K5 core from each induced K7-e found by scanning seven-subsets.
 force=0
 for S in I.combinations(range(8),7):
  missing=[(i,j)for i,j in I.combinations(S,2)if D[i]>>j&1]
  if len(missing)==1:
   u,v=missing[0];force|=sum(1<<i for i in S if i not in (u,v))
 flags=[H for H in range(256)if H&force==force and not any((H>>i&1)and D[i].bit_count()==2 for i in range(8))and gallai(a,255^H)]
 pairs=[(X,Y)for X,Y in I.combinations_with_replacement(flags,2)if all(((X>>i)&1)+((Y>>i)&1)<=2-D[i].bit_count()for i in range(8))]
 return a,pairs
def cnf(d,a):
 H=d['H'];f=[7-a[i].bit_count()+(H>>i&1)for i in range(8)];C=[]
 def b(i,c):return 1+7*i+c
 for i,k in enumerate(f):
  C.extend([-b(i,c)for c in S] for S in I.combinations(range(7),k+1))
  C.extend([b(i,c)for c in S]for S in I.combinations(range(7),8-k))
 for p in d['data']:
  assert len(p)==8 and set(p)==set(range(max(p)+1))
  assert all(p[i]!=p[j]or not(a[i]>>j&1)for i,j in I.combinations(range(8),2))
  C.extend([b(i,P[p[i]])for i in range(8)]for P in I.permutations(range(7),max(p)+1))
 return 'p cnf 56 %d\n'%len(C)+''.join(' '.join(map(str,c))+' 0\n'for c in C)
D={ (tuple(map(tuple,d['desc'])),d['H']):d for l in open('/tmp/terminal8.log')if l.startswith('{')for d in [json.loads(l)] }
geng=subprocess.check_output(['/tmp/nauty2_8_9/geng','-q','-D2','8']).decode().splitlines()
seen=set();res=[];count=Counter()
for g in geng:
 dd=decode(g)
 if not any(dd):continue
 de=desc(dd);a,pairs=candidates(canonical(de))
 relevant=set(x for p in pairs for x in p)
 for H in relevant:
  d=D[de,H];seen.add((de,H));count[d['status']]+=1
  if d['status']!='REDUCIBLE':continue
  s=cnf(d,a)
  with tempfile.TemporaryDirectory()as t:
   f=t+'/x.cnf';p=t+'/x.drat';open(f,'w').write(s)
   r=subprocess.run(['/tmp/cadical-rel-1.7.4/build/cadical','-q',f,p],stdout=subprocess.PIPE);assert r.returncode==20
   r=subprocess.run(['/tmp/drat-trim-master/drat-trim',f,p],stdout=subprocess.PIPE,stderr=subprocess.STDOUT);assert b's VERIFIED'in r.stdout
   print(de,H,hashlib.sha256(s.encode()).hexdigest(),flush=True)
 for X,Y in pairs:
  if D[de,X]['status']!='REDUCIBLE'and D[de,Y]['status']!='REDUCIBLE':
   res.append((de,X,Y))
assert seen==set(D)
print('graphs',len(geng),'flags',count,'survivors',res)
