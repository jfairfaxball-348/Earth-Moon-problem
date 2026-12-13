"""Check a literal hereditary Euler obstruction for every released retarget."""
from pathlib import Path
from gzip import decompress
from base64 import b85decode
import json,sys
ROOT=Path(__file__).resolve().parent
P=Path(sys.argv[1]) if len(sys.argv)>1 else ROOT.parent/'released_donor_held_edge_checkpoint/charts.b85'
D=json.loads(decompress(b85decode(''.join(P.read_text().split()))))
S={6,*range(14,27),28,29,30}
L=set()
for d in D['abstract']:
 n=d['n'];E={tuple(e)for e in d['edges']}
 assert n==31 and len(E)==len(d['edges'])==174
 assert all(0<=a<b<n for a,b in E)and S<=set(range(n))
 g={e for e in E if set(e)<=S}
 assert len(S)==17 and len(g)==97>6*len(S)-12
 L.add(frozenset(E))
assert len(L)==28
print('28 verified hereditary Euler obstructions: induced 17/97 exceeds 90')
