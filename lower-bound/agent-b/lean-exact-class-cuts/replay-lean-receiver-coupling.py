"""Replay the drawable fourth restriction on the lean board."""
from itertools import combinations
from pathlib import Path
import json,sys,subprocess,tempfile,networkx as nx
a,b=map(lambda f:json.loads(Path(f).read_text()),sys.argv[1:3])
E,F=[set(map(tuple,g['edges']))for g in (a,b)]
P,Q=[[set(map(tuple,p))for p in g['pages']]for g in (a,b)]
n=b['n'];assert (a['n'],len(E),n,len(F))==(40,212,41,221)
assert list(map(len,Q))==[109,112] and not Q[0]&Q[1] and Q[0]|Q[1]==F
assert all(nx.check_planarity(nx.Graph(sorted(p)))[0]for p in Q)
assert [{e for e in p if e[1]<40}for p in Q]==P
u,v=b['ends'];T=b['taps'];assert sorted((u,v))==[38,39] and len(set(T))==7 and all(0<=t<37 for t in T)
assert F==E|{(x,40)for x in [u,v,*T]}
assert max(map(len,nx.find_cliques(nx.Graph(sorted(F)).subgraph({u,v,*T}))))<=6
w=b['blocked'];assert len(w)==40 and all(w[a]!=w[b]for a,b in E)
assert w[u]!=w[v] and set(range(9))-{w[t]for t in T}=={w[u],w[v]}
for e,k in [((u,40),w[u]),((v,40),w[v])]:
 q=w+[k];assert all(q[a]!=q[b]for a,b in F-{e})
out=b['word9'];assert len(out)==41 and set(out)==set(range(9)) and all(out[a]!=out[b]for a,b in F)
K=b['frozen_hues'];assert len(set(K))==len(K)==6
for i,q in zip(K,b['drop_class_lifts'],strict=True):
 assert len(q)==41 and all(q[a]!=q[b]for a,b in F)
 for k in K:
  if k!=i:assert [u for u in range(37)if q[u]==k]==[u for u in range(37)if w[u]==k]
M=b['clique_normalization'];V=[u for u,k in M];W=[k for u,k in M]
assert len(set(V))==len(set(W))==len(M)
assert all(w[u]not in K and k not in K for u,k in M)
assert set(combinations(sorted(V),2))<=F
# Normalizing the unfixed hues on this clique loses no possible model.
C=lambda u,k:9*u+k+1
B=[tuple(C(u,k)for k in range(9))for u in range(n)]+[(-C(u,i),-C(u,j))for u in range(n)for i,j in combinations(range(9),2)]
B += [(-C(u,k),-C(v,k))for u,v in sorted(F)for k in range(9)]
B += [(C(u,k)if w[u]==k else -C(u,k),)for k in K for u in range(37)]
B += [(C(u,k),)for u,k in M]
with tempfile.TemporaryDirectory()as tmp:
 p=Path(tmp)/'lean.cnf'
 p.write_text(f'p cnf {9*n} {len(B)}\n'+'\n'.join(' '.join(map(str,c))+' 0'for c in B)+'\n')
 proof=Path(__file__).with_name('lean-coupling-proof.drat')
 z=subprocess.run([sys.argv[3]if len(sys.argv)>3 else 'drat-trim',str(p),str(proof)],capture_output=True,text=True)
 assert z.returncode==0 and 's VERIFIED'in z.stdout,z.stdout+z.stderr
print('41/221 [109+112]: jointly drawn comparison excludes the six-class fibre, every class deletion restores it.')
