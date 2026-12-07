import itertools as it
import json
from pathlib import Path
import networkx as nx

P=Path(__file__).resolve().parent
def edge(u,v):
    assert u!=v
    return tuple(sorted((u,v)))

def clique(W):
    return set(it.combinations(sorted(W),2))

def circle(L):
    return {edge(u,L[i-1])for i,u in enumerate(L)}

def plane(n,W):
    J=nx.Graph()
    J.add_nodes_from(range(n))
    J.add_edges_from(W)
    ok,A=nx.check_planarity(J)
    assert ok
    A.check_structure()
    return A

def parents():
    R=P.parent
    for f in (R/'2026-12-07-one-packet-pole-rim'/'control.json',R/'2026-12-07-two-pole-sewing'/'two-poles.json'):
        q=json.loads(f.read_text())['target']
        E=set(map(tuple,q['edges']))
        x,y=q['donor_centres']
        r=q['omitted_regulator']
        A=set(q['packet_visible'])
        B=set(q['packet_missed'])
        H=A|B
        F=set(range(q['n']))-H
        U={e for e in E if set(e)<=F}
        W={e for e in E if set(e)<=H}
        assert not A&B and len(H)==11 and len(F)==12 and {r,x,y}<=F
        assert len(U)==59 and len(W)==50
        assert {e for e in U if set(e)<={r,x,y}}=={edge(x,y)}
        assert E-U-W=={edge(r,v)for v in B}|{edge(w,v)for w in (x,y)for v in A}
    q=json.loads((R/'2026-12-07-one-packet-pole-rim'/'control.json').read_text())['target']
    E={tuple(e)for e in q['edges']if max(e)<12}
    z=json.loads((P/'pole-rim-backbone.json').read_text())
    W=[set(map(tuple,z['edges_part'+str(i)]))for i in (1,2)]
    assert W[0]|W[1]==E and not W[0]&W[1] and list(map(len,W))==[29,30]
    for j,L in enumerate(W):
        A=plane(12,L)
        seen=set()
        faces=[A.traverse_face(u,v,seen)for u in A for v in A[u]if (u,v)not in seen]
        assert sorted(map(len,faces))==([3]*18+[4] if j==0 else [3]*20)

def check(f):
    z=json.loads(f.read_text())
    q=z['target']
    E=set(map(tuple,q['edges']))
    R=q['core']
    F=q['frame']
    k=10-len(R)
    x,y=q['donor_centres']
    r=q['omitted_regulator']
    C=set(q['packet_visible'])
    D=set(q['packet_missed'])
    H=sorted(C|D)
    assert len(C)==3 and len(D)==8 and not C&D and len(F)==2*k-1
    T=q['frame_ore']
    A,B=set(T['first_side']),set(T['second_side'])
    V=T['fresh']
    a,b=T['deleted']
    assert T['k']==k and set(V)==set(F[k:])and A|B==set(V)and not A&B
    assert min(len(A),len(B))>=2 and a in F[:k] and b in F[:k]
    W=clique(F[:k])-{edge(a,b)}|clique(V)|{edge(a,u)for u in A}|{edge(b,u)for u in B}
    assert x in F[:k] and x not in (a,b) and y in V
    if q['extra_frame_chord']:W.add(edge(x,y))
    assert W==set(map(tuple,q['frame_edges']))
    J=W|clique(R)|{edge(u,v)for u,v in it.product(R,F)if u!=r or v not in (x,y)}
    assert q['backbone_order']==len(R)+len(F) and q['backbone_edges']==len(J)
    assert len(J)<=6*q['backbone_order']-14
    Q=clique(H[5:])|circle(H[:5])|{edge(u,v)for u,v in it.product(H[:5],H[5:])}
    Q|={edge(r,u)for u in D}|{edge(s,u)for s,u in it.product((x,y),C)}
    assert E==J|Q and len(E)<=6*q['n']-12
    assert max(map(len,nx.find_cliques(nx.Graph(sorted(E)))))<9
    t=q['colouring10']
    assert len(t)==q['n'] and set(t)==set(range(10)) and all(t[u]!=t[v]for u,v in E)
    c=z['colouring9'];M=z['quotient_map'];n=z['n']
    W=[set(map(tuple,z['edges_part'+str(j)]))for j in (1,2)]
    assert not W[0]&W[1] and len(set.union(*W))==len(E)
    assert {edge(M[u],M[v])for u,v in set.union(*W)}==E and len(c)==n and set(c)==set(range(9))
    for A in W:
        plane(n,A)
        assert all(c[u]!=c[v]for u,v in A)
    print(f.name,n,list(map(len,W)),'exact ten',q['n'],len(E),'backbone',q['backbone_order'],len(J))

if __name__=='__main__':
    parents()
    for f in sorted(P.glob('control-*.json')):
        check(f)
