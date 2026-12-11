"""Independently check literal branch closures and the surviving inversion."""
import itertools as it
import json
from pathlib import Path

from rotation_replay import edge, verify_pages

F=tuple(range(31,39))
r=(30,31)
x,y=r

def word(n, E, w, hue=None):
    assert len(w)==n and all(type(a) is int and 0<=a<9 for a in w)
    assert all(w[a]!=w[b] for a,b in E)
    if hue is not None:
        assert [w[v] for v in F]==list(range(8)) and w[x]==hue

def complete_modes(record, E, modes):
    assert set(it.combinations(F,2))<=E and r in E
    n=record['n'];w=record['rank9_before'];word(n,E-{r},w)
    assert w[x]==w[y]
    assert sorted(map(int,modes))==list(range(9))
    for k,w in modes.items():
        j=int(k)
        if w is False:
            assert 0<=j<8 and edge(x,F[j]) in E
        else:
            word(n,E,w,j)
    return set(int(k) for k,w in modes.items() if w is not False)

def main():
    D=json.loads(Path(__file__).with_name('certificate.json').read_text())
    p=D['parents'];P={k:verify_pages(g) for k,g in p.items()}
    old={}
    for k,g in p.items():
        assert tuple(g['reserve'])==r
        old[k]=complete_modes(g,P[k],D['parent_modes'][k])
        assert old[k]=={3,5,6,7,8}
    W={
        'seed_named5':('seed',5,None),
        'seed_named7':('seed',7,None),
        'seed_named3':('seed',3,(30,40)),
        'emitter_named6':('emitter',6,None),
        'pair_named7':('two_list_pair',7,None),
        'seed_binary':('seed',(3,6,7),(30,43)),
        'seed_named57':('seed',(5,7),None),
    }
    for label,g in D['children'].items():
        k,h,deleted=W[label]; Q=verify_pages(g)
        hs={h} if isinstance(h,int) else set(h)
        assert (g['n'],tuple(g['reserve']))==(p[k]['n'],r)
        assert Q==(P[k]-({deleted} if deleted else set()))|{edge(x,F[j]) for j in hs}
        new=complete_modes(g,Q,g['named_hue_modes'])
        word(g['n'],Q,g['word9'])
        assert hs==old[k]-new and new==old[k]-hs
        print(label,g['n'],len(Q),'remaining modes',sorted(new),'real reserve',r)

    g=D['children']['pair_named7'];E=verify_pages(g)
    h=6;i=1;t,u=48,49
    A=set(F)-{F[i]};B=(A-{F[h]})|{x,t}
    assert all(edge(t,v) in E for v in A)
    assert all(edge(u,v) in E for v in B)
    # In normalized mode x=6, t uses one of {1,8}; u sees x in
    # place of F_6 plus the other named hues, so it uses the opposite.
    assert set(g['pair_words'])=={'1','8'}
    for a,w in g['pair_words'].items():
        word(g['n'],E,w,h)
        assert (w[t],w[u])==(int(a),9-int(a))
    # The two most direct full-palette observer footprints contain
    # a literal 8-clique; joining any fresh centre to it makes K9.
    footprints=[A|{t,u},(A-{F[h]})|{x,t,u}]
    K=[A|{t},(A-{F[h]})|{t,u}]
    for V,S in zip(footprints,K):
        assert len(V)==9 and len(S)==8 and S<=V
        assert set(it.combinations(sorted(S),2))<=E
    print('Both inversion polarities survive in mode 6; two direct detectors would contain K9.')

if __name__=='__main__':
    main()
