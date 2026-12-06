"""Portable verification of all allocations within two transfers and arbitrary embeddings."""
import argparse,gzip,itertools as it,json
from pathlib import Path
from verify_all_embedding_chords import doc,kuratowski

def main():
 p=argparse.ArgumentParser();p.add_argument('archive',type=Path);a=p.parse_args()
 with gzip.open(a.archive,'rt') as f:q=json.load(f)
 C=q['base'];doc(C)
 n=C['n'];P=[set(map(tuple,L)) for L in C['base']];E=P[0]|P[1];U=set(it.combinations(range(n),2))-E
 J={};F={};W={};M={e:j for j,L in enumerate(P) for e in L}
 for r in q['single_transfer_failures']:
    e=tuple(r['edge']);j=r['page'];K=set(map(tuple,r['certificate']))
    assert e in E and M[e]!=j and e in K and K<=P[j]|{e} and e not in J
    kuratowski(K);J[e]=(j,K)
 for r in q['joint_transfer_failures']:
    b=tuple(map(tuple,r['moves']));j=r['page'];K=set(map(tuple,r['certificate']))
    assert b not in F and j in (0,1);F[b]=(j,K)
 for r in q['scopes']:
    b=tuple(map(tuple,r['moves']));assert b not in W;W[b]=r
 K0={tuple(r['edge']):[set(map(tuple,x)) for x in r['forbidden']] for r in C['forbidden']}
 V=[];counts=[0]*3
 for k in range(3):
  for B in it.combinations(sorted(E),k):
    D=[(P[j]-{e for e in B if M[e]==j})|{e for e in B if M[e]!=j} for j in (0,1)]
    if any(e in J and J[e][1]<=D[J[e][0]] for e in B):counts[0]+=1;continue
    if B in F:
       j,K=F[B];assert K<=D[j];kuratowski(K);counts[1]+=1;continue
    assert B in W
    t=W[B];V.append(B);S=[set(map(tuple,L)) for L in t['addable']];R={}
    for j,e,A in t['extra_forbidden']:
       e=tuple(e);K=set(map(tuple,A));assert j in (0,1) and e in U and e not in S[j] and e in K and K<=D[j]|{e} and (j,e) not in R
       kuratowski(K);R[j,e]=K
    for j in (0,1):
       assert S[j]<=U
       for e in U-S[j]:
          assert (j,e) in R or e in K0 and K0[e][j]<=D[j]|{e}
    c=t['colouring'];assert len(c)==n and all(type(x)==int and 0<=x<8 for x in c) and all(c[u]!=c[v] for u,v in E|S[0]|S[1])
    counts[2]+=len(R)
 assert len(V)==len(W)
 print('transfer cases:',sum(counts[:2])+len(W),'persistent cuts:',counts[0],'new transfer cuts:',counts[1],'eight-colour covers:',len(W),'new chord cuts:',counts[2])
if __name__=='__main__':main()
