"""A pure combinatorial ten-colour proof for four undecided 33-site splits."""
from pathlib import Path
from itertools import combinations,product
import json
from rotation_replay import edge,verify_pages
from selector_replay import word
D=json.loads(Path(__file__).with_name('cores.json').read_text())
def K(S):
    return set(combinations(sorted(S),2))
W=D['wire'];R=set.union(*verify_pages(W));I=set(W['body']);hi,lo=W['ports']
B={e for e in R if set(e)<=I}
assert len(I)==11 and len(B)==50 and word(13,B,8) is None
T={u for u in I if edge(u,lo)in R}
assert len(T)==2 and R==B|{edge(u,lo)for u in T}|{edge(u,hi)for u in I-T}
nproof=0
for q in D['rows']:
    d=q['frame'];A=d['source']['host'];a=A['old'];E0=set.union(*verify_pages(a))
    assert a['n']==12 and word(12,E0,8) is None
    u,v,w=A['guards'];L=d['old'] if 'old'in d else set(range(12))
    L=set(range(12));C=set(A['contacts'])
    assert C<=L
    Q=E0|{edge(t,u)for t in L-C}|{edge(t,s)for t,s in product(C,(v,w))}
    P={int(k):x for k,x in d['wire_map'].items()}
    assert set(P)==set(range(13)) and len(set(P.values()))==13 and {P[hi],P[lo]}=={v,w}
    Q|={edge(P[i],P[j])for i,j in R}
    nc=q['removed_cap'];H=set(d['guards'])-{u,v,w,nc};assert len(H)==4
    Q|=K(H)|{edge(t,s)for t,s in product(H,(u,v,w))}
    J={x:i for i,x in enumerate(q['old_label_map'])}
    G={tuple(e)for e in q['edges']}
    assert q['n']==len(J)==33 and nc==15 and nc not in J
    assert {edge(J[x],J[y])for x,y in Q}<=G
    H2=H|{u,v,w};assert len(H2)==7
    R0={J[i] for i in (31,32,33)};assert K(R0)<=G
    for i in R0:
        assert all(edge(J[t],i)in G for t in H2-{P[hi]})
        assert edge(J[P[hi]],i)in G or all(edge(J[P[t]],i)in G for t in T)
    # Both pairs u-v,u-w cover a rank-nine donor if equal. v-w cover
    # the second donor under equality. The real K4 makes seven marked
    # hues. Each receiver avoids all seven, directly or by the two proxies.
    # Its triangle needs three hues, so nine are impossible.
    w10=q['word10']
    assert len(w10)==33 and all(0<=c<10 for c in w10)
    assert all(w10[x]!=w10[y]for x,y in G) and min(sum(v in e for e in G) for v in range(33))>=9
    nproof+=1
assert nproof==4
print('four bare 33-vertex cores each require exactly ten; geometry undecided')
R=[{tuple(e)for e in x['edges']}for x in D['rows']]
for i,j,P in ((0,1,{30:31,31:30}),(2,3,{30:32,31:30,32:31})):
    assert {edge(P.get(a,a),P.get(b,b))for a,b in R[i]}==R[j]
assert len(R[0])!=len(R[2])
print('two underlying graphs only: 33/176 and 33/177, modulo receiver permutation')
