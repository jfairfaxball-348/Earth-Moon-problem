"""Recheck the live-lane symmetry on the 192 separation rows of A #1480."""
import argparse,json
from pathlib import Path
from collections import Counter

def edge(a,b):return tuple(sorted((a,b)))
def reduce(g,rows):
    n=g['n'];E=set(map(tuple,g['edges']));R=dict(rows)
    assert n==24 and len(E)==126 and len(R)==len(rows)==192
    P=[[m[v]for v in (1,6,2,4,5,8,9)] for m in (dict(enumerate(range(10))),*(dict(z)for z in g['maps']))]
    def edges_after(H):return {edge(H[a],H[b])for a,b in E}
    swap={i:i for i in range(n)};swap.update({0:3,3:0})
    for M in P:swap.update({M[0]:M[2],M[2]:M[0]})
    assert edges_after(swap)==E and swap[7]==7
    def canon(mask):
        L=[(sum(1<<i for i,v in enumerate(M[:3])if mask>>v&1),sum(mask>>v&1 for v in M[3:]))for M in P]
        M=mask&((1<<0)|(1<<3))
        for (b,k),V in zip(sorted(L,key=lambda t:8*t[1]+t[0]),P):
            M|=sum(1<<v for i,v in enumerate(V[:3])if b>>i&1)
            M|=sum(1<<v for v in V[3:3+k])
        return M
    def image(mask):return canon(sum(1<<swap[i]for i in range(n)if mask>>i&1))
    def bound(mask):
        A={i for i in range(n)if mask>>i&1}|{7};B=(set(range(n))-A)|{7}
        cap=lambda U:min(sum(a in U and b in U for a,b in E),3*len(U)-6 if len(U)>=3 else len(U)*(len(U)-1)//2)
        return cap(A)+cap(B)
    assert all(canon(mask)==mask and not (mask>>7&1) and sum(mask>>v&1 for v in [6,14,21])==1 for mask in R)
    assert all(image(mask) in R and R[image(mask)]==R[mask]==bound(mask) and image(image(mask))==mask for mask in R)
    fixed=sum(image(mask)==mask for mask in R)
    U=[(mask,R[mask])for mask in sorted(R)if mask<=image(mask)]
    assert fixed==24 and len(U)==108 and Counter(c for m,c in U)=={60:17,61:7,62:3,63:81}
    return U
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('group');p.add_argument('--emit',action='store_true');a=p.parse_args()
    R=json.loads(Path(__file__).with_name('separation-rows-192.json').read_text())
    U=reduce(json.loads(Path(a.group).read_text()),R)
    if a.emit:
        for m,c in U:print(m,c)
    else:print('108 cut orbits (24 fixed rows); page-0 caps',dict(sorted(Counter(c for m,c in U).items())))
