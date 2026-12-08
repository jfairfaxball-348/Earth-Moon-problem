import json,itertools as I,importlib.util
from pathlib import Path
D=Path(__file__).resolve().parent
P=D.parent/'2026-12-08-force-palette-by-two-actually-overlapping-donors'
spec=importlib.util.spec_from_file_location('partial_verifier',P/'verify.py')
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
z=json.loads((D/'certificate.json').read_text())
def E(W):return {m.edge(*e)for e in W}
def norm(w):
 a={};return ''.join(str(a.setdefault(c,len(a)))for c in w)
def verify(z,check_guard=False):
 n=z['n'];Q=list(map(E,z['pages']));assert n==34 and not Q[0]&Q[1]
 for S,R in zip(Q,z['rotations']):m.rot(n,S,R)
 S=set.union(*Q);R=z['root'];a=z['common_exit'];T=z['port_order']
 assert R==[30,31,32,33]and T==R+[a]
 assert set(z['groups'][0])|set(z['groups'][1])==set(R)
 assert len(set(z['groups'][0])&set(z['groups'][1]))==2
 assert not any(set(f)<=set(R)for f in S)
 D0=m.known_donor(z['donor_recipe']);assert {e for e in S if e[1]<29}==D0
 p,q=z['residues'];H=set(z['shared']);assert H==set(range(29))-{p} and q==29
 lift=lambda v:q if v==p else v
 assert {m.edge(lift(u),lift(v))for u,v in D0}<=S and m.edge(p,q)in S
 assert all(m.edge(r,x)not in S for r in R for x in (p,q))
 U=[{v for v in H if not any(m.edge(v,r)in S for r in G)}for G in z['groups']]
 assert list(map(sorted,U))==z['exits']
 assert U[0]&U[1]=={a} and U[0]-U[1]and U[1]-U[0]
 # If one triple agrees its hue must appear in the corresponding
 # exit set or the two adjacent rank-nine residues would share it.
 # Two jointly agreeing triples share roots, so both demand one hue.
 K={norm(w)for w in I.product(range(5),repeat=5)}-{'00001'}
 W=z['exact_words_expected'];assert len(K)==51 and set(W)==K
 for k,w in W.items():
  assert len(w)==n and set(w)<=set(range(9))and all(w[u]!=w[v]for u,v in S)
  assert norm([w[v]for v in T])==k
 print('VERIFIED joint body',n,len(S),list(map(len,Q)),list(map(sorted,U)),len(W))
verify(z)
