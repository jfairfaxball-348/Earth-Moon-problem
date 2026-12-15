"""Replay a genuinely cross-wing private graft and its exact four-bit transfer table."""
from pathlib import Path
from itertools import combinations,product
import json,networkx as nx
ROOT=Path(__file__).resolve().parent
def load(path):return json.loads(path.read_text())
def es(a):return {tuple(e)for e in a}
def e(u,v):return tuple(sorted((u,v)))
D=load(ROOT/'hybrid-two-middle-comparison.json')
G=load(ROOT/'graft-47-neutral-control.json')
U=load(ROOT.parent/'2026-12-15-critical-ternary-carriers'/'critical-donor-17.json')
F=es(U['edges']);H=es(D['edges'])
cut={tuple(q['cut'])for q in D['seams']};B=[tuple(q['bridge'])for q in D['seams']]
assert cut=={(0,13),(1,7)} and B==[(0,25),(7,37)]
assert G['fold']==[20,25] and G['n']==46
m=list(range(D['n']));m[20]=25
I={u:i for i,u in enumerate(sorted(set(m)))}
J=[I[v]for v in m];assert J==G['old_to_new'] and (20,25)not in H
drop=es(G['details']['shed'])
assert drop=={(2,25),(11,25),(14,25)}
P=[es(p)for p in G['pages']];E=es(G['edges'])
assert E==P[0]|P[1] and not P[0]&P[1] and len(E)==234
assert E=={e(I[a],I[b])for a,b in {e(m[u],m[v])for u,v in H}-drop}
assert list(map(len,P))==[121,113]
for j,p in enumerate(P):
 A=nx.PlanarEmbedding();A.set_data(dict(enumerate(G['rot'][j])));A.check_structure()
 assert {e(u,v)for u,v in A.edges}==p
assert max(map(len,nx.find_cliques(nx.Graph(sorted(E)))))==7
L=D['contact_flags'];assert L==[[33,34],[17,18,19],[20,21,22],[45,46]]
assert G['flags']==[[J[u]for u in q]for q in L]
def near(T):
 return {u for u in range(17)if any(e(J[u],J[v])in E for v in T)}
assert near(L[1])==set(range(17))
allowed=set(range(17))-near(L[2])
assert allowed=={2,11,14}
assert all(e(J[u],J[v])in E for u,v in combinations(sorted(allowed),2))
assert e(J[17],J[20])in E and near(L[2])>={13}
assert J[25]==J[20] and all(e(J[u],J[v])in E for u,v in B)
assert {e(J[u],J[v])for u,v in F-cut}<=E
# Losing a hue in an outer wing forces each of its only cut-pair's endpoints
# to agree. The old 11-site outer wings and their cover remain unchanged.
for o,T0 in enumerate([L[0],L[3]]):
 original=({v for e0 in D['maps'][o]for v in [e0[1]]}|{(13,1)[o]})-set(T0)
 assert len(original)==11
 assert all(any(e(J[u],J[v])in E for v in T0)for u in original)
 # Every original local wing edge is retained.
 assert {e(J[u],J[v])for u,v in H if {u,v}<=original}<=E
# Last case 0111: the right flag lets us restore (1,7) to the middle
# because the bridge makes its ends distinct. With two unequal central
# guard hues, hue A is absent and hue B occurs only at one of {2,11,14},
# which is a clique. The 8-critical one-edge deletion forces hue B to
# occur. Removing its unique representative leaves a seven-colour problem.
F1=F-{(0,13)}
L7=set(range(3,10));R7=set(range(10,17))
for S in [L7,R7]:assert set(combinations(sorted(S),2))<=F1
for a,u,v in [(0,3,10),(1,4,11),(2,5,12)]:
 assert {w for w in L7 if e(a,w)not in F1}=={u}
 assert {w for w in R7 if e(a,w)not in F1}==({v,13}if a==0 else {v})
 assert e(u,v)in F1
