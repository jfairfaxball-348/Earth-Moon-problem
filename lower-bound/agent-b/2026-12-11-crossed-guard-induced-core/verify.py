"""Check necessary geometry clauses, proof traces, and all shared right-core embeddings."""
import itertools as I,json,subprocess,sys
from pathlib import Path
D=Path(__file__).parent
sys.path.insert(0,str(Path(sys.argv[1]).resolve()))
from earth_moon_certificate import read_graph,validate_obstruction,partition_formula
def key(z):return frozenset(map(int,z))
def ed(u,v):return tuple(sorted((u,v)))
def cl(V):return {ed(u,v)for u,v in I.combinations(V,2)}
def bp(U,V):return {ed(u,v)for u,v in I.product(U,V)}
def cycle(V):return {ed(u,v)for u,v in zip(V,V[1:]+V[:1])}
def check(q):
 n,F,_=read_graph(D/q/'graph.json')
 lines=[l.split() for l in (D/q/'core.cnf').read_text().splitlines()if l and l[0]not in 'cp']
 assert all(x[-1]=='0' for x in lines)
 C={key(x[:-1])for x in lines}
 O=[validate_obstruction(n,F,o,set(F))for o in json.loads((D/q/'obstructions.json').read_text())]
 _,Q=partition_formula(n,F,O)
 assert C<={key(x)for x in Q}
 d=subprocess.run([sys.argv[2],str(D/q/'core.cnf'),str(D/q/'core.drat'),'-I'],capture_output=True,text=True,check=True)
 assert 's VERIFIED'in d.stdout.splitlines()
 print(q,n,len(F),len(C),'necessary clauses independently refuted')
 return n,set(F)
n,F=check('right')
Q=json.loads((D/'right-roles.json').read_text())
a,q,z,w=Q['roles'];R=Q['rim'];H=sorted(set(range(n))-set([a,q]+R))
U=set(H+R)
assert len(H)==5 and z in H and w in R
assert F==cl(H)|bp(H,R)|cycle(R)|{ed(a,q)}|bp([a],U-{z})|bp([q],U-{w})
for g in Q['limbs']:
 a2,q2,z2,w2=[g[x]for x in ('a','q','z','w')]
 r=g['R'][-5:];j=r.index(w2)-R.index(w);r=r[j%5:]+r[:j%5]
 h=sorted(set(g['R'][:-5]+g['dock'])-{z2})
 phi=dict(zip(R,r));phi.update(zip([a,q,z,w],[a2,q2,z2,w2]));phi.update(zip(sorted(set(H)-{z}),h))
 assert len(phi)==len(set(phi.values()))==12
 P={ed(*x)for x in g['edges']}|{ed(q2,z2)}
 assert {ed(phi[u],phi[v])for u,v in F}=={(u,v)for u,v in P if u in phi.values() and v in phi.values()}
print('Same induced right core in three guarded limbs.')
n,F=check('path')
a=json.loads((D/'path-origin.json').read_text());P={ed(*e)for p in a['pages']for e in p}
assert n==a['n']==15 and F==P|cl(a['probe']) and len(F-P)==1
print('The archived 15/72 path stays native; only this literal third edge is excluded.')
