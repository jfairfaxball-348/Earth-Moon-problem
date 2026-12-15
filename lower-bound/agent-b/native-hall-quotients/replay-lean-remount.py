"""Inputs: #1406 four-folds.json and replay-four-folds.py; #1410 remount.json; #1409 joint-palette.json; local lean and core JSON."""
from itertools import combinations,product
from pathlib import Path
import json,runpy,sys
import networkx as nx

a, src, words, lean, core = [json.loads(Path(sys.argv[i]).read_text())for i in [1,3,4,5,6]]
lib=runpy.run_path(sys.argv[2])
def edge(a,b):
    return tuple(sorted((a,b)))
def check(d,n,m,ns):
    E=set(map(tuple,d['edges']));P=[set(map(tuple,r))for r in d['pages']]
    assert (d['n'],len(E),list(map(len,P)))==(n,m,ns)
    assert P[0]|P[1]==E and not P[0]&P[1]
    assert all(nx.check_planarity(nx.Graph(sorted(p)))[0] for p in P)
    assert max(map(len,nx.find_cliques(nx.Graph(sorted(E)))))==7
    assert all(d['word9'][a]!=d['word9'][b]for a,b in E)
    return E,P
E,P=check(src,45,239,[117,122])
L,Q=check(lean,37,183,[88,95])
R,S=check(core,13,59,[29,30])
hm=a['B']['label_map'];fm=a['new']['map'];m=[fm[u]for u in hm]
donor={tuple(e)for e in a['parent']['edges'] if e[1]<41}
lib['verify_donor']({'donor_blocks':a['B']['donor_blocks']},donor)
F={edge(m[u],m[v]) for u,v in donor}
assert all(u<v<37 for u,v in F) and F<=L
# Any 8-colouring of L pulls back to an 8-colouring of the four-factor donor.
H=words['H'];J=words['J'];assert H==lean['H'] and J==lean['J']
for A,z in [(H,[11,21]),(J,[23,27])]:
    assert edge(*z) in L and {edge(u,v) for u,v in product(A,z)}<=L
    F|=E&set(combinations(sorted(A),2))
    F|={edge(u,v) for u,v in product(A,z)}|{edge(*z)}
assert L==F and Q==[p&L for p in P]
def pat(A,w=()):
    if len(w)==8:
        yield w
    else:
        for c in range(2+max(w,default=-1)):
            if all(k!=c or edge(A[i],A[len(w)]) not in L for i,k in enumerate(w)):
                yield from pat(A,(*w,c))
U={u for u in pat(H)if len(set(u))<8};V={u for u in pat(J)if len(set(u))<8}
assert len(U)==10 and len(V)==11
found=set()
for h,row in zip(words['W'],words['words']):
    for j,w in zip(words['P'],row):
        if tuple(j) not in V:continue
        def norm(A):
            d={}
            return tuple(d.setdefault(w[i],len(d))for i in A)
        assert norm(H)==tuple(h) and norm(J)==tuple(j)
        assert all(w[u]!=w[v]for u,v in L)
        found.add((tuple(h),tuple(j)))
assert found==set(product(U,V))
N=core['source_labels'];assert N==sorted(set(H)|set(J))
assert S==[{edge(N.index(u),N.index(v))for u,v in q if u in N and v in N}for q in Q]
w=core['same_core_word'];assert len(w)==13 and set(w)==set(range(8)) and all(w[u]!=w[v]for u,v in R)
assert min(map(lambda z:len(set(z)),pat(H)))==6 and {11,21}<=set(N)
print('37/183 exactly nine; 13/59 exactly eight; all 110 nine-palette combinations preserved.')
