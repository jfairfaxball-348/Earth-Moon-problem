"""Replay both shapes and check the archived DRAT certificates. See README.md."""

import argparse
import gzip
import hashlib
import json
import subprocess
import sys
import tempfile
from collections import Counter, defaultdict
from itertools import combinations, pairwise
from pathlib import Path

import networkx as nx

from two import HERE, complete, first_join, pair

sys.path.insert(0, str(HERE.parents[2] / "upper-bound" / "agent-4"))
from check_small_biplanar_obstructions import next_order


def cone_check():
    """A saturated vertex in the ten-vertex frame cannot give the required cut."""
    graphs = [nx.complete_graph(4)]
    for n, expected in enumerate([1, 2, 5, 14, 50], 5):
        graphs = next_order(graphs)
        assert len(graphs) == expected and all(len(h) == n for h in graphs)
    count = 0
    for g in graphs:
        t = nx.complement(g)
        choices = (
            [()]
            + [(e,) for e in t.edges]
            + [es for es in combinations(t.edges, 2) if not set(es[0]) & set(es[1])]
        )
        for holes in choices:
            h = t.copy()
            h.remove_edges_from(holes)
            # Only cuts separating some pair could be relevant.
            if nx.is_biconnected(h):
                continue
            a = h.copy()
            a.add_edges_from((9, v) for v in g)
            if not nx.check_planarity(a)[0]:
                continue
            count += 1
            for x, c in nx.non_edges(h):
                for p, q in nx.non_edges(h):
                    if {x, c} & {p, q}:
                        continue
                    if any(set(e) not in ({x, c}, {p, q}) for e in holes):
                        continue
                    for z in set(g) - {x, c, p, q}:
                        assert nx.has_path(nx.restricted_view(h, [z], []), x, c)
    print(
        "cone check:",
        len(graphs),
        "triangulations,",
        count,
        "planar cones with a cut",
        flush=True,
    )


def twin_classes(g):
    groups = []
    for i in g:
        for c in groups:
            if not (set(g[i]) ^ set(g[c[0]])) - {i, c[0]}:
                c.append(i)
                break
        else:
            groups.append([i])
    return groups


def reduced(g):
    classes = twin_classes(g)
    h = g.subgraph([c[0] for c in classes]).copy()
    for c in classes:
        h.nodes[c[0]]["size"] = len(c) if len(c) == 1 or c[1] in g[c[0]] else -len(c)
    return h, {c[0]: c for c in classes}


def representatives(graphs):
    # A full edge-set check on the lifted permutation is mandatory for every skip.
    groups = defaultdict(list)
    for i, g in enumerate(graphs):
        h, cells = reduced(g)
        key = tuple(sorted((d, h.nodes[x]["size"]) for x, d in h.degree))
        for old, targets, j in groups[key]:
            iso = nx.vf2pp_isomorphism(h, old, node_label="size")
            if iso is None:
                continue
            f = {
                u: v
                for x, y in iso.items()
                for u, v in zip(cells[x], targets[y], strict=True)
            }
            assert len(f) == len(g) == len(set(f.values())) == len(graphs[j])
            assert {pair(f[x], f[y]) for x, y in g.edges} == set(graphs[j].edges)
            break
        else:
            groups[key].append((h, cells, i))
            yield i


def read(path):
    for line in path.read_bytes().splitlines():
        code, n, *gap = line.split()
        g = nx.from_graph6_bytes(code)
        assert nx.to_graph6_bytes(g, header=False).strip() == code
        n = int(n)
        if n:
            assert 12 <= n <= 19 and len(gap) == 4 and n <= len(g)
            _, edges, _, _ = first_join(19 - n)
            a, b, c, d = map(int, gap)
            assert edges - set(g.edges) == {(a, b), (c, d)}
        else:
            assert not gap
        yield g, n