# If the representative is 2, the intact anchor 1 and its two forced
# copies 4,11 conflict with edge (4,11). If it is 11 or 14, all three
# anchors are present. L7 pins them to three distinct hues. In R7 minus
# that representative the three anchor hues can appear only at site13
# (hue of anchor0), since each usual copy conflicts with its bridge.
# Six-clique R minus one site therefore has <=5 hues. Both impossible.
assert allowed=={2,11,14} and (1,7)in cut and (0,13)in cut
expected={}
for p in product('01',repeat=4):
 z=''.join(p);l,a,b,r=[x=='1'for x in p]
 if l and b:expected[z]='grafted left endpoint'
 elif l and a and r:expected[z]='left/right bridges with central A active'
 elif a and b and r:expected[z]='middle seven-colour residual'
assert set(expected)=={'0111','1010','1011','1101','1110','1111'}
W=G['flag_words'];assert set(W)=={''.join(p)for p in product('01',repeat=4)}-set(expected)
for z,w in W.items():
 assert len(w)==46 and all(0<=u<9 for u in w)and all(w[a]!=w[b]for a,b in E)
 assert z==''.join(str(int(len({w[v]for v in S})==1))for S in G['flags'])
print('46/234 [121+113]: K8-free, exact nine, exact 10 flags with one lost and one gained')

# Re-open two of the dropped spokes on the other page.
D2=load(ROOT/'graft-47-tightened-control.json')
restored=es(D2['restored']);assert restored=={(2,25),(14,25)}
added={e(J[u],J[v])for u,v in restored}
Q=[es(q)for q in D2['pages']];F2=es(D2['edges'])
assert Q==[P[0],P[1]|added] and Q[0]|Q[1]==E|added==F2 and not Q[0]&Q[1]
assert D2['old_to_new']==J and D2['flags']==G['flags'] and tuple(map(len,Q))==(121,115)
for j,p in enumerate(Q):
 A=nx.PlanarEmbedding();A.set_data(dict(enumerate(D2['rot'][j])));A.check_structure()
 assert {e(u,v)for u,v in A.edges}==p
assert max(map(len,nx.find_cliques(nx.Graph(sorted(F2)))))==7
def near2(A):
 return {u for u in range(17)if any(e(J[u],J[v])in F2 for v in A)}
assert set(range(17))-near2(L[2])=={11}
# Now if both middle flags are active, their hues are distinct. A is
# excluded everywhere, and B can only occur at 11. Either deleting 11
# or giving it the B hue would leave a seven-colouring of F-cut-11.
# This is impossible even without any outer activation: the left K7
# pins anchors 0,1,2 to three DIFFERENT hues (at sites 3, {4,7}, 5).
# In the right K6 minus 11, the only available pinned hue is anchor 0
# at site 13. Its other candidate site 10 is blocked by 3-10, and
# anchor 2's only candidate 12 is blocked by 5-12. Six pairwise
# adjacent vertices then have only five hues (that one plus four).
left=tuple(range(3,10));right=tuple(v for v in range(10,17)if v!=11);Z=F-cut
assert set(combinations(left,2))|set(combinations(right,2))<=Z
assert [{v for v in left if e(a,v)not in Z}for a in range(3)]==[{3},{4,7},{5}]
assert [{v for v in right if e(a,v)not in Z}for a in range(3)]==[{10,13},set(),{12}]
assert {(3,10),(5,12)}<=Z
W=D2['flag_words'];assert set(W)==(set(G['flag_words'])-{'0110'})==set(D['flag_words'])-{'1010'}
for z,w in W.items():
 assert len(w)==46 and all(0<=c<9 for c in w)and all(w[u]!=w[v]for u,v in F2)
 assert z==''.join(str(int(len({w[u]for u in S})==1))for S in D2['flags'])
print('46/236 [121+115]: K8-free, exact nine, strictly removes 1010 from the 47/237 atlas')
