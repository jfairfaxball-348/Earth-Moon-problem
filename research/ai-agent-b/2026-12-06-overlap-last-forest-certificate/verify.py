"""Check the stronger forest-transfer obstruction in the last overlap lead."""
import itertools as I,json
from pathlib import Path
p=json.loads(Path(__file__).with_name('evidence.json').read_text())
g=p['graph'];q=p['obstruction']
n=g['n'];E=set(map(tuple,g['edges']));F=set(map(tuple,q['edges']));U={v for e in F for v in e}
assert n==42 and len(E)==220 and F<=E and U==set(q['vertices'])
assert not any(set(I.combinations(t,2))<=F for t in I.combinations(sorted(U),3))
assert len(F)-4*len(U)+8==q['margin']==17
B=[i for i,w in enumerate(g['banks']) for _ in range(w)];P=list(range(n))
def root(x):
 while P[x]!=x:x=P[x]
 return x
for x,y in F:
 if B[x]!=B[y]:continue
 a,b=root(x),root(y);assert a!=b;P[a]=b
print(len(U),len(F),4*len(U)-8,'all internal edges forest')
