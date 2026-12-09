"""No SAT solver required: validate rotations and regenerate all joined words."""
import base64
import collections
import hashlib
import itertools
import json
import lzma
from pathlib import Path

HERE = Path(__file__).resolve().parent
B = json.loads((HERE / '55-298-triangle.json').read_text())
G = json.loads((HERE / '95-520-control.json').read_text())
A = json.loads((HERE.parent / '2026-12-09-return-cross-mount' / 'anchored-55-297.json').read_text())
SOURCE = HERE.parent.parent / 'agent-c' / '2026-12-09-signed-resolution' / 'certificate.xz.b64'
raw = base64.b64decode(SOURCE.read_text())
assert hashlib.sha256(raw).hexdigest() == '20364e4d004688f40bbc6474580bd444785968f27fd29cea0eec7e9a163ccf54'
C = json.loads(lzma.decompress(raw))


def edge(a, b):
    assert a != b
    return min(a,b), max(a,b)


def layers(obj):
    E = [set(map(tuple, p)) for p in obj['pages']]
    assert len(E)==2 and not E[0]&E[1]
    assert all(a<b for p in E for a,b in p)
    return E


def planar_rotation(n, P, R):
    assert len(R)==n
    D={(u,v)for u,row in enumerate(R)for v in row}
    assert len(D)==sum(map(len,R)) and {edge(u,v)for u,v in D}==P
    assert all((v,u)in D for u,v in D)
    todo=set(range(n))
    while todo:
        Q=[todo.pop()]
        for u in Q:
            for v in R[u]:
                if v in todo:
                    Q.append(v)
                    todo.remove(v)
        U={(u,v)for u in Q for v in R[u]}
        m=len(U)//2
        f=0 if U else 1
        while U:
            a,b=start=min(U)
            while True:
                U.remove((a,b))
                a,b=b,R[b][(R[b].index(a)+1)%len(R[b])]
                if (a,b)==start:
                    break
            f+=1
        assert len(Q)-m+f==2


def equalities(w, ports):
    return sum((w[a]==w[b])<<i for i,(a,b) in enumerate(ports))


def proper(w, pages, n):
    return len(w)==n and all(0<=i<9 for i in w) and all(w[a]!=w[b]for p in pages for a,b in p)


def remap(w,z,M,n):
    assert set(M)==set(range(len(z))) and len(set(M.values()))==len(z)
    T={}
    for a,b in M.items():
        if b<len(w):
            assert T.setdefault(z[a],w[b])==w[b]
    assert len(set(T.values()))==len(T)
    left=iter(c for c in range(9)if c not in T.values())
    for c in range(9):
        if c not in T:
            T[c]=next(left)
    u=list(w)+[-1]*(n-len(w))
    for a,b in M.items():
        u[b]=T[z[a]]
    assert u[:len(w)]==list(w) and all(0<=c<9 for c in u)
    return u


def forbidden_111(shape, source):
    Q=set.union(*layers(shape))
    M=shape['fold']
    # If all three NAND flags hold, each of the ten source groups has one hue.
    R=[{M[v]for v in p}for p in source['cls']]
    assert len(R)==10 and sum(map(len,R))==len(set.union(*R))
    allowed={frozenset(p)for p in shape['ports']}
    assert all(len(p)<=1 or frozenset(p)in allowed for p in R)
    assert all(any(edge(u,v)in Q for u in a for v in b)
               for a,b in itertools.combinations(R,2))


