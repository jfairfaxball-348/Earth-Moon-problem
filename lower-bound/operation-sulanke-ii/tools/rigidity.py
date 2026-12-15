"""Nine-colour rigidity of the certified cores and parity hits.

For every non-adjacent pair {u, v} of a graph G (with its two planar layers):
  * forced  : G + uv is not 9-colourable, i.e. u and v share a colour in every 9-colouring;
  * distinct: G / uv (u and v identified) is not 9-colourable, i.e. u and v differ in every
              9-colouring (tested as 9-colourability with col(u) = col(v));
  * addable : uv can be added to layer 1 or layer 2 keeping it planar.
A pair that is forced AND addable would be a 10-chromatic biplanar graph, so the count of such pairs
is the exact one-edge completion test at the ten-colour target.  SAT answers 'forced' only as a
candidate; any forced-and-addable pair is re-proved by DRAT before being reported.
Writes data/rigidity.json.
"""
import json, sys, tempfile
from itertools import combinations
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import emk

HERE = Path(__file__).resolve().parents[1]


def graphs():
    for d in sorted((HERE / "certificates").iterdir()):
        if (d / "core.json").exists():
            c = json.loads((d / "core.json").read_text())
            if "E1" in c:
                yield d.name, c["n"], [tuple(e) for e in c["E1"]], [tuple(e) for e in c["E2"]]
                continue
        if (d / "graph.json").exists():
            g = json.loads((d / "graph.json").read_text())
            yield d.name, g["n"], [tuple(e) for e in g["E1"]], [tuple(e) for e in g["E2"]]


def main():
    rows = []
    for name, n, E1, E2 in graphs():
        if n > 25:
            continue
        E = sorted(set(map(tuple, emk.norm(E1))) | set(map(tuple, emk.norm(E2))))
        Es = set(E)
        forced = []; distinct = []; addable = 0; hits = []
        for u, v in combinations(range(n), 2):
            if (u, v) in Es:
                continue
            add1 = emk.is_planar(n, list(emk.norm(E1)) + [(u, v)])
            add2 = emk.is_planar(n, list(emk.norm(E2)) + [(u, v)])
            if add1 or add2:
                addable += 1
            # identification: merge v into u
            mp = lambda a: u if a == v else (a if a < v else a - 1)
            Eid = sorted({tuple(sorted((mp(a), mp(b)))) for a, b in E})
            if emk.kcolour(n - 1, Eid, 9, anchor=False) is None:
                distinct.append([u, v])
            if emk.kcolour(n, E + [(u, v)], 9) is None:
                forced.append([u, v])
                if add1 or add2:
                    r = emk.drat_certify(n, E + [(u, v)], 9, tempfile.mkdtemp(prefix="rig-"), f"{name}-{u}-{v}")
                    hits.append({"pair": [u, v], "layer": 1 if add1 else 2, "drat": r["status"]})
        row = {"name": name, "n": n, "m": len(E), "nonedges": n * (n - 1) // 2 - len(E),
               "addable": addable, "forced_equal_at_9": len(forced), "forced_pairs": forced,
               "forced_distinct_at_9": len(distinct), "distinct_pairs": distinct,
               "forced_and_addable": hits}
        print(json.dumps({k: v for k, v in row.items() if k not in ("forced_pairs", "distinct_pairs")}), flush=True)
        rows.append(row)
    (HERE / "data" / "rigidity.json").write_text(json.dumps(rows, indent=1))


if __name__ == "__main__":
    main()
