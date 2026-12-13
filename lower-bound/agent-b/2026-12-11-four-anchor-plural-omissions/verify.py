"""Independent replay: ordinary nine, and palette capacity of partitioned omissions."""
import itertools as I,json
from pathlib import Path
from rotation_replay import verify_pages
HERE=Path(__file__).parent
cl=lambda X:set(I.combinations(sorted(X),2))
bp=lambda A,B:{tuple(sorted((u,v)))for u,v in I.product(A,B)}
def replay(d):
 G=verify_pages(d); A=d['anchor']; B=d['body'];k=9-len(A); n=d['n']
 assert len(B)==2*k-1
 H=G&cl(B)
 assert all(H&cl(T) for T in I.combinations(B,3)), 'independence at most two'
 assert cl(A)|bp(A,B)<=G
 assert set(A+B)==set(range(len(A+B)))
 w=d.get('coloring',d.get('word9'));assert len(w)==n and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in G)
 if d.get('kind')=='body':
  U,V=d['omitted'];r,=set(B)-set(U+V);a,b=d['typ']
  assert len(U)==len(V)==len(A)==4 and n==13 and not set(U)&set(V)
  assert cl(B)-H == (bp(U,V)-bp(U[:a],V[:b]))|bp(U[:a]+V[:b],[r])
 else:
  P=d['probe'];O=list(map(set,d['omitted']))
  assert len(P)==len(O)==3 and set(A+B+P)==set(range(n))
  assert set.union(*O)==set(B) and all(cl(o)<=H for o in O)
  assert not any(a&b for a,b in I.combinations(O,2))
  for p,o in zip(P,O):
   assert G&bp([p],B)==bp([p],set(B)-o)
  # In any k-word of the body, all classes have size 1 or 2,
  # with precisely one singleton. An omitted clique cannot contain a pair.
  # Therefore at most one probe uses a body colour, even after extra edges.
  assert sum(w[x] in {w[v]for v in A}for x in P)>=2
 print(d.get('kind','triple'),n,len(G),list(map(len,d['pages'])),d.get('typ',d.get('source_body')), 'exact nine')
if __name__=='__main__':
 for x in json.loads((HERE/'charts.json').read_text()):replay(x)
