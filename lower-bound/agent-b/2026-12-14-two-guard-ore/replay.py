import collections,hashlib,itertools as I,json,subprocess,sys
from pathlib import Path
import networkx as nx
from pysat.card import CardEnc
from pysat.formula import CNF
from pysat.solvers import Cadical195
def edge(a,b):return tuple(sorted((a,b)))
def clique(v):return set(I.combinations(sorted(v),2))
def linkcuts(blocks,M):
 Z=[]
 for Q,row in blocks:
  active={t:i for t,i in row.items()if i in M}
  for v in sorted(Q):
   L=nx.Graph()
   for t,i in active.items():
    if v in t:
     a,b=[u for u in t if u!=v];L.add_edge(a,b,i=i)
   if not len(L):
    # A spanning triangulation cannot leave a plate vertex unused.
    Z.append([i for t,i in row.items()if v in t]);continue
   C=list(nx.connected_components(L))
   assert all(k==2 for _,k in L.degree)
   if len(C)>1:
    for H in C:
     f={L[u][w]['i']for u,w in L.subgraph(H).edges}
     outs=[i for t,i in row.items()if v in t and any(a!=v and a not in H for a in t)]
     # A closed cycle of link faces cannot coexist with any other link face.
     Z.extend([[-z for z in sorted(f)]+[-i]for i in outs])
 return Z

def main():
 d=json.loads((Path(__file__).with_name('inputs.json')).read_text())['target'];n=d['n'];V=list(range(n));E={tuple(e)for e in d['edges']};assert n==29 and len(E)==6*n-12
 r=d['root'];x,y=d['readers'];G={0,13};A=set(range(14));B=(set(range(26))-A)|G
 assert {u for u in V if {(edge(u,x)),edge(u,y)}<=E}==G
 assert all(d["word10"][a]!=d["word10"][b] for a,b in E)
 for U,t in ((A,x),(B,y)):
  assert any(clique(K)<=E for K in I.combinations(sorted(U),7))
  assert {edge(a,b)for a in U for b in (r,t)}<=E
 X={e:i+1 for i,e in enumerate(sorted(E))};nv=len(X);C=[[X[edge(x,y)]]]+[[X[edge(z,u)]]for z in (x,y)for u in G]
 for U,t in ((A,x),(B,y)):
  W=sorted(U|{r,t});Q={}
  for u in W:
   if u not in G:nv+=1;Q[u]=nv
  C.extend([[Q[r]],[-Q[t]]])
  for a,b in E:
   if a in Q and b in Q:C.extend([[-X[a,b],Q[a],-Q[b]],[-X[a,b],-Q[a],Q[b]]])
 F=[t for t in I.combinations(V,3)if clique(t)<=E];R0=[]
 for j in (0,1):
  S={}
  for t in F:nv+=1;S[t]=nv
  H=collections.defaultdict(list)
  for t,k in S.items():
   for e in clique(t):H[e].append(k);C.append([-k,(1-2*j)*X[e]])
  for e,k in X.items():
   if len(H[e])<2:C.append([-(1-2*j)*k]);continue
   Z=CardEnc.equals(lits=H[e],bound=2,top_id=nv,encoding=1);nv=Z.nv;C.extend([z+[-(1-2*j)*k]for z in Z.clauses])
  for u in G:
   f=S[tuple(sorted([x,y,u]))];C.append([(1-2*j)*f])
  for u in V:
   z=[(1-2*j)*w for p,w in X.items()if u in p]
   if len(z)<3:C.append([]);continue
   Z=CardEnc.atleast(lits=z,bound=3,top_id=nv,encoding=1);nv=Z.nv;C+=Z.clauses
  Z=CardEnc.equals(lits=[(1-2*j)*z for z in X.values()],bound=3*n-6,top_id=nv,encoding=1);nv=Z.nv;C+=Z.clauses
  R0.append((set(V),S))

 D=json.loads(Path(__file__).with_name('inputs.json').read_text())
 model={S[tuple(t)]for (Q,S),faces in zip(R0,D['model'])for t in faces}
 L=linkcuts(R0,model)
 assert L
 C+=L
 out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
 p=out/'ore29.cnf';f=out/'ore29.drat'
 p.write_text(f'p cnf {nv} {len(C)}\n'+'\n'.join(' '.join(map(str,z))+' 0'for z in C)+'\n')
 h=hashlib.sha256(p.read_bytes()).hexdigest()
 assert h=='7d3c17939800b8d6a941bb71904b77b258a8636b6258960919a506b367443702'
 print('audited',len(L),'link clauses, formula',h,flush=True)
 if len(sys.argv)<3:return
 with Cadical195(bootstrap_with=CNF(from_file=str(p)).clauses,with_proof=True)as s:
  q=None
  while q is None:
   s.conf_budget(7500);q=s.solve_limited()
  assert q is False
  proof=s.get_proof()
 f.write_text('\n'.join(proof)+'\n0\n')
 z=subprocess.run([sys.argv[2],str(p),str(f)],capture_output=True,text=True)
 print(z.stdout[-450:],flush=True)
 assert z.returncode==0 and 's VERIFIED' in z.stdout
 print('DRAT SHA-256',hashlib.sha256(f.read_bytes()).hexdigest())
if __name__=='__main__':main()
