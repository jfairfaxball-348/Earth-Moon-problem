"""Independent replay of ordinary colour profiles and the two sphere drawings."""
import itertools as I,json
from collections import Counter
from pathlib import Path
from rotation_replay import verify_pages
D=Path(__file__).parent
def edge(u,v):return tuple(sorted((u,v)))
def pairs(X):return {edge(u,v)for u,v in I.combinations(X,2)}
def norm(W):
 c={}
 return tuple(c.setdefault(v,len(c))for v in W)
def check(d):
 n=d['n'];P=[{tuple(e)for e in p}for p in d['pages']]
 assert not P[0]&P[1]
 assert verify_pages(d)==set.union(*P)
 w=d['word9'];F=P[0]|P[1]
 assert len(w)==n and set(w)<=set(range(9)) and all(w[u]!=w[v]for u,v in F)
 return P,F
def local(V,F,K):
 # Assign eight fixed clique colours. This exactly quotients all global colour renamings.
 assert pairs(K)<=F
 A={v:i for i,v in enumerate(sorted(K))};N={u:{v for v in V-{u} if edge(u,v)in F}for u in V}
 def rec(R):
  if not R:
   yield A.copy();return
  options={u:set(range(9))-{A[v]for v in N[u]if v in A}for u in R}
  u=min(R,key=lambda u:len(options[u]))
  for c in sorted(options[u]):
   A[u]=c;yield from rec(R-{u});del A[u]
 return rec(V-set(K))
def connected(V,F):
 S=set(V);out=[]
 while S:
  z={S.pop()};Q=list(z)
  for u in Q:
   L={v for v in S if edge(u,v)in F};Q.extend(sorted(L));z|=L;S-=L
  out.append(z)
 return out
def match(L):
 L=sorted(L,key=len)
 def rec(k,s):
  if k==len(L):return True
  return any(rec(k+1,s|{c})for c in L[k]-s)
 return rec(0,set())
def annulus(d,old):
 P,F=check(d);B,F0=check(old)
 V=set(range(8,d['n']));Q=set(range(8));r=old['shared'];ports=[tuple(x)for x in old['old_ports']]
 M=[{int(u):v for u,v in m.items()}for m in old['maps']];S=[set(m.values())for m in M]
 assert S[0]&S[1]=={r} and S[0]|S[1]==V
 assert pairs(Q)<=F and {e for e in F if e[0]<8}=={e for e in F0 if e[0]<8}
 assert all(any({u,v}<=Z for Z in S) for u,v in F&pairs(V))
 counts=[]; source_shapes=[]
 for j,Z in enumerate(S):
  W=list(local(Z,F&pairs(Z),[M[j][x]for x in d['local_frames'][j]]));a,b=ports[j]
  source_shapes.append({norm([w[a],w[b],w[r]])for w in W})
  counts.append((sum(w[r] not in (w[a],w[b])for w in W),len(W),sum(8 not in w.values()for w in W)))
 assert counts==[tuple(x)for x in d['branches']]
 profiles=[]
 for w in I.product(range(5),repeat=5):
  if norm(w)!=w or w[0]==w[1] or w[2]==w[3]:continue
  if norm([w[0],w[1],w[4]])not in source_shapes[0]:continue
  if norm([w[2],w[3],w[4]])not in source_shapes[1]:continue
  if {w[0],w[1]}!={w[2],w[3]}:profiles.append(w)
 assert len(profiles)==21
 M0=[]
 for p in P:
  components=connected(V,p&pairs(V))
  M0.append([{u for u,v in p if u in Q and v in C}for C in components])
 assert max(len(x|y)for x in M0[0]for y in M0[1])==d['maximum_component_row_cover']
 print(d['n'],len(F),'local escape/total/8 counts:',counts,'maximum paired component cover',d['maximum_component_row_cover'],'pin patterns',len(profiles))
def three(d):
 P,F=check(d);ports=[tuple(e)for e in d['ports']];a=0;L=[]
 for s,p in zip(d['groups'],ports):
  for v in range(a,a+s):
   assert {x for x in range(8,d['n'])if edge(v,x)in F}==set(p)
  L.extend([p]*s);a+=s
 assert a==8 and pairs(range(8))<=F and set(ports)<=F and F&pairs(range(8,d['n']))==set(ports)
 U=set(range(9));vertices=list(range(8,d['n']));G=[]
 for w0 in I.product(range(len(vertices)),repeat=len(vertices)):
  if norm(w0)!=w0:continue
  w=dict(zip(vertices,w0))
  if any(w[a]==w[b]for a,b in ports):continue
  old=[{w[x]for x in p}for p in L]; lists=[U-C for C in old]
  possible=match(lists)
  assert possible==(len({frozenset(C)for C in old})>1)
  if not possible:continue
  common=set.intersection(*old)
  unused={h for h in U if match([L-{h}for L in lists])}
  seven=[set(C)for C,k in Counter(map(frozenset,old)).items()if k==7]
  assert unused==set.intersection(common or U,*seven)
  G.append(w0)
 print(d['n'],len(F),d['layout'],d['groups'],'legal extending old profiles',len(G))
def mount(d):
 P,F=check(d);B,E=check(d['gate'])
 n=d['n'];r=d['shared_root'];b=d['common_b'];assert n==44 and len(F)==220
 D=[set()for _ in range(2)]
 M=[{int(i):v for i,v in J.items()}for J in d['maps']]
 A=[set(m.values())for m in M]
 assert A[0]&A[1]=={r,b} and A[0]&A[2]==A[1]&A[2]=={r}
 assert (len(A[0]),len(A[1]),len(A[2]))==(13,13,13)
 statuses=[]
 owners=[int(tuple(p)in B[1])for p in d['gate']['ports']]
 assert owners[0]==owners[1]!=owners[2]
 for p in range(2):D[p]|=B[p]
 for i,(z,m,(u,v,x))in enumerate(zip(d['parts'],M,d['roles'])):
  A0=[{tuple(e)for e in p}for p in z['pages']]
  verify_pages({'n':z['n'],'pages':z['pages'],'rot':z['rot']})
  j0=next(j for j,p in enumerate(A0)if edge(u,v)in p)
  assert all(x not in e for e in A0[j0]) and all(u not in e for e in A0[j0^1])
  assert m[x]==r and {m[u],m[v]}==set(d['gate']['ports'][i])
  if i!=2:assert m[v]==b and edge(v,x)in A0[j0^1]
  W=list(local(set(m),A0[0]|A0[1],z['frame']))
  assert all(8 in w.values()for w in W)
  statuses.append({norm([w[u],w[v],w[x]])for w in W})
  for p in range(2):D[owners[i]^j0^p]|={edge(m[x],m[y])for x,y in A0[p]}
 assert D==P
 assert statuses[0]==statuses[1]=={(0,1,0),(0,1,2)} and statuses[2]=={(0,1,0),(0,1,1),(0,1,2)}
 print(n,len(F),d['gate']['groups'],'two actually shared labels and common edge; third shares real root, proper nine')
if __name__=='__main__':
 data=json.loads((D/'charts.json').read_text())
 for d in data['tuning']:annulus(d,data['original'])
 for d in data['three']:three(d)
 for d in data['mounts']:mount(d)
