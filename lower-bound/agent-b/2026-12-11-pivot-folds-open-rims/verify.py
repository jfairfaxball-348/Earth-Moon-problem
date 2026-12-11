"""Independent replay of sparse pivot folds and native open fan joins."""
import itertools as I,json
from pathlib import Path
from rotation_replay import verify_pages,edge
from replay_compact_independent import words

def prove_source(d,E):
    w=d['word9'];n=d['n'];assert len(w)==n and set(w)==set(range(9))
    assert all(w[u]!=w[v]for u,v in E)
    S=d['sites'];P=d['pivot'];G=d['guards']
    assert len(P)==2 and len(S)==len(G)==3
    assert set(I.combinations(sorted(S),2))<=E
    for u,A in zip(S,G):
        V=sorted(A+P);assert len(V)==8 and len(set(V))==8
        assert set(I.combinations(V,2))<=E and all(edge(u,v)in E for v in A)
    # A proper eight-colouring fills every guard+pivot K8, so each probe
    # must take one of the two pivot colours. Their triangle forbids this.

def certify(d,E):
    n=d['n'];q=tuple(d['reserve']);a=d['rank9_before'];b=d['word9']
    assert q in E and len(a)==len(b)==n and set(a)==set(b)==set(range(9))
    assert a[q[0]]==a[q[1]]
    assert all(a[u]!=a[v]for u,v in E-{q})
    assert all(b[u]!=b[v]for u,v in E)

def main():
    D=json.loads(Path(__file__).with_name('certificate.json').read_text())
    source=D['source'];E=verify_pages(source);prove_source(source,E)
    W=list(words(source['n'],E));assert len(W)==2520
    for d in D['folds']:
        F=verify_pages(d);certify(d,F)
        [n,a,b],=d['geometry_ops'];assert n==source['n'] and a<b and (a,b)not in E
        fn=lambda u:(a if u==b else u)-(u>b)
        assert F=={edge(fn(u),fn(v))for u,v in E}
        r=tuple(d['original_reserve']);assert tuple(d['reserve'])==edge(fn(r[0]),fn(r[1]))
        c=sum(w[a]==w[b]for w in W)
        assert c==d['exact_origin_survivors']
        h=sum(1 for w in words(n-1,F-{tuple(d['reserve'])},8)if w[d['reserve'][0]]==w[d['reserve'][1]])
        assert h==d['exact_pre8_survivors']
        print('actual folded pivot',d['n'],len(F),tuple(d['reserve']),c,'ordinary nine modes',h,'pre-reserve eight modes')
    for obj in D['fans']:
        d=obj['open'];F=verify_pages(d);certify(d,F);r=tuple(d['reserve'])
        G=set(map(tuple,d['real_rim_edges']))
        assert G<=F and r in G and all(set(f)<=set(d['tails'])for f in G)
        edges=set(G);seen={d['root']};deletions=set()
        for x in d['structure']:
            R={int(u):v for u,v in x['mapped'].items()}
            assert sorted(R)==list(range(source['n'])) and len(set(R.values()))==len(R)
            assert set(R.values())&seen=={d['root']}
            f=tuple(x['deleted']);assert f in E
            assert d['root'] in {R[v]for v in f}
            tail=next(R[v]for v in f if R[v]!=d['root']);assert tail in d['tails']
            Q={edge(R[u],R[v])for u,v in E-{f}};assert not edges&Q
            edges|=Q;seen|=set(R.values());deletions.add(edge(d['root'],tail))
        assert F==edges and seen==set(range(d['n']))
        # On each blade, the endpoints of the missing edge necessarily have
        # the same hue in every proper eight-colouring, or the source would
        # be eight-colourable. All blades have the same root, so the rim
        # edge rules out a global proper eight-colouring.
        y=obj['restored'];H=verify_pages(y);certify(y,H)
        assert y['n']==d['n'] and tuple(y['reserve'])==r
        assert deletions==set(map(tuple,y['restored_seams'])) and H==F|deletions
        # Now each blade contains a literal copy of the whole rank-nine donor.
        # A three-blade rim exposes a literal K4 without an extra apex:
        # its three tail-tail edges are the already checked rim, and its
        # three root-tail edges are the restored source edges.
        if len(d['tails'])==3:
            K=sorted({d['root'],*d['tails']})
            assert len(K)==4 and set(I.combinations(K,2))<=H
            print('literal mounted four-hue frame',K)
        print('actual pivot open rim',d['n'],len(F),'restored',len(H),'reserve',r,'exact nine')
if __name__=='__main__':
    main()
