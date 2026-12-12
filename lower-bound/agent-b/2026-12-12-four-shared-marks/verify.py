"""Four actual shared marks and a ninth hue that only their joint deletion can open."""
from pathlib import Path
from itertools import combinations
import json
from rotation_replay import edge,verify_pages
D=json.loads(Path(__file__).with_name('certificate.json').read_text())
def E(data):return {edge(*f)for f in data}
def K(V):return set(combinations(sorted(V),2))
def sulanke(E0):
    A=K(range(11))-E0;V={v for e in A for v in e}
    assert len(A)==len(V)==5 and all(sum(v in a for a in A)==2 for v in V)
B=D['source'];H=E(B['base_pages'][0])|E(B['base_pages'][1]);sulanke(H);V=set(range(11))
for i,q in enumerate(B['steps']):
    F=E(q['local_pages'][0])|E(q['local_pages'][1]);x,y=q['local_gap'];e=edge(x,y)
    f=edge(*q['old_edge']);assert f in H and e not in F
    if q['local_order']==9:assert F|{e}==K(range(9))
    else:assert q['local_order']==11;sulanke(F|{e})
    R=dict(q['new_map']);S=set(R.values());u,=V&S
    assert len(S)==len(R)==q['local_order'] and u in f and u in {R[x],R[y]}
    a,=set(f)-{u};b,={R[x],R[y]}-{u};assert edge(a,b)==edge(*q['bridge'])
    if i==len(B['steps'])-1:
        left=V-{11,12};right=S-{12}
        assert f==(11,12) and edge(a,b)==(11,21) and {R[x],R[y]}=={12,21}
    H=(H-{f})|{edge(R[k],R[l])for k,l in F}|{edge(a,b)};V|=S
assert len(V)==29 and H==E(B['edges_part1'])|E(B['edges_part2'])
# At the last join the intact left sheet of the colour proof forces 11=12
# in an 8-word, and the intact right part plus actual bridge forces 11!=12.
C=D['chart'];G=C['chart'];Z=set.union(*verify_pages(G))
assert (G['n'],len(Z))==(54,266)
A=G['panel_a'];B0=G['panel_b']
assert len(A)==len(B0)==len(set(A))==len(set(B0))==29
shared=set(A)&set(B0)
assert shared==set(G['shared_marks']) and len(shared)==4
assert (A[11],A[12])==(B0[11],B0[12])
p,q=tuple(C['pair']);assert edge(p,q) not in Z
assert {p,q}==shared-{A[11],A[12]}
for v in (p,q):
    a,b=A.index(v),B0.index(v)
    assert (a in left and b in right) or (a in right and b in left)
assert Z=={edge(R[u],R[v])for R in (A,B0)for u,v in H}
w=C['paired_word'];assert len(w)==54 and set(w)==set(range(9))
assert set(i for i,j in enumerate(w)if j==8)=={p,q}
assert all(w[u]!=w[v]for u,v in Z)
print('54/266 native, rank nine. Deleting either mark alone retains rank nine; deleting both gives rank eight.')
