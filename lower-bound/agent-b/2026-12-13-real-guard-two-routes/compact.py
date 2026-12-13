"""Verify two literal contacts on the quiet three-route control."""
from pathlib import Path
from base64 import b85decode
from gzip import decompress
from itertools import combinations
import json
from rotcheck import e,planar_rotation
from replay import word
def go(d):
 n=d['n'];source=d['source'];s=source['fold'];H=set.union(*[set(map(tuple,p))for p in s['pages']]);E=set(map(tuple,d['edges']));X=set(map(tuple,d['added']))
 assert n==s['n']==31 and len(H)==159 and X=={(7,9),(23,29)}and not H&X and E==H|X
 Q=[set(map(tuple,p))for p in d['pages']]
 assert not Q[0]&Q[1] and set.union(*Q)==E
 for q,r in zip(Q,d['rot']):planar_rotation(n,q,r)
 F=[(6,7),(8,9),(7,9)];J={int(u):v for u,v in s['map'].items()}
 assert F==list(map(tuple,d['comparisons']))==[e(J[u],J[v])for u,v in source['root']['flags']]
 H0=set.union(*[set(map(tuple,p))for p in source['root']['pages']])
 root={e(J[u],J[v])for u,v in H0};V={v for p in root for v in p}
 assert len(V)==10 and root==set(combinations(sorted(V),2))-set(F) and root<=H
 # The real 7--9 edge keeps two disjoint missing pairs in the K10.
 # Exactly one or both must match in nine colours; all three extend.
 assert set(d['modes'])=={'010','100','110'}
 for k,w in d['modes'].items():
  word(w,E,n);assert k==''.join(str(int(w[u]==w[v]))for u,v in F)
 w=d['word8'];word(w,E,n);assert max(w)==7
 clique={0,1,2,3,4,5,6,8};assert set(combinations(sorted(clique),2))<=E
 w=d['cross_equal_before'];word(w,E-{(23,29)},n);assert w[23]==w[29]
 subs=[{J[v]for u,v in h['map'].items()if int(u)not in h['local']['ports']}for h in source['grammar']]
 assert any(23 in a and 29 in b for a in subs for b in subs if a!=b)
 print('31/161 is exact eight and has exactly three full projected root modes.')
if __name__=='__main__':
 go(json.loads(decompress(b85decode(''.join(Path(__file__).with_name('compact.b85').read_text().split())))))
