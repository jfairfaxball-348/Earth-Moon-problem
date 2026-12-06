"""Check that the extra rows are precisely the unused third-transfer prefix."""
import gzip,json,sys
from pathlib import Path
def read(p):return json.loads(gzip.decompress(Path(p).read_bytes()))
proposal,transfers,earlier=map(read,sys.argv[1:])
assert proposal['root']==earlier['root']
P=[{tuple(e) for e in proposal['root'][f'edges_part{j}']} for j in (1,2)];E=sorted(P[0]|P[1])
I={e:i for i,e in enumerate(E)}
seen={tuple(sorted(I[tuple(e)] for j,e in q['moves'])) for q in earlier['rows'] if len(q['moves'])==3}
assert len(seen)==27 and transfers['state']=='complete'
Q=[tuple(J) for J in transfers['feasible_moves']]
assert len(Q)==983 and len(set(Q))==983 and seen<=set(Q)
expect=[[[(0 if E[k] in P[0] else 1),list(E[k])] for k in J] for J in Q if J not in seen]
R=proposal['rows']
assert len(R)==368 and not R[0]['moves']
assert [r['moves'] for r in R[1:]]==expect[:367]
print('367 additional feasible third transfers; 589 remain outside the two selected-star archives')
