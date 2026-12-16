"""Exact number of proper nine-colour partitions of the labelled 29/134 donor."""
from itertools import combinations
from pathlib import Path
import json
R=Path(__file__).resolve().parent
E=set(map(tuple,json.loads((R.parent/'2026-12-15-sparse-dual-receivers'/'sparse134-donor.json').read_text())['edges']))
blocks=[set(range(11)),{2,*range(11,19)},{12,*range(19,29)}]
internal=[{e for e in E if set(e)<=A} for A in blocks]
assert len(E)==134 and set.union(*internal)|{(0,18),(11,21)}==E
assert not any(set(internal[i])&set(internal[j])for i,j in combinations(range(3),2))
K=[0,1,4,5,6,7,8]
assert set(combinations(K,2))<=E

def weighted(U,F,pinned,forbidden,reserved,probe=None):
    """Treat unreserved colour names as interchangeable; count each new choice with multiplicity."""
    w=dict(pinned); order=sorted(U-pinned.keys()); total=[0,0]
    adj={v:[u for u in U if tuple(sorted((u,v))) in F] for v in U}
    assert all(w[u]!=w[v] for u,v in F if u in w and v in w)
    assert all(c<reserved for c in pinned.values()) and all(c<reserved for c in forbidden.values())
    def go(i,used,ways):
        if i==len(order):
            total[0 if probe is None else int(w[probe[0]]!=w[probe[1]])]+=ways
            return
        v=order[i]
        bad={w[u] for u in adj[v] if u in w}
        if v in forbidden:bad.add(forbidden[v])
        for c in range(used):
            if c in bad:continue
            w[v]=c;go(i+1,used,ways);del w[v]
        if used<9:
            assert used not in bad
            w[v]=used;go(i+1,used+1,ways*(9-used));del w[v]
    go(0,reserved,1)
    return total
A=weighted(blocks[0],internal[0],dict(zip(K,range(7))),{},7,(0,2))
B=[weighted(blocks[1],internal[1],{2:0},{18:i},max(1,i+1),(11,12))for i in range(2)]
C=[weighted(blocks[2],internal[2],{12:0},{21:i},max(1,i+1))[0]for i in range(2)]
assert A==[20,10] and B==[[40320,40320],[55440,75600]] and C==[201600,579600]
total=sum(A[i]*B[i][j]*C[j]for i in range(2)for j in range(2))
assert total==1179904320000
print(f'pinned K7: {total:,} nine-words; {total//2:,} colour partitions (two spare names).')
