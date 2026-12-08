import itertools as it,json
from pathlib import Path
def e(u,v):return tuple(sorted((u,v)))
def K(U):return set(it.combinations(sorted(U),2))
z=json.loads(Path(__file__).with_name('labelled-kernels.json').read_text());E=set(map(tuple,z['edges']))
assert z['n']==37 and len(E)==209
for a in z['kernels']:
 p,q=a['roots'];B=set(a['anchor']);R=a['rim'];W=B|set(R)
 assert len(B)==len(set(R))==5 and not B&set(R) and not {p,q}&W and p!=q
 F=K(B)|{e(u,R[(i+1)%5])for i,u in enumerate(R)}|{e(u,v)for u,v in it.product(B,R)}
 F|={e(u,v)for u,v in it.product((p,q),W)}
 assert len(F)==60 and E&K(W|{p,q})==F
 print('exact saturated 12/60 equality kernel',p,q,'anchors',sorted(B),'rim',R)
