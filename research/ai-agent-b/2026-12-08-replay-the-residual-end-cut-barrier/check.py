"""Replay the exact end-cut obstruction for both already-published quotients."""
import itertools as it
import json
from pathlib import Path

B=Path(__file__).resolve().parents[1]
def read(folder,f):
    return json.loads((B/folder/f).read_text())
def edge(u,v):
    return tuple(sorted((u,v)))
def complete(V):
    return set(it.combinations(sorted(V),2))

def footprints(source,maps,edges,apex):
    U=set(map(tuple,edges))
    rows=[]
    for m in maps:
        central={m[u] for u in source['panels'][1]}|{apex}
        for i in (0,1):
            end={m[u] for u in source['panels'][2*i]}|{apex}
            assert len(end)==12 and len(central)==10
            h,=(central&end)-{apex}
            assert central&end=={h,apex}
            p,q=(m[u] for u in source['steps'][i]['bridge'])
            x,y=(p,q) if p in end else (q,p)
            assert x in end-central and y in central-end
            assert edge(x,y) in U and edge(h,y) not in U
            M=U&complete(central)
            gaps=complete(central)-M
            assert len(gaps)==2 and len(set(it.chain.from_iterable(gaps)))==4 and edge(h,y) in gaps
            assert len(U&complete(end))==59
            assert any(complete(C)<=M|{edge(h,y)} for C in it.combinations(central,9))
            rows.append((h,x,y))
    # Proof: In two plane layers each end has >=29 edges.  A page
    # separated by deleting the apex has <=28 (apply Euler to its
    # two pieces meeting just in the apex; a two-vertex piece has 1).
    cap=lambda n: 1 if n==2 else 3*n-6
    assert max(cap(i+1)+cap(12-i) for i in range(1,11))==28
    # In the page containing x-y, there must be an h-x path in the
    # end excluding the apex. Together with x-y it can be contracted
    # to h-y in that page, preserving the other middle labels. Discard
    # the exterior from the other page. This would draw K9 in two pages.
    return rows

if __name__=='__main__':
    f='2026-12-08-build-a-clique-seven-odd-residual-ring'
    d=read(f,'donor-29-134.json')
    a=read(f,'native-96-and-quotient-84.json')
    n=a['exact_target']
    assert (n['n'],len(n['edges']))==(84,483)
    print('84/483:',footprints(d,list(map(dict,a['donor_map'])),n['edges'],83))
    f='2026-12-08-pin-a-real-hajos-residual-polarity'
    d=read(f,'donor-29-134.json')
    a=read(f,'native-polarity.json')['both']
    p=set(a['probe_labels'])
    E={edge(56 if u in p else u,56 if v in p else v) for u,v in a['edges']}
    assert len(E)==324 and len({u for f in E for u in f})==57
    print('57/324:',footprints(d,[dict(enumerate(range(29))),dict(a['donor_map'])],E,56))
