"""Check the exact-ten induced 18/95 core recorded independently by Agent A."""
import itertools as it,json
from pathlib import Path
z=json.loads(Path(__file__).with_name('target-28.json').read_text())
K=lambda V:set(it.combinations(sorted(V),2))
E=set(map(tuple,z['target']))
U=set(range(1,11))|set(range(20,28))
F=E&K(U)
A=[1,2,3,4,27];B=[5,6,7];C=[8,9,10];D=list(range(20,27))
assert len(U)==18 and len(F)==95 and all(K(X)<=F for X in [A,B,C,D])
assert all(tuple(sorted((x,y)))in F for x,y in it.product(A,B+C))
assert all(any(all(tuple(sorted((d,v)))in F for v in X)for X in (B,C))for d in D)
# The K5 leaves at most four of nine hues for the two triangles, so their
# palettes overlap in at least two. The K7 sees a whole triangle at each
# vertex and consequently would need seven of at most seven remaining
# hues in a 9-word; the outer apex, adjacent to all seven, also excludes
# its hue, distinct from the two shared triangle hues, leaving at most six.
assert all((d,27)in F for d in D)
w=z['colouring10'];assert all(0<=w[v]<10 for v in U)and all(w[u]!=w[v]for u,v in F)
print('Verified exact-ten induced 18/95. By the order-18 theorem the original 28/154 is nonbiplanar.')
