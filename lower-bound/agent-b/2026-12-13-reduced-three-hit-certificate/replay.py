"""Reconstruct all mathematical premises of a 26/133 split refutation."""
from itertools import combinations,product
from pathlib import Path
from base64 import b85decode
from gzip import decompress
import json,sys,subprocess
from pysat.formula import IDPool,CNF
from pysat.solvers import Glucose4
from pysat.card import CardEnc,EncType
import networkx as nx
def ee(a,b):return tuple(sorted((a,b)))
def masks(D):
 return [(set(m.values()),[m[9],m[10]]) for row in D['maps'] for m in [dict(row)]]
def paths(G,s,t,X):
 B={s:s};Q=[s]
 for u in Q:
  for w in G[u]:
   if w in X or w in B:continue
   B[w]=u
   if w==t:return True
   Q.append(w)
 return False
def build(D):
 n=D['n'];E={tuple(e)for e in D['edges']};I=IDPool();M=masks(D);A=set(D['anchors'])
 name='default'
 B={e:I.id(e)for e in sorted(E)};M=masks(D);A=set(D['anchors'])
 F=[];caps=set();N=[set(range(n)),A]
 for X,W in M:
  N.extend([X,X|A]);N.extend(X-{k}for k in X)
  S=X-set(W)-{0,1};N.extend([S|{0,1},S|set(W)])
  for Z in [S|{0,1},S|set(W),A]:
   N.extend(set(q)for q in combinations(sorted(Z),5))
 for i,j in combinations(M,2):N.extend([i[0]|j[0],i[0]|j[0]|A])
 for X in N:
  t=frozenset(X)
  if t in caps:continue
  caps.add(t);cap=3*len(X)-6
  L=[v for (a,b),v in B.items()if a in X and b in X]
  if len(L)>cap:
   for h in (1,-1):F.extend(CardEnc.atmost([h*v for v in L],cap,vpool=I,encoding=EncType.seqcounter).clauses)
 R={};H={};ownv={a:i for i,(_,p)in enumerate(M)for a in p}
 for V,W in M:
  ES={e:v for e,v in B.items()if set(e)<=V}
  for a,q,j in product(W,(0,1),(0,1)):
   z=R[a,q,j]=I.id();U=V-{1-q}-set(D.get("shared_old",[]));X={u:I.id()for u in U}
   F.extend([[z,X[a]],[z,-X[q]]])
   h=1-2*j
   for e,t in ES.items():
    u,v=e
    if u in U and v in U:F.extend([[z,-h*t,-X[u],X[v]],[z,-h*t,X[u],-X[v]]])
  if name=="default":
   for a,q in product(W,(0,1)):F.append([R[a,q,0],R[a,q,1]])
 # Via direct anchor cross-edges, external reachable relations at each
 # panel are a partial matching, even combining different pages.
 for a,q in product(A,(0,1)):
  z=H[a,q]=I.id()
  for b in A:
   if ownv[a]==ownv[b]:continue
   t=B[ee(a,b)]
   for j in (0,1):F.append([-(1-2*j)*t,-R[b,q,j],z])
 for _,W in M:
  for a in W:F.append([-H[a,0],-H[a,1]])
  for q in (0,1):F.append([-H[W[0],q],-H[W[1],q]])
 # The real outlet edge breaks sheet symmetry.
 F.append([B[0,1]])

 return F,B,M
def packed(p):
 files=sorted(P.glob(p+'-*.b85'))
 assert files,p
 return decompress(b85decode(''.join(''.join(f.read_text().split())for f in files)))
def main(drat,output):
 D=json.loads((P/'graph.json').read_text());E={tuple(e)for e in D['edges']};n=D['n']
 F,B,M=build(D)
 data=json.loads(packed('data'));cuts=data['cuts'];count={};cut_clauses=[]
 seen=set()
 for k,j,W0 in cuts:
  W={tuple(f)for f in W0};assert W and len(W)==len(W0)and W<=E and j in (0,1)
  tag=j,tuple(sorted(W));assert tag not in seen;seen.add(tag)
  if k in ('Kuratowski','initial K33'):
   assert not nx.check_planarity(nx.Graph(sorted(W)))[0]
  else:
   assert k in ('external row','external column')
   A=[[]for _ in range(n)]
   for u,v in W:A[u].append(v);A[v].append(u)
   if k=='external row':
    assert any(paths(A,a,0,X-{a,0})and paths(A,a,1,X-{a,1})for X,H in M for a in H)
   else:
    assert any(paths(A,q,H[0],X-{q,H[0]})and paths(A,q,H[1],X-{q,H[1]})for X,H in M for q in (0,1))
  count[k]=count.get(k,0)+1
  cut_clauses.append([(2*j-1)*B[x]for x in sorted(W)])
 print('Verified literal cut hypotheses',count,flush=True)
 out=Path(output);out.mkdir(exist_ok=True,parents=True)

 indices=data['premises'];assert len(indices)==data['core_count']
 assert all(-len(cut_clauses)<=i<len(F)for i in indices)
 core=[F[i]if i>=0 else cut_clauses[-1-i]for i in indices]
 model=out/'model.cnf';CNF(from_clauses=core).to_file(str(model))
 proof=out/'proof.drat'
 print('Generating DRAT proof of the checked core',len(core),flush=True)
 with Glucose4(bootstrap_with=core,with_proof=True)as s:
  assert s.solve() is False
  lines=s.get_proof();assert lines and lines[-1].strip()=='0'
 proof.write_text('\n'.join(lines)+'\n')
 r=subprocess.run([str(Path(drat).resolve()),str(model),str(proof),'-w'],capture_output=True,text=True)
 print(r.stdout)
 assert 's VERIFIED'in r.stdout
 print('Nonbiplanarity verified on the complete labelled 26/133 graph.')
P=Path(__file__).resolve().parent
if __name__=='__main__':main(sys.argv[1],sys.argv[2]if len(sys.argv)>2 else '/tmp/earth-moon-26-proof')
