"""Inputs: A #1410 remount.json, A #1412 mixed-port.json, this packet, the restored graph.
Optional fifth arg: path prefix for an independently checkable 8-colour DRAT replay.
"""
from itertools import combinations,product
from pathlib import Path
import json,sys
import networkx as nx

a,g,p,t=(json.loads(Path(f).read_text())for f in sys.argv[1:5])
def check(g,n,m,page):
    E=set(map(tuple,g['edges']));P=[set(map(tuple,r))for r in g['pages']]
    assert g['n']==n and len(E)==m and [len(q)for q in P]==page
    assert P[0]|P[1]==E and not P[0]&P[1]
    assert all(nx.check_planarity(nx.Graph(sorted(q)))[0]for q in P)
    assert max(map(len,nx.find_cliques(nx.Graph(sorted(E)))))==7
    assert all(g['word9'][a]!=g['word9'][b]for a,b in E)
    return E,P
A,_=check(a,45,239,[117,122])
E,P=check(g,45,239,[116,123]);T,Q=check(t,45,240,[117,123])
D={(25,26),(26,27)};U={(24,32),(24,33)}
assert E==(A-D)|U and T==E|{(26,27)}
M={(24,26),(24,28),(26,28)}
assert Q in [[(P[0]^M)|{(26,27)},P[1]^M],[P[0]^M,(P[1]^M)|{(26,27)}]]
H=p['H'];J=p['J'];V=sorted(set(H+J));assert len(V)==13
assert H==list(range(22,30)) and J==[11,21,22,25,26,32,33,34]
def norm(w):
    a={}
    return tuple(a.setdefault(c,len(a))for c in w)
def parts(F,w=()):
    if len(w)==len(F):
        yield w;return
    for c in range(min(9,2+max(w,default=-1))):
        if all(c!=k or (F[i],F[len(w)]) not in E for i,k in enumerate(w)):
            yield from parts(F,w+(c,))
def pair(w):
    return norm(w[u]for u in H),norm(w[u]for u in J)
live={}
for h,j,w in p['live']:
    assert len(w)==45 and set(w)==set(range(9)) and all(w[x]!=w[y]for x,y in E)
    assert (tuple(h),tuple(j))==pair(w)
    live[pair(w)]=w
assert len(live)==len(p['live'])==218 and not p['missing']
assert set(live)=={pair(dict(zip(V,v)))for v in parts(V)}
def block(F,T):
    def proper(w,F):
        return all(w[u]!=w[v]for u,v in F)
    L={j:w for j,w in live.items()if proper(w,F)}
    assert len(L)==T
    return L
B=block({(26,27)},158)
X=block(D,103)
assert len({h for h,j in live})==26 and len({j for h,j in live})==17
assert len({h for h,j in B})==21 and len({j for h,j in B})==16
assert len({h for h,j in X})==10 and len({j for h,j in X})==11
# All restored comparisons are within H; hence each removes whole patterns.
assert len(B.keys()-X.keys())==55 and len(live.keys()-X.keys())==115
print('Exact joint palette: 218 after the exchange, 158 after drawable restoration; 103 old, 55 new in restored chart.')
if len(sys.argv)>5:
    from pysat.formula import CNF
    from pysat.solvers import Glucose4
    K=[0,1,2,3,6,7,8]
    assert all(e in E for e in combinations(K,2))
    v=lambda u,c:8*u+c+1
    cs=[[v(u,c)for c in range(8)]for u in range(45)]
    cs += [[-v(u,c),-v(u,k)]for u in range(45)for c,k in combinations(range(8),2)]
    cs += [[-v(u,c),-v(w,c)]for u,w in sorted(E)for c in range(8)]
    cs += [[v(u,i)] for i,u in enumerate(K)]
    f=Path(sys.argv[5])
    with Glucose4(bootstrap_with=cs,with_proof=True)as solver:
        assert solver.solve() is False
        proof=solver.get_proof()
    CNF(from_clauses=cs).to_file(str(f)+'.cnf')
    Path(str(f)+'.drat').write_text('\n'.join(proof)+'\n')
    print('Check DRAT with drat-trim; any eight-colouring can normalize the K7 to hues 0–6.')
