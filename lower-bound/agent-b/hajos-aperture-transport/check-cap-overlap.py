"""Replay a full-cap overlap or return obstruction from explicit labelled subgraphs."""
import json,sys
from itertools import combinations
def ed(a,b):return tuple(sorted((a,b)))
def motif(guards,rim,hole,leaf):
    assert len(guards)==7 and len(rim)==5 and len(set(guards+rim))==12
    assert len(hole)==2 and set(hole)<=set(guards)
    F={ed(a,b)for a,b in combinations(guards,2)}-{ed(*hole)}
    F|={ed(a,b)for a in guards for b in rim}
    F|={ed(a,b)for a,b in zip(rim,rim[1:])}
    if leaf:F.add(ed(rim[-1],rim[0]))
    assert len(F)==59+leaf
    return set(guards+rim),F
def table():
    # This verifies the arithmetic lemmas for both motif types.
    for leaf in (False,True):
        W,F=motif(list(range(7)),list(range(7,12)),[0,1],leaf)
        assert max(sum(v not in e for e in F)for v in W)==51
    for q in range(3,12):
        common=q*(q-1)//2 if q<11 else 51
        assert 118-common>6*(24-q)-12
    def bound(k):return min(k*(k-1)//2,3*k-6)if k>=3 else k*(k-1)//2
    assert max(bound(i)+bound(12-i)for i in range(1,12))==27
    assert max(bound(i)+bound(13-i)for i in range(2,12))==28
    # Adding back the missing guard edge gives a K9 on all seven
    # guards and the endpoints of the first path edge.
    for leaf in (False,True):
        W,F=motif(list(range(7)),list(range(7,12)),[0,1],leaf)
        assert {ed(a,b)for a,b in combinations(range(9),2)}-F=={(0,1)}
def check(graph,cert):
    H=set(map(tuple,graph['edges']));n=graph['n']
    assert all(0<=u<v<n for u,v in H)
    A,B=cert['panels']
    assert type(A['leaf']) is bool and type(B['leaf']) is bool
    V,F=motif(**A);W,Q=motif(**B)
    assert F|Q<=H
    q=len(V&W);assert q<=11
    if q>=3:
        assert len(F|Q)>6*len(V|W)-12
        return 'HEREDITARY_EULER'
    h,t,s=[cert[k]for k in ('hinge','guard_exit','other_exit')]
    assert {h,t}==set(A['hole']) and h in V&W and t in V-W and s in W-V
    assert ed(t,s)in H
    return 'SAME_PAGE_RETURN'
if __name__=='__main__':
    table()
    if len(sys.argv)>1:
        print(check(json.load(open(sys.argv[1])),json.load(open(sys.argv[2]))))
    else:
        print('full-cap overlap, 2-connectivity bounds, and K9-minus-edge restored support checked')