def get_seals(g, n):
    seals = defaultdict(set)
    for clique in nx.find_cliques(g):
        for body in combinations(clique, 7):
            common = set.intersection(*(set(g[v]) for v in body))
            for e in combinations(sorted(common), 2):
                assert not g.has_edge(*e)
                seals[e].add(tuple(sorted(body)))
    if n:
        gaps = first_join(19 - n)[1] - set(g.edges)
        assert len(gaps) == 2
        for e in gaps:
            seals[e].add(tuple(sorted(set(range(n)) - set(e))))
    return seals


def small_overlap(g, seals):
    supports = [(set(e), set(c) | set(e)) for e, cs in seals.items() for c in cs]
    for (x, s), (y, t) in combinations(supports, 2):
        if x == y and len(s & t) < 4:
            return True
        if len(s & t) < 3 and len(x ^ y) == 2 and g.has_edge(*(x ^ y)):
            return True
    return False


def seam_of(g, seals):
    """Return a witnessed four-contact obstruction or a pair of sealed arms."""
    for (u, v), cs in sorted(seals.items()):
        for left, right in combinations(sorted(cs), 2):
            B = {u, v} | set(left) | set(right)
            if len(B) != 10 or g.subgraph(B).size() != 43:
                continue
            contacts = {j for j in B if set(g[j]) - B}
            if len(contacts) != 4 or not {u, v} <= contacts:
                continue
            w, z = sorted(contacts - {u, v})
            if not complete(contacts) - {(u, v)} <= g.edges:
                continue
            (other,) = complete(B) - set(g.edges) - {(u, v)}
            assert not set(other) & {u, v}
            if set(other) & {w, z}:
                continue
            for x, c in [(u, v), (v, u)]:
                S = {x, w, z}
                A = set(g) - (B - S)
                tails = sorted(set(g[c]) - B)
                locked = [
                    j
                    for j in tails
                    if any(set(body) <= A for body in seals.get(pair(x, j), ()))
                ]
                if not locked:
                    continue
                if 6 * len(g) - 12 - g.size() <= 1:
                    return (x, c, w, z, locked[0])
                if len(locked) != len(tails) or len(locked) != 2:
                    continue
                if len(A - S) < 3 or 6 * len(A) - 12 - g.subgraph(A).size() > 3:
                    continue
                return (x, c, w, z, *locked)
    return None