def signed_words():
    N,S,T=C['nand3'],C['signed'],C['tile']
    forbidden_111(N,C['source'])
    assert S['shared']==[0,1]
    M={int(k):v for k,v in S['map'].items()}
    v=S['split']
    E=set.union(*layers(S))
    assert set.union(*layers(N))<=E
    assert {edge(M[a],M[b])for a,b in T['ports'][:1]}=={tuple(S['ports'][0])}
    assert {edge(M[v],M[10])}=={tuple(S['ports'][1])}
    assert {edge(M[a],M[b])for a,b in T['ports'][1:]}==set(map(tuple,S['ports'][3:5]))
    q0,q1=layers(T)
    q1={edge(10 if a==v else a,10 if b==v else b)for a,b in q1}
    assert all(edge(M[a],M[b])in E for p in (q0,q1)for a,b in p)
    assert set.union(*layers(T))|{tuple(p)for p in T['ports']}==set(itertools.combinations(range(10),2))
    # Thus if u agrees, the split labels fuse in colour. If t,a,b all differ,
    # each of the ten original tile labels is forced to differ from the others.
    old={int(k):w for k,w in N['words'].items()}
    assert set(old)==set(range(7))
    split={int(k):w for k,w in C['split_words'][str(v)].items()}
    words={}
    for i,w in old.items():
        assert proper(w,layers(N),15) and equalities(w,N['ports'])==i
        for b in range(4):
            j=(i&1)|(b<<1)|((i&2)<<2)
            if j in split:
                y=remap(w,split[j],M,22)
                k=i|(b<<3)
                assert proper(y,layers(S),22) and equalities(y,S['ports'])==k
                words[k]=y
    want={k for k in range(32)if k&7!=7 and not(k&2 and not k&1 and not k&24)}
    assert set(words)==want and len(words)==26
    R=C['switch']
    Y={int(k):v for k,v in R['map'].items()}
    assert set(Y.values())&set(range(22))=={0,1} and {Y[0],Y[1]}=={0,1}
    assert all({edge(Y[a],Y[b])for a,b in p}|p==q for p,q in zip(layers(S),layers(R)))
    expected_ports=S['ports']+[list(edge(Y[a],Y[b])) for a,b in S['ports'][1:]]
    assert expected_ports==R['ports']
    sw={}
    for i,w in words.items():
        for j,z in words.items():
            if i&1==j&1:
                y=remap(w,z,Y,42)
                k=i|((j>>1)<<5)
                assert proper(y,layers(R),42) and equalities(y,R['ports'])==k
                sw[k]=y
    assert len(sw)==340
    return sw


old=layers(A)
Bmedia=layers(B)
new_contact=tuple(B['added'])
assert Bmedia==[old[0],old[1]|{new_contact}]
assert [len(p)for p in Bmedia]==[145,153]
for p,r in zip(Bmedia,B['rot']):
    planar_rotation(55,p,r)
tri=B['ports'][:3]
h=B['ports'][3]
assert {edge(a,b)for a,b in itertools.combinations(tri,2)} <= set.union(*Bmedia)
assert set(B['modes'])=={'000','001','010','100'}
Bports=[(a,h)for a in tri]
Btests=((0,19),(20,23),(21,22),(0,20),(12,23),(12,24))
oldmap={int(k):v for k,v in A['bmap'].items()}
for code,w in B['modes'].items():
    assert proper(w,Bmedia,55)
    assert all(w[oldmap[a]]!=w[oldmap[b]]for a,b in Btests)
    assert code==''.join(str(int(w[a]==w[h])) for a in tri)
assert proper(B['before']['011'],old,55)
assert equalities(B['before']['011'],Bports)==6

P=layers(G)
delset=[set(map(tuple,p))for p in G['removed']]
assert delset==[{(8,11),(11,19)},set()] and all(r<=p for p,r in zip(Bmedia,delset))
assert G['shared']==[3,18]
mapc={int(k):v for k,v in G['map'].items()}
assert set(mapc)==set(range(42)) and set(mapc.values())&set(range(55))==set(G['shared'])
assert [mapc[i]for i in [0,1]]==G['shared']
assert P==[(p-r)|{edge(mapc[a],mapc[b])for a,b in q}
           for p,q,r in zip(Bmedia,layers(C['switch']),delset)]
for p,r in zip(P,G['rot']):
    planar_rotation(95,p,r)
assert list(map(len,P))==[253,267]
E=set.union(*P)
assert set(itertools.combinations(range(8),2))<=E
for clone,gate,hue in [(9,11,1),(10,12,2)]:
    assert all((a,clone)in E for a in range(8)if a!=hue)
    assert all((a,gate)in E for a in range(8)if a not in {0,hue})
    assert (clone,gate)in E
assert (11,12)in E

