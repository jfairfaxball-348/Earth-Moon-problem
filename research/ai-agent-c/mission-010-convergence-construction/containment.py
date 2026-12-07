#!/usr/bin/env python3
"""Subgraph containment of certified non-biplanar graphs in other committed targets.

A host graph H that contains a non-biplanar graph P as a (not necessarily induced)
subgraph is itself non-biplanar (thickness is monotone under subgraphs). The witness
is an injective label map P -> H sending every edge of P to an edge of H; it is stored
in containment.json and re-checked by `python containment.py check` (no search).
`python containment.py search` looks for new maps with NetworkX VF2 monomorphism.
P is the certified edge file certificates/<tag>/{row,target}.edges; H is rebuilt from
committed data exactly as in replay_target_exclusion.py.
"""
import json, sys, time
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from replay_target_exclusion import rebuild, es

HOSTS = {
    'B-82-477': {'kind': 'b_file', 'file': '2026-12-07-cross-the-four-small-banks-and-keep-both-real-seam-labels/A-four-bank-cross-packed.json.gz.b64', 'path': ['source', 'edges'],
                 'note': 'base of the 82/477 target; the target adds three cross edges'},
    'B-135-793': {'kind': 'b_file', 'file': '2026-12-07-keep-all-793-edges-while-coalescing-actual-probes/smaller-cross-bank-coalescence.json.gz.b64', 'path': ['base', 'edges'],
                  'note': 'base of the 135/793 target; the target adds five cross edges'},
    'B-82-474-spread': {'kind': 'b_file', 'file': '2026-12-07-distribute-residual-hinges/actual-spread-82-474.json', 'path': ['target', 'edges']},
    'B-82-478-grouped': {'kind': 'b_file', 'file': '2026-12-07-draw-the-four-hole-cell/grouped-82-478.json', 'path': ['edges']},
    'B-82-471-new': {'kind': 'b_file', 'file': '2026-12-07-move-the-grouped-reserve-to-the-q-wing/new-82-471.json', 'path': ['edges']},
    'B-135-788-borrowed': {'kind': 'b_file', 'file': '2026-12-07-spend-one-borrowed-right-hue/exact-borrowed-exception-135-788.json', 'path': ['edges']},
    'B-65-371': {'kind': 'b_file', 'file': '2026-12-07-draw-a-literal-tetrahedron-across-roomy-banks/roomy-real-K4-and-31-control.json.gz.b64', 'path': ['literal', 'target', 'edges']},
}


def b_load(src):
    return rebuild(src)


def pattern(tag):
    C = HERE / 'certificates' / tag
    f = C / 'row.edges' if (C / 'row.edges').exists() else C / 'target.edges'
    return es(l.split() for l in f.read_text().split('\n') if l.strip())


def check_map(P, H, mp):
    Hs = set(H)
    assert len(set(mp.values())) == len(mp), 'map not injective'
    return all(tuple(sorted((mp[a], mp[b]))) in Hs for a, b in P)


def check():
    data = json.loads((HERE / 'containment.json').read_text())
    for rec in data:
        H = b_load(HOSTS[rec['host']])
        P = pattern(rec['pattern'])
        mp = {int(k): v for k, v in rec['map'].items()}
        assert set(mp) == {v for e in P for v in e}
        assert check_map(P, H, mp), rec
        print(f"{rec['host']} contains certified {rec['pattern']} ({len(mp)}/{len(P)}): map checked")


def search(hosts, pats, limit):
    import networkx as nx
    from networkx.algorithms import isomorphism as iso
    found = []
    for h in hosts:
        H = b_load(HOSTS[h]); GH = nx.Graph(H)
        for p in pats:
            P = pattern(p); GP = nx.Graph(P)
            GM = iso.GraphMatcher(GH, GP)
            t0 = time.time(); hit = None
            for k, m in enumerate(GM.subgraph_monomorphisms_iter()):
                hit = {pv: hv for hv, pv in m.items()}; break
            print(h, p, 'FOUND' if hit else 'none', round(time.time() - t0, 1), flush=True)
            if hit:
                assert check_map(P, H, hit)
                found.append({'host': h, 'pattern': p, 'map': {str(k): v for k, v in sorted(hit.items())}})
                break
    return found


if __name__ == '__main__':
    if sys.argv[1] == 'check':
        check()
    else:
        hosts = sys.argv[2].split(','); pats = sys.argv[3].split(',')
        f = search(hosts, pats, None)
        out = HERE / 'containment.json'
        old = json.loads(out.read_text()) if out.exists() else []
        out.write_text(json.dumps(old + f, indent=0) + '\n', newline='\n')
