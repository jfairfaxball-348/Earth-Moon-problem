"""Replay the obstruction to a face, then the two exact RUP refutations."""
import argparse,hashlib,json,sys,importlib.util
from pathlib import Path
ROOT=Path(__file__).resolve().parent
def imp(p,name):
 s=importlib.util.spec_from_file_location(name,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
def run(group,p1494,p1498,p1501,emit):
 for p in (p1494,p1501):sys.path.insert(0,str(p.resolve()))
 b=imp(p1501/'replay.py','model1501')
 f=imp(p1494/'triang-proofs.py','tri')
 r=imp(p1498/'replay264256.py','pure_rup')
 sh=__import__('shortfaces')
 d=json.loads(group.read_text());n=d['n'];E=set(map(tuple,d['edges']));assert n==24
 T=sh.build(n,E,set(),60);I=T['I']
 for m in (1589248,16760631):
  z=json.loads((ROOT/f'case-{m}.json').read_text());assert z['record']['mask']==z['mask']==m
  variables,C=b.build(d,z['record'],p1494,p1498)
  P=f.replay(d,z['record']);assert len({tuple(t)for t,K in z['faces']})==len(z['faces'])
  for t,K in z['faces']:
   x,y,w=t;assert x<y<w
   tri={(x,y),(y,w),(x,w)};star={(v,n)for v in t}
   S=set(map(tuple,K));assert len(S)==len(K)and S<=P[1]|tri|star and f.sub(S)
   C.extend([[-I[x,y,w]],[-I[x,w,y]]])
  output=b.dimacs(variables,C)
  assert hashlib.sha256(output.encode()).hexdigest()==z['cnf_sha256']
  if emit:(emit/f'face-{m}.cnf').write_text(output)
  U=z['used'];assert U==sorted(set(U)) and all(0<=i<len(C)for i in U)
  s=r.RUP([C[i]for i in U],variables);T1=list(r.trace(z['rup']))
  assert len(T1)==z['lines'] and not T1[-1]
  for i,L in enumerate(T1):
   assert all(0<abs(l)<=variables for l in L) and (L or i==len(T1)-1)
   assert s.bad(L),(m,i);s.add(L)
  print(f'VERIFIED {m}: {len(z["faces"])} forbidden unoriented faces; {len(T1)} pure RUP additions.')

if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('group',type=Path)
 for x in (1494,1498,1501):p.add_argument('packet'+str(x),type=Path)
 p.add_argument('--cnf',type=Path);a=p.parse_args()
 run(a.group,a.packet1494,a.packet1498,a.packet1501,a.cnf)
