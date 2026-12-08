"""Independent replay of real reserve fans and the whole one-batch rank argument."""
import importlib.util,itertools as it,json
from pathlib import Path
import networkx as nx
HOME=Path(__file__).resolve().parent
OLD=HOME.parent/'2026-12-08-design-native-frames-around-actual-cut-profiles'/'check.py'
s=importlib.util.spec_from_file_location('profile_replay',OLD)
prior=importlib.util.module_from_spec(s);s.loader.exec_module(prior)
K,edge,es,dp=prior.K,prior.edge,prior.edges,prior.old.opt_table

def graph(V,E):
    g=nx.Graph();g.add_nodes_from(V);g.add_edges_from(E);return g

def actual_fans(z):
    n=z['n'];V=set(range(n));P=list(map(es,z['pages']));E=es(z['edges'])
    assert n==14 and len(E)==69 and not set.intersection(*P) and set.union(*P)==E
    assert all(nx.check_planarity(graph(V,W))[0]for W in P)
    p,q,x=z['p'],z['q'],z['x'];W=set(z['w']);F=V-W;A=E&K(F)
    R={v for v in F-{p,q,x} if edge(x,v)not in A}
    assert len(R)==3
    assert E-A==K(W)|{edge(w,v)for w in W for v in R|{p,q}}
    assert all(edge(p,v) in A for v in F-{p})
    c=z['nine'];assert len(c)==n and 0<=min(c)<=max(c)<9 and all(c[u]!=c[v]for u,v in E)
    # Each exterior route is checked on original labels. Both old gaps
    # could be restored against a first dense cap; do not treat this as protected.
    a,b=sorted(W)
    routes=[]
    for v,other in [(a,b),(b,a)]:
        M=V-{p,q,other}
        routes.append([nx.has_path(graph(M,D&K(M)),x,v)for D in P])
    assert (routes[0][0] and routes[1][1]) or (routes[0][1] and routes[1][0])
    return list(map(len,P)),sorted(R)

def exact_batch(z):
    f=z['starter'];F,H=prior.frame(f);p,q=f['p'],f['q'];x=z['batch_probe'];W=z['private_reserve'];M=z['body_map'];d=z['body']['n']
    assert {x}==set.intersection(*map(set,H));R=set(z['all_missing_right'])
    assert R==set.union(*map(set,H))-{x}
    assert set(M)&set(range(12))=={q} and len(M)==len(set(M))==d and M[z['body']['root']]==q and W in M and W!=q
    B,Bags=prior.old.check_body(z['body'])
    D={edge(M[u],M[v])for u,v in B}|{edge(p,u)for u in M}|{edge(x,u)for u in M if u!=W}|{edge(v,W)for v in R}
    A=es(z['branch_edges']);E=es(z['edges']);assert D-F==A and F|D==E
    assert max(max(e)for e in E)+1==z['n']==len(set(M)|set(range(12)))
    c=z['colouring10'];assert len(c)==z['n'] and 0<=min(c)<=max(c)<10 and all(c[u]!=c[v]for u,v in E)
    # The pole consumes one of nine colours. Some gap must then have a match;
    # every donor body vertex sees that hue through x or the single fan.
    assert all(W in {M[u]for u in Q}for Q in z['body']['all_cliques_at_least7'])
    room=[];seen=set(range(12));memo=[]
    for B in Bags:
        V={p,q,x}|{M[v]for v in B}
        if W in V:V|=R
        S=V&seen;assert not room or S==(V&room[-1][0]);L=A&K(V);A-=L;seen|=V;room.append((V,S,L))
    assert not A
    for V,S,L in reversed(room):memo=[(sorted(S),dp(V,S,L,memo))]
    found=dp(range(12),[],F,memo)[0][3]
    assert found==z['density']['score'] and found<=-12
    return z['n'],len(E),found

def main():
    for z in json.loads((HOME/'native-A-linked-reserve-fans.json').read_text()):
        print('native 14/69 linked reserve fans',actual_fans(z))
    for f in sorted(HOME.glob('profile-*.json')):
        z=json.loads(f.read_text())
        bags=prior.word_check_nonstar(z);e=prior.inherited(z,bags)
        assert e==z['density']['score'] and e<=-12
        print('exact routed-cap target',z['n'],len(z['edges']),'hereditary Euler score',e,'full geometry open')
    for f in sorted(HOME.glob('exact-*.json')):
        print('exact single batched target, no full geometry supplied:',exact_batch(json.loads(f.read_text())))
if __name__=='__main__':main()
