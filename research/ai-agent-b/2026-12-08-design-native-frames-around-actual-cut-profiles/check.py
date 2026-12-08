"""Replay native profile cuts and the exact rank-eight branch lift."""
import argparse, importlib.util, itertools as it, json
from pathlib import Path
import networkx as nx

HERE=Path(__file__).resolve().parent
OLD=HERE.parent/'2026-12-08-build-roomier-split-branches-on-the-real-starter'/'check.py'
sp=importlib.util.spec_from_file_location('branch_replay',OLD)
old=importlib.util.module_from_spec(sp);sp.loader.exec_module(old)
edge,K,edges,pt=old.edge,old.K,old.edges,old.pentjoin

def graph(V,E):
    g=nx.Graph();g.add_nodes_from(V);g.add_edges_from(E);return g

def frame(s):
    V=set(range(12));p,q=s['p'],s['q'];P=list(map(edges,s['pages']))
    F=edges(s['edges']);Q=pt(list(range(7)),list(range(7,12)))
    assert p in range(7) and q in range(7) and p!=q
    assert set.union(*P)==F and not set.intersection(*P) and F<=Q
    assert edges(s['unremoved'])==Q and edges(s['holes'])==Q-F
    assert all(f in F for f in Q if set(f)&{p,q})
    assert all(nx.check_planarity(graph(V,E))[0] for E in P)
    W=[graph(V-{p,q},{f for f in E if not (set(f)&{p,q})}) for E in P]
    d=[]
    for x,y in sorted(Q-F):
        w=[j for j,G in enumerate(W) if not nx.has_path(G,x,y)]
        assert w;d.append([x,y,w])
    assert d==s['actual_hole_separation']
    c=s['nine'];assert len(c)==12 and all(c[u]!=c[v]for u,v in F) and 0<=min(c)<=max(c)<9
    return F,Q-F

def word_check_nonstar(z):
    F,H=frame(z['starter']);p,q=z['starter']['p'],z['starter']['q'];V=set(range(12));E=F.copy()
    B,bs=old.check_body(z['body']);s=z['shared_body_vertex'];A=z['tip_assignment'];n0=z['body']['n']
    assert len(A)==n0 and set(A)<={0,1}
    assert {tuple(b['tips']) for b in z['branches']}==H and len(z['branches'])==len(H)
    for a in z['branches']:
        x,y=a['tips'];M=a['map'];assert M[s]==q and {q}==set(M)&V and len(M)==len(set(M))==n0
        D={edge(M[u],M[v])for u,v in B}|{edge(p,v)for v in M}|{edge([x,y][h],v)for h,v in zip(A,M,strict=True)}
        assert D&F=={edge(p,q),edge(q,[x,y][A[s]])}
        assert D-F==edges(a['outside']);E|=D;V|=set(M)
    assert E==edges(z['edges']) and V==set(range(z['n']))
    c=z['colouring10'];assert len(c)==len(V) and 0<=min(c)<=max(c)<10 and all(c[u]!=c[v]for u,v in E)
    # In a nine-word, removing p's hue leaves at most eight on the frame.
    # If each old gap's x,y differs, this gives an eight-word of K6+C5.
    # If some old gap's x=y instead, its actual rank-eight body loses the
    # common hue as well as the pole hue and has only seven available.
    return bs

def inherited(z, Bs):
    # All arms have the same body, ownership and shared local vertex. Its
    # contribution table depends only on which of sorted (p,q,x,y) are in S.
    p,q=z['starter']['p'],z['starter']['q'];a=z['branches'][0];x,y=a['tips']
    assert p<q<x<y
    M=a['map'];base={p,q,x,y};U=edges(a['outside']);seen=set(range(12));parts=[]
    for B in Bs:
        V=base|{M[v]for v in B};S=seen&V
        assert S==base if not parts else S==(V&parts[-1][0])
        L=U&K(V);U-=L;seen|=V;parts.append((V,S,L))
    assert not U
    rec=[]
    for V,S,L in reversed(parts):
        Q=old.opt_table(V,S,L,rec);rec=[(sorted(S),Q)]
    assert rec[0][0]==[p,q,x,y]
    Q=rec[0][1]
    B=[]
    for a in z['branches']:
        x,y=a['tips'];assert p<q<x<y;B.append(([p,q,x,y],Q))
    return old.opt_table(list(range(12)),[],edges(z['starter']['edges']),B)[0][3]

def local_controls():
    z=json.loads((HERE/'quiet-starters-and-unmounted-cartridges.json').read_text())
    for a in z['starters']:
        F=old.check_starter(a);W=list(map(edges,a['pages']));p=a['p']
        assert len(F) in (46,51) and not set.intersection(*W) and set.union(*W)==F
        assert all(nx.check_planarity(graph(range(12),G))[0]for G in W)
        assert a['quiet'] and all(v in a['tips'] and not any(v in f and p not in f for f in W[0]) for v in a['quiet'])
        c=a['nine'];assert all(c[u]!=c[v]for u,v in F)
        print('native quiet-tip starter',12,len(F),a['quiet'])
    for a in z['cartridges']:
        D,bs=old.check_body(a['body']);p,q=a['p'],a['q'];x,y=a['tips'];U=set(range(15));W=list(map(edges,a['pages']));E=edges(a['edges'])
        assert len(E)==83 and not set.intersection(*W) and set.union(*W)==E
        assert all(nx.check_planarity(graph(range(18),G))[0]for G in W)
        assert D==E&K(U)
        assert {edge(p,u)for u in U-{q}}=={f for f in E if p in f}
        assert all(sum(edge(t,u)in E for t in (x,y))==int(u!=q)for u in U)
        assert edge(x,y) not in E
        print('native unmounted 18/83 cartridge, actual common label',q)


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--data',type=Path,default=HERE);a=ap.parse_args()
    local_controls()
    sources=json.loads((a.data/'native-profile-frames.json').read_text())
    for s in sources:
        F,H=frame(s);print('native',12,len(F),'all',len(H),'gap pairs separated after the two real roots exit')
    for f in sorted(a.data.glob('profile-target-*.json')):
        z=json.loads(f.read_text());b=word_check_nonstar(z);d=inherited(z,b)
        assert d==z['density']['score'] and d<=-12
        print('exact',z['n'],len(z['edges']),'hereditary Euler score',d,'geometry not supplied')
if __name__=='__main__':main()
