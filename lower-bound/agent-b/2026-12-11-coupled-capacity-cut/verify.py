"""Independent literal replay and diagram-free necessary-layer contradiction."""
import itertools as I,json
from pathlib import Path
from rotation_replay import verify_pages,edge
D=Path(__file__).parent
def K(V):return set(I.combinations(sorted(V),2))
def good(E,c,k):return all(type(v)==int and 0<=v<k for v in c) and all(c[u]!=c[v]for u,v in E)
z=json.loads((D/'gate.json').read_text());P=verify_pages(z);E=set.union(*P)
Q=verify_pages(z['probe'])
H=set(map(tuple,z['flags']))
assert z['n']==14 and len(E)==62 and set.union(*Q)==E|H and all(p<=q for p,q in zip(P,Q))
V=set(range(14));r,x=0,12;u,v=2,3;C={4,11,13};S={1,5,6,7,8,9,10}
assert {u,v,r,x}|C|S==V
N=lambda a:{v if a==u else u for u,v in E if a in (u,v)}
assert N(u)=={v}|S and N(v)=={u}|S and N(r)=={x}|C and N(x)=={r}|C
assert K(C)<=E
assert K([2,3,5,6,7,8,9,10])<=E and good(E,z['word'],8)
for a,b in [(u,v),(v,u)]:
 M={w:w for w in V};M[r]=a;M[x]=b
 F={edge(M[i],M[j])for i,j in E};Q=[1,2,3,6,7,8,9,10,13]
 assert K(Q)<=F
 assert {i for i in Q if edge(4,i)not in F}=={10}
 assert {i for i in Q if edge(5,i)not in F}=={1}
 assert {i for i in Q if edge(11,i)not in F}=={1,10}
 assert {(4,11),(5,11)}<=F
 # Three Hall lists after pinning the nine-clique make double occupancy impossible.
assert len(z['old_labels'])==14 and z['old_labels']==[0,1,2,3,4,6,7,8,9,10,11,12,13,15]
S0=json.loads((D/'binary-source.json').read_text());X=verify_pages(S0);XF={e for e in set.union(*X)if 11 not in e}
XL=sorted({u for f in XF for u in f});M0={v:i for i,v in enumerate(XL)}
U=set(S0['body']);pivot=S0['root'];uv=set(S0['old_edge'])
K6={v for v in U if sum(edge(v,u)in XF for u in U-{v})==10};C5=U-K6
assert len(K6)==6 and len(C5)==5
assert all(sum(edge(v,u)in XF for u in C5-{v})==2 for v in C5)
assert all(edge(v,u)in XF for v in K6 for u in U-{v})
assert all(edge(v,pivot)in XF for v in U-uv) and all(edge(v,pivot)not in XF for v in uv)
assert len(XF)==59
XF={edge(M0[a],M0[b])for a,b in XF}
# The induced 32-site shape is identical to the three-join of this gate
# with two actual 12/59 binary modules sharing only the palette edge.
def core(A):
 maps=[{int(u):v for u,v in m.items()}for m in A['replica_maps']]
 assert len(maps)==2 and set(maps[0].values())&set(maps[1].values())=={2,3}
 assert {q[M0[pivot]]for q in maps}=={0,13}
 assert all({q[M0[i]]for i in uv}=={2,3}for q in maps)
 w=z['old_labels'];E0={edge(w[u],w[v])for u,v in E}
 assert {0,13,2,3}<=set(w)
 E0|=set().union(*({edge(m[u],m[v])for u,v in XF}for m in maps))
 assert len(E0)==178 and len({u for t in E0 for u in t})==32
 F=set(map(tuple,A['edges']));assert E0<=F
 assert good(F,A['coloring'],10)
 return E0
for p in sorted(D.glob('palette-binary-splice-*.json')):
 a=json.loads(p.read_text());E0=core(a)
 assert (a['num_vertices'],len(a['edges']))==(34,189)
 print(p.stem,'34/189 exact ten; induced 32/178 obstruction')
for p in sorted(D.glob('critical-splice-*.json')):
 a=json.loads(p.read_text());base=json.loads((D/f"palette-binary-splice-{a['source_orientation']}.json").read_text())
 E0=core(base);S=a['source_labels'];E1={edge(S[u],S[v])for u,v in a['edges']}
 assert E0==E1 and a['num_vertices']==32 and good(set(map(tuple,a['edges'])),a['coloring'],10)
 print(p.stem,'32/178 exact ten, no biplanar partition')
print('native 14/62 gate; four literal probes coexist at 14/66')
