import itertools as it,json
from pathlib import Path
z=json.loads(Path(__file__).with_name('shared-hole-cuts.json').read_text())
for a in z:
 n=a['n'];E=set(map(tuple,a['edges']));P,W=map(set,(a['left'],a['right']))
 assert n==32 and len(E)==6*n-13 and not P&W
 for U,S in zip((P,W),a['cuts'],strict=True):
  N={v for u,v in E if u in U and v not in U}|{u for u,v in E if v in U and u not in U}
  assert set(S)==N and len(S)==3 and n>len(U)+len(S)
  assert len(E&set(it.combinations(S,2)))==2
  print(n,len(E), 'forest separator',S,'lies between two nonempty shores')
