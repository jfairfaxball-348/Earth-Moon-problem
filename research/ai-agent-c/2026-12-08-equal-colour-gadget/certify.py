"""Prove each of the nine colour-feasible graphs nonbiplanar."""

import argparse
import gzip
import hashlib
import itertools as it
import json
import os
import subprocess
import tempfile
from pathlib import Path

import networkx as nx
from pysat.formula import CNF, IDPool
from pysat.solvers import Cadical153

from search import HERE, edges, graph, json_text


def path_constraints(vertices, links):
    g = graph(vertices, links)
    edge_vars = {e: i for i, e in enumerate(sorted(links), 1)}
    pool = IDPool(start_from=len(links) + 1)
    # Page labels can be swapped globally.
    cnf = CNF(from_clauses=[[-1]])
    gaps = []
    cliques = {q for c in nx.find_cliques(g) for q in it.combinations(sorted(c), 8)}
    for clique in sorted(cliques):
        rim = set(clique)
        assert all(e in links for e in it.combinations(clique, 2))
        for u in sorted(set(g) - rim):
            missed = rim - set(g[u])
            if len(missed) != 1:
                continue
            z, = missed
            gaps.append({"clique": clique, "outside": u, "missed": z})
            interior = sorted(set(g) - (rim - {z}))
            # A monochromatic path from u to z avoiding the rest of the
            # clique could be shortened to one edge by contracting all its
            # internal vertices into u. Their other-page edges can be
            # deleted first. This would give a biplanar K9.
            for page in (0, 1):
                side = {v: pool.id(("gap", clique, u, page, v)) for v in interior}
                cnf.extend([[-side[z]], [side[u]]])
                for a, b in it.combinations(interior, 2):
                    if (a, b) not in edge_vars:
                        continue
                    guard = edge_vars[(a, b)] if page == 0 else -edge_vars[(a, b)]
                    cnf.extend([[guard, -side[a], side[b]], [guard, side[a], -side[b]]])
    return cnf, gaps


def check_proof(cnf, proof, checker):
    with tempfile.TemporaryDirectory() as temp:
        root = Path(temp)
        cnf_path, drat_path = root / "graph.cnf", root / "proof.drat"
        cnf_path.write_bytes(cnf)
        drat_path.write_bytes(proof)
        distro = os.environ.get("DRAT_VIA_WSL")
        if distro:
            args = [
                subprocess.check_output(
                    ["wsl", "-d", distro, "--", "wslpath", "-a", path.as_posix()], text=True
                ).strip()
                for path in (cnf_path, drat_path)
            ]
            cmd = ["wsl", "-d", distro, "--", checker, *args]
        else:
            cmd = [checker, str(cnf_path), str(drat_path)]
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        assert "s VERIFIED" in result.stdout.splitlines(), result.stdout + result.stderr


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="regenerate proofs with CaDiCaL")
    parser.add_argument("--checker", default="drat-trim")
    args = parser.parse_args()
    candidates = json.loads((HERE / "body-audit.json").read_text())["candidates"]
    destination = HERE / "certificates"
    if args.write:
        destination.mkdir(exist_ok=True)
    for candidate in candidates:
        index = candidate["id"]
        prefix = destination / str(index)
        cnf, gaps = path_constraints(range(candidate["n"]), edges(candidate["edges"]))
        data = cnf.to_dimacs().encode("ascii")
        metadata = {"candidate": index, "variables": cnf.nv, "clauses": len(cnf.clauses),
                    "gaps": gaps, "cnf_sha256": hashlib.sha256(data).hexdigest()}
        if args.write:
            with Cadical153(bootstrap_with=cnf.clauses, with_proof=True) as solver:
                assert not solver.solve(), f"case {index} was not refuted"
                proof = ("\n".join(solver.get_proof()) + "\n").encode("ascii")
            prefix.with_suffix(".json").write_text(json_text(metadata), encoding="utf-8")
            prefix.with_suffix(".drat.gz").write_bytes(gzip.compress(proof, mtime=0))
        assert json.loads(prefix.with_suffix(".json").read_text()) == json.loads(json_text(metadata))
        check_proof(data, gzip.decompress(prefix.with_suffix(".drat.gz").read_bytes()), args.checker)
        print(f"case {index}: {len(gaps)} clique gaps, DRAT verified", flush=True)


if __name__ == "__main__":
    main()
