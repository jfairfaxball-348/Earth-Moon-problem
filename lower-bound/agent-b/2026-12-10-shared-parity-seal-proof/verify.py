"""Simpler global page relaxation: actual edges only, one almost-triangulated layer."""
import itertools as I,json,tempfile,sys,subprocess,hashlib
from pathlib import Path
from pysat.card import CardEnc,EncType

def instance(d):
 n=d['n'];V=range(n);E={tuple(f)for f in d['edges']};assert n>=6 and len(E)==6*n-13
 P=sorted(E);x={p:i+1 for i,p in enumerate(P)};top=len(x)
 # x[p]=True: page 0, the actually saturated page; False: page 1.
 C=[]
 def cap(L,k,kind='atleast',guard=None):
  nonlocal top
  if kind=='atleast' and len(L)<k:
   C.append([]if guard is None else [-guard]);return
  Q=getattr(CardEnc,kind)(L,k,top_id=top,encoding=EncType.cardnetwrk)
  top=max(top,Q.nv);C.extend(Q.clauses if guard is None else [[-guard,*c]for c in Q.clauses])
 cap(list(x.values()),3*n-6,'equals')
 Z=[]
 for u in V:
  L=[a for f,a in x.items()if u in f]
  cap(L,3)
  cap([-a for a in L],2)
  top+=1;s=top;Z.append(s)
  cap([-a for a in L],3,guard=-s)
  # When there are only two neighbours on the 98-edge page, deletion of u
  # leaves a triangulation. Its neighbours were cofacial, hence adjacent.
  # We omit exact enforcement of this extra property in this lightweight relaxation.
 cap(Z,1,'atmost')
 N=[set()for _ in V]
 for a,b in E:N[a].add(b);N[b].add(a)
 K={}
 for a,b in I.combinations(V,2):
  if (a,b)in E:continue
  Q=[J for J in I.combinations(sorted(N[a]&N[b]),7)if all(f in E for f in I.combinations(J,2))]
  if Q:K[a,b]=Q
 P0=sorted(set(tuple(x)for x in d.get('seal_groups',K)))
 assert set(P0)<=K.keys()
 for a,b in P0:
  for J in K[a,b]:
   U=set(V)-set(J)
   for h in (0,1):
    Y={v:top+i+1 for i,v in enumerate(sorted(U))};top+=len(Y)
    C.extend(([-Y[a]],[Y[b]]))
    for u,v in P:
     if u in U and v in U:
      z=x[u,v] if h==0 else -x[u,v]
      C.extend(([-z,-Y[u],Y[v]],[-z,Y[u],-Y[v]]))
 return C,top,dict(used_pairs=len(P0),clique_cuts=sum(len(K[p])for p in P0))

def verify(p,checker):
 d=json.loads(p.read_text());C,top,stats=instance(d)
 w=d['word10'];assert len(w)==d['n'] and all(0<=c<10 for c in w) and all(w[u]!=w[v]for u,v in d['edges'])
 with tempfile.TemporaryDirectory()as t:
   f=Path(t)/'input.cnf';g=p.with_name('actual-seal-'+p.stem+'.drat')
   f.write_text(f'p cnf {top} {len(C)}\n'+''.join(' '.join(map(str,c))+' 0\n'for c in C))
   z=subprocess.run([checker,str(f),str(g)],text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=60)
   assert z.returncode==0 and 's VERIFIED'in z.stdout,z.stdout
   sha=lambda q:hashlib.sha256(q.read_bytes()).hexdigest()
   print('verified:',p.name,stats,sha(f),sha(g),flush=True)
if __name__=='__main__':
 for p in sorted(Path(__file__).parent.glob('target-*.json')):verify(p,sys.argv[1])
