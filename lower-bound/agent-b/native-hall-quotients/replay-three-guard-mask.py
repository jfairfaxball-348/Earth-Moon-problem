"""Usage: python replay-three-guard-mask.py critical-eight-residual.json ./mask-count"""
from pathlib import Path
from itertools import combinations
import json,subprocess,sys
from pysat.solvers import Glucose4
H=json.loads(Path(sys.argv[1]).read_text());n=H['n'];E=H['edges'];q=H['clique']
assert n==17 and len(E)==67 and len(set(q))==7 and set(combinations(sorted(q),2))<=set(map(tuple,E))
data=f'{n} {len(E)} {sum(1<<v for v in q)}\n'+''.join(f'{u} {v}\n'for u,v in E)
raw=subprocess.run([sys.argv[2],'--all'],input=data,text=True,capture_output=True,check=True).stdout
C=lambda u,k:u*9+k+1
B=[tuple(C(u,i)for i in range(9))for u in range(n)] + [(-C(u,i),-C(u,j))for u in range(n)for i,j in combinations(range(9),2)]
B += [(-C(u,i),-C(v,i))for u,v in E for i in range(9)]
lines=raw.splitlines();assert lines[-1].startswith('21457825 three-nonempty type partitions, 28501 contain literal K9, 20622639 recolourable, 806685 ')
cnt=0
with Glucose4(bootstrap_with=B)as S:
 for line in lines[:-1]:
  s,a,b,c=line.split();T=list(map(int,(a,b,c)))
  assert s=='survivor' and sum(T)==T[0]|T[1]|T[2]==(1<<n)-1 and min(T)>0
  tags=[next(i for i,t in enumerate(T)if t>>u&1)for u in range(n)]
  assumptions=[-C(u,i)for u,t in enumerate(tags)for i in range(3)if i!=t]
  assert S.solve(assumptions=assumptions),T
  # Check the returned word literally, including edges to all three guards.
  p=set(S.get_model());w=[next(k for k in range(9)if C(u,k)in p)for u in range(n)]
  assert all(w[u]!=w[v]for u,v in E) and all(c>=3 or c==t for c,t in zip(w,tags))
  cnt+=1
assert cnt==806685
print(lines[-1]);print('All 806685 residual masks have checked nine-words.')
