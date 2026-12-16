"""Graph-only test for a pure Hall rectangle with f=5 and exactly 8 comparisons."""
from itertools import combinations, permutations, product

def two_by_four(left, right, cross):
    """Return endpoint hue classes (two left, four right), or None.

    left/right contain host edges within the respective private sets.
    This checks possible hues at endpoints only, not extension to whole graphs.
    cross is eight distinct oriented pairs (left label, right label).
    """
    cross=set(map(tuple,cross));left={frozenset(e)for e in left};right={frozenset(e)for e in right}
    assert len(cross)==8
    U=sorted({u for u,v in cross})
    for rest in product((0,1),repeat=len(U)-1):
        rows=[{u for u,i in zip(U,(0,*rest))if i==j}for j in range(2)]
        if any(any(e<=r for e in left)for r in rows):continue
        R=[sorted(v for u,v in cross if u in row)for row in rows]
        if any(len(p)!=4 or len(set(p))!=4 for p in R):continue
        for perm in permutations(R[1]):
            q=list(zip(R[0],perm))
            if any(v in R[1] and v!=w or w in R[0] and w!=v or frozenset((v,w)) in right for v,w in q):continue
            return rows,[set(e)for e in q]
    return None

def possible_board_port_rectangle(old, cross):
    # Orientation 4x2 is the transpose of 2x4.
    A={u for u,v in cross}; B={v for u,v in cross}
    L=[e for e in old if set(e)<=A];R=[e for e in old if set(e)<=B]
    Z=two_by_four(L,R,cross)
    if Z is not None:return Z
    Z=two_by_four(R,L,[(v,u)for u,v in cross])
    return None if Z is None else (Z[1],Z[0])

if __name__=='__main__':
    from pathlib import Path
    import json
    root=Path(__file__).resolve().parent
    def read(n):return json.loads((root/(n+'.json')).read_text())
    G=set(map(tuple,read('four-port-glue-54')['edges']))
    D=read('cross-wing-302')
    assert D['n']==54 and len(D['edges'])==302
    assert possible_board_port_rectangle(G,[tuple(e)for e in D['added']])is None
    # Four right endpoint classes, each with a shared right label, are legal.
    P=[(u,v)for u in (0,1)for v in (2,3,4,5)]
    assert possible_board_port_rectangle([(0,1),(2,3)],P)is not None
    # The equivalent architecture can spread rows over distinct private labels,
    # using two edges per site; row classes are tested against all actual old edges.
    P=[(0,4),(0,5),(1,6),(1,7),(2,4),(2,6),(3,5),(3,7)]
    assert possible_board_port_rectangle([(0,2),(0,3),(1,2),(1,3)],P)is not None
    print('Endpoint rectangle screen: both positive configurations pass; the verified 54/302 hub fails.')
