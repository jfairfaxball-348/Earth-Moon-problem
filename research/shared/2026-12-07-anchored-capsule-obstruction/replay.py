"""Replay labelled premises and finite identification-only screen from repository root."""
import itertools,json,subprocess
from collections import Counter
from pathlib import Path
ROOT=Path(subprocess.check_output(['git','rev-parse','--show-toplevel'],text=True).strip())
P='research/ai-agent-b/'
A='fff10b337ba940c596b2acc349ef8c57bed28bbf'
B='998871eceea2d8b869cd8848b46de48b7463a9ba'
D37=[0,1,*range(3,12)];D2=[0,*range(12,22)];D39=[0,*range(2,12)];DW=list(range(11));DW2=[5,6,*range(13,22)]
specs=[]
for f in ['preserved','retargeted']:
 specs.append((A,f'2026-12-07-guard-centres-rim-omissions/control-37-204-{f}.json',[(D37,[22,23,24,25,26,27,29],28,[22,23,24,26,27,29]),(D2,[31,32,33,34,35,36],30,[31,32,33,34,35,36])],4200))
for f in ['from-A','retargeted']:
 specs.append((A,f'2026-12-07-guard-centres-rim-omissions/control-39-220-{f}.json',[(D39,[32,33,35,36,37,38],34,[32,33,35,36,37,38])],60))
W='2026-12-07-woven-donor-shared-labels/'
specs.extend([(B,W+'literal-lift-36-202.json',[(DW,list(range(23,30)),12,[23,24,25,27,28,29]),(DW2,list(range(30,36)),22,list(range(30,36)))],4200),(B,W+'exact-50-284.json',[(DW,list(range(44,50)),12,list(range(44,50))),(DW2,[23,24,25,27,28,29],22,[23,24,25,27,28,29])],3600),(B,W+'exact-56-323.json',[(DW,list(range(50,56)),12,list(range(50,56)))],60)])
def pair(u,v):return tuple(sorted((u,v)))
def main():
 total=Counter()
 for ref,path,blocks,expected in specs:
  d=json.loads(subprocess.check_output(['git','-C',str(ROOT),'show',ref+':'+P+path]));t=d.get('target',d);n=t['n'];h=t['apex'];g=t['guard'];E={pair(*p) for p in t['edges']};w=t['colouring10'];assert len(w)==n and all(w[u]!=w[v] for u,v in E)
  opts=[]
  for D,F,x,Q in blocks:
   de={pair(u,v) for u,v in itertools.combinations(D,2)};missing=de-E;rim={v for e in missing for v in e};assert len(D)==11 and len(missing)==5 and len(rim)==5 and h in D and h not in rim
   assert all(sum(v in p for p in missing)==2 for v in rim)
   assert pair(h,g) in E and pair(h,x) in E and pair(g,x) not in E and all(pair(g,v) in E or pair(x,v) in E for v in D if v!=h)
   frame={h,g,x,*Q};assert len(frame)==9 and frame.intersection(D)=={h} and {pair(u,v) for u,v in itertools.combinations(frame,2)}-E=={pair(g,x)}
   opts.append([(v,u) for v in D if v!=h for u in F if u!=x and pair(u,v) not in E])
  counts=Counter()
  for choice in itertools.product(*opts):
   parent=list(range(n))
   def root(v):
    while parent[v]!=v:v=parent[v]
    return v
   for v,u in choice:parent[root(v)]=root(u)
   Q={pair(root(u),root(v)) for u,v in E};order=len({root(v) for v in range(n)})
   if any(u==v for u,v in Q):counts['loops']+=1
   elif len(Q)>6*order-12:counts['density']+=1
   else:counts['survivor']+=1
  assert sum(counts.values())==expected and counts['survivor']==0
  total.update(counts);print(path,dict(counts))
 assert total=={'density':16374,'loops':6};print('PASS',total)
if __name__=='__main__':main()
