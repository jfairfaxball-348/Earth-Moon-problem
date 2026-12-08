"""Regenerate the static necessary-condition masters and replay the supplied binary DRAT."""
import collections as co,gzip,itertools as it,json,subprocess,sys,tempfile
from pathlib import Path
import networkx as nx
from pysat.card import CardEnc,EncType
from pysat.formula import IDPool,CNF
def e(u,v):return tuple(sorted((u,v)))

def K(V):return set(it.combinations(sorted(V),2))

def gr(n,F):
 G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(F);return G

def cnf_necessary(n,E,small,atlas):
 I=IDPool();X={f:I.id(f)for f in sorted(E)};Q=[];cs=0
 for j in (0,1):
  s=1-2*j
  for V in [set(range(n)),*small]:
   W=sorted(E&K(V));m=3*len(V)-6
   if len(W)>m:Q+=CardEnc.atmost([s*X[f]for f in W],m,vpool=I,encoding=EncType.seqcounter).clauses
  for C,u,v in atlas:
   A=set(range(n))-(C-{u});d={x:I.id()for x in sorted(A)};Q.extend([[d[v]],[-d[u]]]);cs+=1
   for f in sorted(K(A)&E):
    x,y=f;l=s*X[f];Q.extend([[-l,-d[x],d[y]],[-l,d[x],-d[y]]])
 Q.append([X[min(E)]])
 return Q,X,cs

def cuts(n,E):
 G=gr(n,E);D={v:set(G[v])for v in G};A=[]
 for B in nx.find_cliques(G):
  if len(B)!=8:continue
  U=set(B)
  for v in set(G)-U:
   if len(U-D[v])==1:
    u,=U-D[v];A.append((U,u,v))
 return A

def E(V):return {e(*f)for f in V}

