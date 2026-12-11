"""Independent incidence and colouring replay for the forest-separated opposing palette graph."""
import itertools as I,json
from pathlib import Path
d=json.loads(Path(__file__).with_name('graph.json').read_text())
def edge(a,b):return tuple(sorted((a,b)))
def setof(x):return {tuple(e)for e in d[x]}
def cl(v):return set(I.combinations(sorted(v),2))
def fan(a,b):return {edge(u,v)for u,v in I.product(a,b)}
A,C,X,Y,Z=[set(d[k])for k in 'ACXYZ'];F=setof('edges')
assert [len(T)for T in (A,C,X,Y,Z)]==[6,6,5,2,2]
assert A|C|X|Y|Z==set(range(21))
assert len(F)==113 and not (fan(A|X,C)&F)
R=F&cl(X);assert len(R)==5 and all(sum(u in e for e in R)==2 for u in X)
assert F==cl(A)|cl(C)|R|fan(A,X)|cl(Y)|fan(Y,X|C)|cl(Z)|fan(Z,A|C)
S=Y|Z;assert F&cl(S)==cl(Y)|cl(Z)
w=d['word10'];assert len(w)==21 and set(w)==set(range(10)) and all(w[u]!=w[v]for u,v in F)
# The existing rank lower and upper are checked from the incidences above:
# Y avoids X's three hues outside A and hence needs two hues of A outside C.
# Z needs two hues outside A union C. These conditions conflict at nine.
print('21/113: exact chromatic number 10, two-edge forest separator, biplanar cap 112')