def formula(g, seals, mode, seam=None, chosen=None):
    n = len(g)
    d = 6 * n - 12 - g.size()
    edges = sorted(g.edges())
    var = {e: j for j, e in enumerate(edges, 1)}
    top = len(var)
    clauses = [[1]]
    for (p, q), cs in sorted(seals.items()):
        for c in sorted(cs):
            outside = [i for i in g if i not in c]
            for sign in (1, -1):
                cut = {u: top + j for j, u in enumerate(outside, 1)}
                top += len(cut)
                clauses.extend([[cut[p]], [-cut[q]]])
                for (u, v), x in var.items():
                    if u in cut and v in cut:
                        clauses.extend(
                            [[-sign * x, -cut[u], cut[v]], [-sign * x, cut[u], -cut[v]]]
                        )
    if mode == 0:
        return top, clauses
    # Sort the bit vectors to fixed neighbours within each free twin class.
    classes = twin_classes(g)
    fixed = sorted(
        [c[0] for c in classes if len(c) == 1] + list(edges[0]) + list(seam or ())
    )
    for c in classes:
        group = sorted(set(c) - set(fixed))
        for a, b in pairwise(group):
            eq = None
            for x in sorted(set(fixed) & set(g[a])):
                i, j = var[pair(a, x)], var[pair(b, x)]
                guard = [-eq] if eq else []
                clauses.append(guard + [-i, j])
                top += 1
                eq = top
                clauses.extend([guard + [i, j, eq], guard + [-i, -j, eq]])

    def atmost(lits, k):
        nonlocal top
        if k >= len(lits):
            return
        if k == 0:
            clauses.extend([-x] for x in lits)
            return
        row = []
        for a in lits:
            prev = row
            row = list(range(top + 1, top + 1 + min(len(prev) + 1, k)))
            top += len(row)
            clauses.append([-a, row[0]])
            for i, x in enumerate(prev):
                clauses.append([-x, row[i]])
                clauses.append([-x, -a] + ([row[i + 1]] if i + 1 < k else []))

    # The separator lemma accounts for all missing edges in the exceptional cases.
    shared = set()
    if seam:
        x, c, w, z, a, b = seam
        assert d == 3 and chosen in (w, z)
        d = 0
        shared = complete([x, w, z])
        clauses[0] = [var[pair(c, a)]]
        clauses.extend(
            [[var[pair(c, b)]], [var[pair(x, chosen)]], [-var[pair(x, w + z - chosen)]]]
        )
    assert d in [0, 1]
    incident_faces = {e: [] for e in edges}
    for tri in combinations(range(n), 3):
        te = list(combinations(tri, 2))
        if not all(e in var for e in te):
            continue
        top += 1
        for e in te:
            incident_faces[e].append(top)
        xs = [var[e] for e in te if e not in shared]
        for y in xs[1:]:
            clauses.extend([[-top, -xs[0], y], [-top, xs[0], -y]])
    skips = []
    unfilled = {}
    for e, faces in incident_faces.items():
        if e in shared:
            continue
        faces = faces.copy()
        if d:
            unfilled[e] = top + 1
            faces.append(top + 1)
            skips.append(top + 1)
            top += 1

        if len(faces) < 2:
            clauses.append([])
        clauses.extend([f for f in faces if f != omitted] for omitted in faces)
        clauses.extend([-a, -b, -c] for a, b, c in combinations(faces, 3))
    atmost(skips, 4 * d)
    if d:
        for v in g:
            if seam and v in seam[:4]:
                continue
            inc = [pair(v, w) for w in sorted(g[v])]
            for sign in [-1, 1]:
                loss = []
                for e in inc:
                    top += 1
                    loss.append(top)
                    clauses.extend([[-top, sign * var[e]], [-top, unfilled[e]]])
                for e, flag in zip(inc, loss):
                    clauses.append(
                        [-unfilled[e], -sign * var[e]] + [x for x in loss if x != flag]
                    )
        if d == 1:
            top += 1
            for e, i in unfilled.items():
                clauses.extend([[-i, -var[e], top], [-i, var[e], -top]])
    for v in g:
        if seam and v in seam[:4]:
            continue
        incident = [var[pair(v, w)] for w in sorted(g[v])]
        for omitted in combinations(incident, 2 - d):
            others = [x for x in incident if x not in omitted]
            clauses.extend([others, [-x for x in others]])
    return top, clauses


# Choose the stronger necessary formula on these inputs. Using the weaker
# path-only formula elsewhere is safe because it too must be refuted.
DETAILED = {
    0,
    1,
    28,
    32,
    51,
    104,
    105,
    110,
    118,
    120,
    121,
    122,
    123,
    180,
    195,
    197,
    198,
    199,
    200,
    201,
    444,
    446,
    447,
    484,
    570,
    572,
    573,
    574,
    579,
    649,
    687,
    689,
    690,
    691,
    712,
    714,
    738,
    739,
    807,
    903,
    922,
    980,
    1007,
    1010,
    1013,
    1043,
    1064,
    1070,
    1073,
    1127,
    1173,
    1181,
    1196,
    1199,
    1220,
    1235,
    1241,
    1244,
    1298,
    1344,
    1352,
    1367,
    1370,
    1391,
    1406,
    1412,
}


