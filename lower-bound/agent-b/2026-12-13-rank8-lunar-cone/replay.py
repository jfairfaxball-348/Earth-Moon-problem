"""Independent nine-word/geometry checks and checkable old rank-eight proofs."""
from itertools import combinations
from pathlib import Path
import json,sys,subprocess
P=Path(__file__).resolve().parent
L=P.parent/'native-proxy-colour-languages'
if not L.exists():L=P.parent/'native_proxy_colour_languages_checkpoint'
sys.path.insert(0,str(L))
from controls import geom,word
def e(a,b):return tuple(sorted((a,b)))
def clique(E,U,k):
 if k==0:return True
 for u in sorted(U):
  V={v for v in U if v>u and e(u,v)in E}
  if len(V)>=k-1 and clique(E,V,k-1):return True
 return False
def verify(d,proofdir,check):
 q=geom(d);word(d,q,9)
 old=d['old'];n=d['n'];a=d['apex']
 assert a==n-1 and old['n']==a
 E={tuple(e)for e in old['edges']}
 assert q==E|{(i,a)for i in range(a)}
 word({'n':a,'word8':old['word8']},E,8)
 assert not clique(E,set(range(a)),7)
 if check is not None:
  from pysat.solvers import Glucose4
  from pysat.formula import CNF
  x=lambda v,k:7*v+k+1
  F=[[x(v,k)for k in range(7)]for v in range(a)]
  F.extend([-x(v,k),-x(u,k)]for u,v in E for k in range(7))
  # At-least-one and conflict clauses suffice for colourability.
  proofdir.mkdir(parents=True,exist_ok=True)
  data=proofdir/(str(a)+'-'+str(len(E)))
  CNF(from_clauses=F).to_file(str(data.with_suffix('.cnf')))
  with Glucose4(bootstrap_with=F,with_proof=True)as s:
   assert s.solve() is False
   L=s.get_proof();assert L
  if L[-1].strip()!='0':L.append('0')
  data.with_suffix('.drat').write_text('\n'.join(L)+'\n')
  r=subprocess.run([str(Path(check).resolve()),str(data.with_suffix('.cnf')),str(data.with_suffix('.drat'))],capture_output=True,text=True)
  assert 's VERIFIED'in r.stdout
  print('Independent DRAT rank check passed:',a,len(E))
 print('Native cone with proper nine-word and no literal K8',n,len(q))
if __name__=='__main__':
 for d in json.loads((P/'cones.json').read_text()):verify(d,Path(sys.argv[2])if len(sys.argv)>2 else Path('/tmp/lunar-core-proof'),sys.argv[1]if len(sys.argv)>1 else None)
