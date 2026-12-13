"""Independently check rotations, real overlaps and strict remote palette cuts."""
from pathlib import Path
from itertools import combinations
import json,base64,gzip
from rotcheck import planar_rotation,e
from colorproof import decision
P=Path(__file__).parent
D=json.loads(gzip.decompress(base64.b85decode(''.join((P/'checks.b85').read_text().split()))))
def N(w):
 K={};return [K.setdefault(c,len(K))for c in w]
def E(P):return {tuple(e)for e in P}
def W(w,F,n):
 assert len(w)==n and set(w)==set(range(9))and all(w[u]!=w[v]for u,v in F)
def no_nine(n,F,seed):
 if len(seed)>=10:
  assert len(set(seed))==len(seed) and all(0<=u<n for u in seed)
  assert {e(u,v)for u,v in combinations(seed,2)}<=F
 else:
  assert decision(n,F,9,tuple(seed))[0]is None
def quotient(n,F,P,L):
 M={u:u for u in range(n)};K={}
 for u,v in zip(P,L):M[u]=K.setdefault(v,u)
 V={u:i for i,u in enumerate(sorted(set(M.values())))}
 Q={e(V[M[u]],V[M[v]])for u,v in F}
 Q|={e(V[a],V[b])for a,b in combinations(K.values(),2)}
 return len(V),Q
if __name__=='__main__':
 C=D['old_core'];H=E(C['edges']);F0=H|{tuple(p)for p in C['virtual']}
 assert len(H)==59 and set(combinations(C['seed'],2))<=F0
 assert decision(15,F0,9,tuple(C['seed']))[0]is None
 # If the donor had an eight-word, recolouring its root with the
 # ninth hue would give a nine-word after both marked comparisons.
 for d in D['charts']:
  n=d['n'];Q=list(map(E,d['pages']));B=list(map(E,d['base_pages']))
  assert len(Q)==len(B)==2 and not Q[0]&Q[1] and not B[0]&B[1]
  F=Q[0]|Q[1];E0=B[0]|B[1]
  for p,r in zip(Q,d['rot']):planar_rotation(n,p,r)
  J={int(u):v for u,v in d['mapping'].items()};R=set(J.values());a=min(J[u]for u in J if u not in d['ports']);L=set(range(a))
  K=L&R
  assert K=={J[u]for u in d['ports']} and len(K)in (4,5,6)and L|R==set(range(n))
  A,Y=map(E,d['source_edges'])
  assert E0==A|{e(J[u],J[v])for u,v in Y}
  M=d['core_map'];assert {e(M[u],M[v])for u,v in H}<=E0
  R0=R-K;L0=L-K
  assert all(u in L0 and v in R0 for u,v in F-E0)
  r=tuple(d['held']);h=d['held_page'];assert r in Q[h] and r not in E0
  d0=d['remote'];U=d0['ports'];v=d0['pattern'];assert not (set(U)&set(r)) and set(U)&L0 and set(U)&R0
  assert len(set(U))==len(v)==len(U);assert v==N(v)
  W(d['after'],F,n);W(d['before'],F-{r},n);assert d['before'][r[0]]==d['before'][r[1]]
  w=d0['shown_before'];W(w,F-{r},n);assert N(w[u]for u in U)==v
  for j,w in enumerate(d0['omit_one_words']):
   W(w,F,n);assert all(w[u]==c for i,(u,c)in enumerate(zip(U,v))if i!=j)
  z,X=quotient(n,F,U,v);s=tuple(d['proof_seed'])
  no_nine(z,X,s)
  if 'signed_clause'in d:
   a=d['signed_clause'];T=a['literals'];leg=list(range(n))
   def root(u):
    while leg[u]!=u:u=leg[u]
    return u
   w=d0['shown_before']
   assert all((w[u]==w[v])==same for u,v,same in T)
   for j,w in enumerate(a['drop_one_words']):
    W(w,F,n)
    assert all((w[u]==w[v])==same for i,(u,v,same)in enumerate(T)if i!=j)
   for u,v,same in T:
    if same:leg[root(u)]=root(v)
   enc={u:i for i,u in enumerate(sorted({root(v)for v in range(n)}))}
   Z={e(enc[root(u)],enc[root(v)])for u,v in F|{(u,v)for u,v,same in T if not same}}
   no_nine(len(enc),Z,a['seed'])
   print('  signed clause:',T)
  print(f'{n}/{len(F)} exact-nine biplanar; a real cross edge removes a strictly {len(U)}-label remote mode, with all one-site restrictions surviving.')

 d=next(d for d in D['charts']if d['n']==32 and len(set().union(*map(E,d['pages'])))==178)
 f=json.loads((P/'protected-fold.json').read_text());M=f['fold'];n=f['n']
 assert len(M)==32 and set(M)==set(range(n))
 S=d['signed_clause']['literals'];assert len(S)==4 and all(same for u,v,same in S)
 T={e(u,v)for u,v,same in S}
 assert {e(u,v)for u,v in combinations(range(len(M)),2)if M[u]==M[v]}==T
 X=E(f['edges']);F=set().union(*map(E,d['pages']))
 assert X=={e(M[u],M[v])for u,v in F} and len(X)==169 and n==28
 assert tuple(f['held'])==e(*(M[u]for u in d['held']))
 w=f['word10'];assert len(w)==n and set(w)==set(range(10))and all(w[u]!=w[v]for u,v in X)
 K=f['protected_K9'];assert len(K)==len(set(K))==9
 A={e(u,v)for u,v in combinations(K,2)};assert A<=X
 assert {tuple(h)for h,w in f['delete_one_words']}==A
 for h,w in f['delete_one_words']:W(w,X-{tuple(h)},n)
 print('The 28/169 direct four-match fold, and every one of its non-nine subgraphs, keep a literal K9.')
