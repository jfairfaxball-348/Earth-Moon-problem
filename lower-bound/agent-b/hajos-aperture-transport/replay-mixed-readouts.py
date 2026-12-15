"""Verify the 12/55 -> 13/63 -> 13/64 native reserve ladder."""
import sys,json
from itertools import combinations
import networkx as nx
D,E,F=[json.load(open(p))for p in sys.argv[1:4]]
guards=set(range(5,11));rim=set(range(5))
def proper(w,palette,A,n):
 assert len(w)==n and set(w)<=set(range(palette)) and all(w[u]!=w[v]for u,v in A)
def chk(d,counts):
 n=d['n'];A=set(map(tuple,d['edges']));P=[set(map(tuple,p))for p in d['pages']]
 assert P[0]|P[1]==A and not P[0]&P[1] and len(A)==len(d['edges'])
 assert list(map(len,P))==counts and d['status']=='CONTROL'
 for p,r in zip(P,d['rot']):
  assert len(r)==n
  t=nx.PlanarEmbedding();t.set_data(dict(enumerate(r)));t.check_structure();assert {tuple(sorted(e))for e in t.edges}==p
 proper(d['word9'],9,A,n)
 return A,P
A,P=chk(D,[28,27]);B,Q=chk(E,[31,32]);C,R=chk(F,[32,32])
assert (D['n'],E['n'],F['n'])==(12,13,13)
path=[0,4,3,2,1];assert D['path']==E['path']==F['path']==path
hole=(5,6); assert D['guard_cut']==E['guard_cut']==F['guard_cut']==list(hole)
G0={tuple(sorted(e))for e in combinations(guards,2)}-{hole}
G0|={(u,v)for u in rim for v in guards}|{tuple(sorted((a,b)))for a,b in zip(path,path[1:])}
L=set(range(5,11))-{7}
assert A==G0|{(u,11)for u in L|{0,2}}
assert B==A|{(u,12)for u in L|{2,3}}|{(11,12)}
assert C==B|{hole}
assert {e for e in Q[0] if e[1]<12}==P[0]|{(2,6)}
assert {e for e in Q[1] if e[1]<12}==P[1]-{(2,6)}
assert R[0]==Q[0]|{(11,12)} and R[1]==(Q[1]-{(11,12)})|{hole}
assert all((path.index(u)-path.index(v))%2 for u,v in [(0,2),(2,3)])
# At most eight hues after the guard restoration forces the path
# to alternate its two remaining hues, so both adjacent readers
# must use the same sole omitted guard hue. Before restoration,
# alternating at seven hues similarly forces identical sole lists.
w=[5,5,6,5,6,0,0,1,2,3,4,1,7];proper(w,8,B,13)
# In the active split-palette mode both readers really have the same
# two-element lists. Both assignments to the readouts extend.
p=[6,8,7,6,7,0,1,2,3,4,5]
row=[{u for u,v in B if v==i and u<11}for i in (11,12)]
assert all(set(range(9))-{p[u]for u in t}=={2,8}for t in row)
for v in ([2,8],[8,2]):proper(p+v,9,B,13)
# Optional labelled critical core. It is K5 join Hajós(K4,K4).
if len(sys.argv)>4:
 H=json.load(open(sys.argv[4]));I,IP=chk(H,list(map(len,H['pages'])))
 assert I<=C and set(map(tuple,H['dropped']))==C-I
 J=nx.Graph();J.add_edges_from(I)
 assert len(J)==12 and J.degree(3)==9
 K={u for u,v in J.degree()if v==11};assert K==L
 private={0,2,3,4,7,11,12}
 assert {e for e in I if set(e)<=private}==(
    {tuple(sorted(e))for V in ({0,4,7,3},{3,2,11,12})for e in combinations(V,2)}-{(0,3),(3,11)}
 )|{(0,11)}
 W={tuple(map(int,k.split(','))):w for k,w in H['edge_deleted_word8'].items()}
 assert set(W)==I
 for e,w in W.items():proper(w,8,I-{e},13)
 print('12/56 active critical core plus one isolated old label; all 56 deletion words checked.')
print('12/55 readout, 13/63 exact eight, 13/64 exact nine. Two opposite live reserve assignments checked.')