def jobs(chain, balanced, counts):
    left = list(read(chain))
    right = list(read(balanced))
    assert (len(left), len(right)) == (1676, 134)
    data = left + right
    reps = list(representatives([g for g, n in data]))
    assert len(reps) == 681 and max(reps) < len(left) and DETAILED <= set(reps)
    print("labelled outputs", len(data), "types", len(reps), flush=True)
    for i in reps:
        g, n = data[i]
        seals = get_seals(g, n)
        if small_overlap(g, seals):
            counts["overlap"] += 1
            continue
        if i not in DETAILED:
            counts["cuts"] += 1
            yield str(i), formula(g, seals, 0)
            continue
        d = 6 * len(g) - 12 - g.size()
        seam = seam_of(g, seals) if d else None
        if not seam:
            counts["triangles" if d == 0 else "quadrangle"] += 1
            yield str(i), formula(g, seals, 1)
        elif len(seam) == 5:
            assert d <= 1
            counts["four contacts"] += 1
        elif d <= 2:
            counts["small deficit"] += 1
        else:
            assert d == 3
            counts["separated"] += 1
            for hinge in seam[2:4]:
                yield f"{i}-{hinge}", formula(g, seals, 1, seam, hinge)


def prove(clauses):
    from pysat.solvers import Glucose4

    with Glucose4(bootstrap_with=clauses, with_proof=True) as solver:
        solver.conf_budget(250000)
        assert solver.solve_limited() is False, "no checked proof, UNKNOWN"
        if sys.platform == "win32":
            import ctypes

            ctypes.CDLL("ucrtbase").fflush(None)
        lines = solver.get_proof()
        # A conflict on import may have no recorded final empty clause.
        if not lines or lines[-1] != "0":
            lines.append("0")
        return "\n".join(lines) + "\n"


def verify(args):
    archive = HERE / "three.drat.json.gz"
    counts = Counter()
    traces = {} if args.generate else json.loads(gzip.decompress(archive.read_bytes()))
    seen = set()
    with tempfile.TemporaryDirectory() as tmp:
        cnf, proof, core = [
            Path(tmp) / s for s in ("formula.cnf", "check.drat", "core.drat")
        ]

        def check(*flags):
            result = subprocess.run(
                [args.checker.resolve(), cnf, proof, *flags],
                capture_output=True,
                check=False,
                text=True,
                timeout=120,
            )
            lines = result.stdout.splitlines()
            # drat-trim also reports a conflict during input with exit status 1.
            assert "s VERIFIED" in lines and (
                result.returncode == 0
                or (result.returncode == 1 and "c trivial UNSAT" in lines)
            ), (name, result.returncode, result.stdout[-500:], result.stderr[-500:])

        for name, (top, clauses) in jobs(args.chain, args.balanced, counts):
            assert name not in seen
            seen.add(name)
            content = f"p cnf {top} {len(clauses)}\n" + "".join(
                " ".join(map(str, c)) + " 0\n" for c in clauses
            )
            data = content.encode()
            cnf.write_bytes(data)
            digest = hashlib.sha256(data).hexdigest()
            if args.generate:
                raw = prove(clauses)
                proof.write_bytes(raw.encode())
                if core.exists():
                    core.unlink()
                check("-l", core)
                if core.exists() and core.stat().st_size:
                    clean = [
                        line
                        for line in core.read_text().splitlines()
                        if line and line[0] not in "dc"
                    ]
                    if clean and clean[-1] == "0":
                        raw = "\n".join(clean) + "\n"
                traces[name] = [digest, raw]
            sha, raw = traces[name]
            assert digest == sha and raw.splitlines()[-1] == "0"
            proof.write_bytes(raw.encode())
            check()
            if args.generate or len(seen) % 20 == 0:
                print(name, "DRAT verified", len(raw), flush=True)
    assert set(traces) == seen and len(seen) == 102 and sum(counts.values()) == 681
    if args.generate:
        archive.write_bytes(
            gzip.compress(json.dumps(traces, separators=(",", ":")).encode(), mtime=0)
        )
    print(dict(counts), len(seen), "DRAT VERIFIED")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    parser = argparse.ArgumentParser()
    parser.add_argument("checker", type=Path)
    parser.add_argument("chain", type=Path)
    parser.add_argument("balanced", type=Path)
    parser.add_argument("--generate", action="store_true")
    args = parser.parse_args()
    cone_check()
    verify(args)
