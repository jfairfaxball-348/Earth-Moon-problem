"""Reconstruct unrestricted split constraints from Agent A's checked obstructions."""
from itertools import combinations
import base64,gzip,json,sys
from pathlib import Path
from pysat.card import CardEnc,EncType
from pysat.formula import CNF,IDPool
def E(F):return {tuple(f)for f in F}
def K(V):return set(combinations(sorted(V),2))
def is_subdivision(F):
 A={v:set()for f in F for v in f}
 for u,v in F:A[u].add(v);A[v].add(u)
 while (v:=next((v for v,N in A.items()if len(N)==2),None))is not None:
  a,b=A.pop(v)
  if b in A[a]:return False
  A[a].remove(v);A[b].remove(v);A[a].add(b);A[b].add(a)
 if len(A)==5:return all(len(B)==4 for B in A.values())
 if len(A)!=6:return False
 D=set(A);L=A[min(D)];R=D-L
 return len(L)==len(R)==3 and all(A[v]==(R if v in L else L)for v in A)
def cliques(U,N,k):
 if not k:yield ();return
 while len(U)>=k:
  u=min(U);U=U-{u}
  for C in cliques(U&N[u],N,k-1):yield (u,*C)
p=Path(__file__).resolve().parent
a=json.loads(gzip.decompress(base64.b64decode((p/'agent-a-subdivisions.b64').read_text())))
b=json.loads(Path(sys.argv[1]).read_text())
V=set(range(35));F=E(a['edges'])
assert F==E(b['edges'])|E(b['missing'])==E(b['target']['edges']) and a['n']==b['n']==35 and len(F)==188
P=list(E(b['edges_part'+str(i)]) for i in (1,2));assert P[0]|P[1]==E(b['edges']) and not P[0]&P[1]
assert all(b['nine'][u]!=b['nine'][v] for u,v in P[0]|P[1])
N={u:{v for v in V-{u} if tuple(sorted((u,v)))in F}for u in V}
Q=list(map(set,cliques(V,N,8))); assert not list(cliques(V,N,9))
I=IDPool(); C=CNF(); w={f:I.id(f)for f in sorted(F)}
count=0
for page in (0,1):
 L={f:(1-2*page)*z for f,z in w.items()}
 for S in (V,set(range(12)),*Q):
  D=[L[f]for f in sorted(K(S)&F)];capacity=3*len(S)-6
  if len(D)>capacity:C.extend(CardEnc.atmost(D,capacity,vpool=I,encoding=EncType.seqcounter).clauses)
 for j,S in enumerate(Q):
  for v in sorted(V-S):
   if len(S-N[v])!=1:continue
   t,=S-N[v];T=V-(S-{t});x={u:I.id((page,j,v,u))for u in sorted(T)}
   C.extend([[-x[t]],[x[v]]]);count+=1
   for u,z in sorted(K(T)&F):
    l=L[u,z];C.extend([[-l,-x[u],x[z]],[-l,x[u],-x[z]]])
assert count==60
assert len(a['kur'])==358
for j,B in a['kur']:
 B=E(B);assert j in (0,1) and B<=F and is_subdivision(B)
 C.append([(2*j-1)*w[f]for f in sorted(B)])
C.to_file(sys.argv[2])
print(f'Checked {count} separation implications and {len(a["kur"])} actual subdivisions; {C.nv} variables, {len(C.clauses)} clauses.')