Cw=signed_words()
portorder=[[mapc[a],mapc[b]]for a,b in C['switch']['ports']]+[[a,h]for a in tri if a!=G['shared'][0]]
assert G['ports']==portorder
obs=set()
for bw in B['modes'].values():
    for k,cw in Cw.items():
        if bool(k&1)!=(bw[3]==bw[h]):
            continue
        w=remap(bw,cw,mapc,95)
        assert proper(w,P,95)
        obs.add(equalities(w,portorder))
n_t=collections.Counter(k&1 for k in Cw)
assert n_t=={0:196,1:144}
assert len(obs)==732 and len({k>>1 for k in obs})==611
# In either arm, u AND NOT a AND NOT b demands t. The anchored triangle
# then forbids both other B agreements. Test the literal joint support.
for k in obs:
    for shift in [1,5]:
        demand=bool(k&(1<<shift) and not k&(3<<(shift+2)))
        if demand:
            assert k&1 and not k&(3<<9)
print("55/298 triangle: exact four modes; 95/520 joint chart: 732 full and 611 projected modes.")

# Compact OR: explicitly validate positive words forcing twelve spokes,
# and all matching-order obstructions for the naive two-port mount.
O=json.loads((HERE/'compact-or-screen.json').read_text())
OP=layers(O)
OE=set.union(*OP)
for p,r in zip(OP,O['rot']):
    planar_rotation(18,p,r)
assert list(map(len,OP))==[47,47]
assert set(itertools.combinations(range(8),2))<=OE
assert O['ports']==[[6,12],[3,15]]
site={int(k):w for k,w in O['singletons'].items()}
assert set(site)=={0,1,2,4,5,7,8,9,10,11}
for a,w in site.items():
    assert proper(w,OP,18) and equalities(w,O['ports'])==3
    assert w.count(w[a])==1
w=next(iter(site.values()))
assert {i for i,c in enumerate(w)if c==w[3]}=={3,15}
assert {i for i,c in enumerate(w)if c==w[6]}=={6,12}
assert all((a,clone)in OE for clone,hue in [(8,1),(9,2)] for a in range(8)if a!=hue)
assert all((a,gate)in OE for gate,hue in [(10,1),(11,2)] for a in range(8)if a not in {0,hue})
assert {(8,10),(9,11),(10,11)}<=OE
# The anchor covers its eight hues, hence a ninth occurs on one of
# clones 8,9 and gates 10,11 in every proper nine-colouring.
nbr,pos=O['positive_reader']
assert set(nbr)==set(site)|{12,15}
for w,k in zip(pos,[2,1]):
    assert proper(w,OP,18) and equalities(w,O['ports'])==k
    assert len({w[z]for z in nbr})<=8

NP=layers(C['nand2'])
expect=set()
for swap,flip0,flip1 in itertools.product(range(2),repeat=3):
    q=C['nand2']['ports'][swap][::(-1 if flip0 else 1)]+C['nand2']['ports'][1-swap][::(-1 if flip1 else 1)]
    expect.add(tuple(zip(q,sum(O['ports'],[]))))
seen=set()
for row in O['mounts']:
    m={int(k):v for k,v in row['map'].items()}
    assert set(m)==set(range(14)) and len(set(m.values()))==14
    match=tuple((next(v for v in m if m[v]==u),u)for u in sum(O['ports'],[]))
    seen.add(match)
    q=OE|{edge(m[a],m[b])for p in NP for a,b in p}
    assert len(q)==155
    d=row['certificate']
    a=d['a'];Y=set(d['Y'])
    assert len(Y)==8 and a not in Y and {edge(u,v)for u,v in itertools.combinations(Y,2)}<=q
    missing={c for c in Y if edge(a,c) not in q}
    c,=missing
    Z=set(d['merged_cliques'][str(c)])
    assert len(Z)==8 and not Z&(Y|{a})
    assert {edge(u,v)for u,v in itertools.combinations(Z,2)}<=q
    assert all(edge(a,v)in q or edge(c,v)in q for v in Z)
assert seen==expect and len(seen)==8
print("Compact OR: twelve mandatory reader contacts; eight labelled tight mounts have verified K9-link witnesses.")
