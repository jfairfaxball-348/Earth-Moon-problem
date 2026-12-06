"""Independent replay of the complete five-edit palette and domination ledger."""
import collections
import json
from pathlib import Path
from generate_profiles import rows

P=Path(__file__).resolve().parent
L={(x['root'],x['index']):x for x in json.loads((P/'receipts.json').read_text())}
assert len(L)==354
C=collections.Counter()
for row in rows:
    E={tuple(e) for e in row['old']}
    for i,(S,N,V,Dr,Ar) in enumerate(row['cases']):
       D=set(map(tuple,Dr));A=set(map(tuple,Ar))
       assert len(A)==5 and len(D) in (4,5) and D<=E and not A&E
       F=(E-D)|A
       out=[set() for _ in range(21)]
       for u,v in F:out[u].add(v);out[v].add(u)
       assert all(out[u]==set(N)-{v} for u,v in zip(S,V))
       r=L.pop((row['name'],i))
       if r['reason']=='eight':
          c=r['colouring']
          assert len(c)==21 and all(0<=u<8 for u in c)
          assert all(c[u]!=c[v] for u,v in F)
          C['eight']+=1
       elif r['reason']=='neighbourhood':
          assert len(D)==5
          u,v=r['pair']
          assert u!=v and v not in out[u] and out[u]<=out[v]
          C['dominated']+=1
       else:
          raise AssertionError(r)
assert not L
assert dict(C)=={'eight':214,'dominated':140}
print('five-replacement family covered',dict(C))
