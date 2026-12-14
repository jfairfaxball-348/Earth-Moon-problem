"""Independent labelled path obstructions for the six rings and two original mixed circuits."""
import itertools as I,sys
from replay import graph,edge,pairs,read

def supports(E,V,x,a):
    assert edge(x,a) not in E
    N=[i for i in V if edge(i,x) in E and edge(i,a) in E]
    for K in I.combinations(N,7):
        if pairs(K)<=E:yield frozenset((*K,x,a))

def close_ring(d):
    E=graph(d);X=d['outputs'];V=d['maps']
    for j,x in enumerate(X):
        k=(j+1)%len(X);y=X[k]
        assert edge(x,y) in E
        for a in d['anchors']:
            L=next(supports(E,V[j],x,a),None);R=next(supports(E,V[k],y,a),None)
            if L and R:
                assert L&R=={a}
                print('NOT-BIPLANAR via exterior return',d['n'],len(E),j,k,a)
                return
    raise AssertionError('No certified exterior return')

def close_mixed(d):
    E=graph(d);V=d['maps'];x,y=[m[s['center']]for m,s in zip(V,d['source'])]
    for start,_,_,_,a,b in d['cells']:
        # A forced pair has a path on each sheet of its K9-minus-edge support.
        # Only the seven private right-clique sites need survive the contraction.
        K=set(range(start+8,start+15))
        for L,R in I.product(supports(E,V[0],x,a),supports(E,V[1],y,b)):
            if L&R or K&(L|R):continue
            M={a:x,b:y};F={edge(M.get(u,u),M.get(v,v))for u,v in E}
            assert pairs(K|{x,y})<=F
            print('NOT-BIPLANAR via two disjoint forced pairs',d['n'],len(E),x,y,a,b)
            return
    raise AssertionError('No certified two-path contraction')

if __name__=='__main__':
    for d in read(sys.argv[1])['rings']:close_ring(d)
    for d in read(sys.argv[2]):close_mixed(d)