def regenerate(z):
 C=co.Counter()
 n=z['n'];F=E(z['edges']);cap=3*n-6;deficit=2*cap-len(F);D=gr(n,F)
 Q,X,c=cnf_necessary(n,F,[set(v)for v in z['bags']],cuts(n,F));I=IDPool(start_from=1+max(abs(t)for W in Q for t in W));base=z['native']['pages'];C['actual_C_return_constraints']+=c
 Tri={f:[{f,e(f[0],w),e(f[1],w)}for w in sorted(set(D[f[0]])&set(D[f[1]]))]for f in F}
 opt={};ghosts={0:{},1:{}}
 if deficit==0:
  bags=list(map(set,z['bags']))
  for i,t in enumerate(z['parents']):
   if t<0:continue
   Z=bags[i]&bags[t]
   if nx.is_connected(D.subgraph(set(D)-Z)):continue
   cy={frozenset(E(zip(U,U[1:]+U[:1])))for U in nx.simple_cycles(D.subgraph(Z))}
   pairs=[(L,R)for L,R in it.permutations(cy,2)if not L&R]
   mode=[]
   for L,R in sorted(pairs,key=lambda W:(sorted(W[0]),sorted(W[1]))):
    b=I.id();mode.append(b)
    Q.extend([[-b,X[f]]for f in sorted(L)])
    Q.extend([[-b,-X[f]]for f in sorted(R)])
   Q.append(mode);C['actual_disjoint_separator_cycle_pairs']+=len(mode)
  K4={2,6,35,44};assert K(K4)<=F
  # The two shared donor separators have unique disjoint-cycle pairs.
  # Their seam triangles put (2,6),(2,35),(6,35),(2,44),(6,44)
  # on one layer. The cross edge (35,44) has precisely these
  # two facial support choices and must be on that layer too.
  assert set(D[35])&set(D[44])=={2,6}
  cand=[]
  for S,twin in [({0,2,3,6,35},35),({1,2,3,6,44},44)]:
   assert not nx.is_connected(D.subgraph(set(D)-S))
   cycles={frozenset(E(zip(U,U[1:]+U[:1])))for U in nx.simple_cycles(D.subgraph(S))}
   pairs={frozenset((L,R))for L,R in it.combinations(cycles,2)if not L&R}
   assert len(pairs)==1
   two=next(iter(pairs));assert frozenset({(2,6),e(2,twin),e(6,twin)}) in two
   cand.extend(two)
  q0=X[2,6]
  for f in K(K4)-{(2,6)}:Q.extend([[-q0,X[f]],[q0,-X[f]]])
  # Any connected component off this K4 on its own layer must
  # miss one K4 label, otherwise contracting it yields a K5 minor.
  outside=sorted(set(D)-K4);Y={(v,w):I.id(('omitK4',v,w))for v in outside for w in sorted(K4)}
  for v in outside:
   Q+=CardEnc.equals([Y[v,w]for w in sorted(K4)],1,vpool=I,encoding=EncType.pairwise).clauses
   for w in set(D[v])&K4:
    f=e(v,w);x=X[f];y=Y[v,w]
    Q.extend([[-q0,-x,-y],[q0,x,-y]])
  for f in sorted(F&K(outside)):
   u,v=f;x=X[f]
   for w in sorted(K4):
    y,z1=Y[u,w],Y[v,w]
    Q.extend([[-q0,-x,-y,z1],[-q0,-x,y,-z1],[q0,x,-y,z1],[q0,x,y,-z1]])
  for f,L in Tri.items():
   if len(L)==2:
    A=set.union(*L)-{f}
    for h in sorted(A):Q.extend([[-X[f],X[h]],[X[f],-X[h]]])
    C['two_support_forced_same_sheet_edges']+=len(A)
   for j in range(2):
    s=1-2*j;R=[]
    for L0 in L:
     y=I.id((j,tuple(sorted(L0))));R.append(y);Q.extend([[-y,s*X[g]]for g in sorted(L0)])
    Q.extend([[-s*X[f],*W]for W in CardEnc.atleast(R,2,vpool=I,encoding=EncType.seqcounter).clauses])
    Q+=CardEnc.atmost(R,2,vpool=I,encoding=EncType.seqcounter).clauses
 else:
  assert deficit==2
  zero=[e0 for e0,T0 in Tri.items()if not T0];assert len(zero)==1
  f=zero[0];u,v=f;assert Q.pop()==[X[min(F)]]
  Q.append([-X[f]]);Q+=CardEnc.equals(sorted(X.values()),cap,vpool=I,encoding=EncType.seqcounter).clauses
  # 130 edges are either near-triangulated with two quads
  # straddling f, or one pendant f attached to a triangulation.
  leaf=[I.id(('leaf',x))for x in f];m=I.id('two-quads')
  Q+=CardEnc.equals([*leaf,m],1,vpool=I,encoding=EncType.pairwise).clauses
  for w,k in zip(f,leaf,strict=True):
   Q.extend([[-k,X[e(w,y)]]for y in sorted(D[w])if e(w,y)!=f])
  cycles=[];label={}
  for p,q in it.product(sorted(set(D[u])-{v}),sorted(set(D[v])-{u})):
   if p==q or e(p,q)not in F:continue
   H={(u,v), e(u,p),e(p,q),e(q,v)};x=I.id(('quad',p,q));cycles.append(x);label[x]=(p,q)
   Q.extend([[-x,-X[h]]for h in sorted(H)])
   V=[]
   for h in (e(u,q),e(v,p)):
    k=I.id(('add',x,h));opt[k]=h;V.append(k)
    Q.append([-k,x])
    if h in F:Q.append([-k,X[h]])
   Q.append([-x,*V]);Q+=CardEnc.atmost(V,1,vpool=I,encoding=EncType.pairwise).clauses
   Q.append([-x,m])
  for R in (CardEnc.atleast(cycles,2,vpool=I,encoding=EncType.seqcounter).clauses if len(cycles)>=2 else [[]]):Q.append([-m,*R])
  Q+=CardEnc.atmost(cycles,2,vpool=I,encoding=EncType.seqcounter).clauses
  for l,r0 in it.combinations(cycles,2):
   p,q=label[l];p0,q0=label[r0]
   if p==p0:Q.extend([[-l,-r0,X[e(u,w)]]for w in sorted(set(D[u])-{p,v})])
   if q==q0:Q.extend([[-l,-r0,X[e(v,w)]]for w in sorted(set(D[v])-{q,u})])
  for k,j in it.combinations(opt,2):
   if opt[k]==opt[j]:Q.append([-k,-j])
  C['literal_bridge_quad_options']+=len(cycles)
 assert all(z['ten'][u]!=z['ten'][v] for u,v in F)
 return Q

if __name__=='__main__':
 home=Path(__file__).resolve().parent
 checker=sys.argv[1] if len(sys.argv)>1 else 'drat-trim'
 source=json.load(gzip.open(home/'labelled-targets.json.gz','rt'))
 for z in source:
  m=len(z['edges']);Q=regenerate(z);assert len(Q)=={262:182962,264:150675}[m]
  with tempfile.TemporaryDirectory() as root:
   p=Path(root)/'placement.cnf';CNF(from_clauses=Q).to_file(str(p))
   done=subprocess.run([checker,str(p),str(home/f'placement-{m}.drat')],text=True,capture_output=True,check=True)
   assert 's VERIFIED' in done.stdout,done.stdout+done.stderr
   print(f'Verified: original labelled 46/{m}, {len(Q)} necessary clauses, binary DRAT')
