import json
from itertools import combinations,product
from pathlib import Path

def gate(Q,A,B,C):
    """Boolean abstraction of the face/deficit conditions; C = active outlets."""
    E=set(product(A,B));P=E-Q
    if not Q or any(sum(v==b for u,v in Q)>1 for b in B):return False
    active={e for e in P if e[0] in C}
    if not active:return True  # Only the Q page is known disconnected in this branch.
    # Otherwise both B pages are a triangulation plus a singleton.
    # Use None for x isolated, or name a B singleton outlet. A singleton at
    # an unmarked vertex can support no traffic and is represented by -1.
    for p,q in product([None,-1,*B],repeat=2):
        if p is None and q is None:continue
        if p is None:
            if len({u for u,v in active})>1:continue
        elif any(v!=p for u,v in active):continue
        if q is None:
            if len({u for u,v in Q})>1:continue
        elif any(v!=q for u,v in Q):continue
        return True
    return False

def run():
    A=[0,1,2];B=[3,4,5];E=list(product(A,B))
    masks=[{e for i,e in enumerate(E)if m>>i&1}for m in range(512)]
    for k in (1,2,3):
        for Z in combinations(A,k):
            C=set(Z);F={frozenset(Q)for Q in masks if gate(Q,A,B,C)}
            if k>1:assert not F
            else:
                c,=C
                expected={frozenset([e])for e in E}
                expected|={frozenset(q)for j in (2,3)for q in combinations([(c,b)for b in B],j)}
                assert F==expected and len(F)==13
    d=json.loads(Path(__file__).with_name('all-cross-249.json').read_text())
    assert d['status']=='OPEN' and len(d['edges'])==261 and len(d['word10'])==47
    A=[7,14,42];B=[21,28,35];L=set(map(tuple,d['pages'][0]))
    Q={(a,b)for a,b in product(A,B)if tuple(sorted((a,b)))in L}
    assert Q=={(7,35),(14,35),(42,35)} and not gate(Q,A,B,{42})
    print('512 assignments per outlet profile; 13 permitted for one active outlet, zero for two or three.')
    print('The 249-edge seed requires a seam ownership change if it keeps triple separation.')
if __name__=='__main__':run()
