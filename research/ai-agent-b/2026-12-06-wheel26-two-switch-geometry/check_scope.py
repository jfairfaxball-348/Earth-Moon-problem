"""Check that the ten refuted graph inputs exactly match the published frontier."""
import gzip,json
from pathlib import Path
p=Path(__file__).resolve().parent
front=p.parent/'2026-12-06-wheel26-double-switch-frontier'
with gzip.open(front/'evidence.json.gz','rt') as h:F=json.load(h)
with gzip.open(p/'scopes.json.gz','rt') as h:A=json.load(h)
E=list(map(tuple,F['deck']['root_edges']));O=list(map(tuple,F['deck']['absent_edges']));D=F['deck']['edits'];W=F['classification']['rows']
R={x['index']:x for x in A}
assert set(R)=={x['index'] for x in W if x['state']!='isomorphic'}
for i,r in R.items():
 d,a=D[i];old={E[j] for j in d};new={O[j] for j in a}
 q=r['graph'];U=set(map(tuple,q['edges']));c=q['proper10']
 assert q['n']==26 and len(d)<=2 and len(a)<=2 and set(E)-old|new==U
 assert set(map(tuple,q['removed']))==old and set(map(tuple,q['added']))==new
 assert len(c)==26 and set(c)==set(range(10)) and all(c[u]!=c[v] for u,v in U)
 assert r['status']['state']=='closed'
P=json.loads((p/'receipts.json').read_text())
assert {r['case'] for r in P}==set(R)
assert all('s VERIFIED' in r['drat_trim'] for r in P)
print('Ten graph inputs match the verified 114-edit frontier.')
