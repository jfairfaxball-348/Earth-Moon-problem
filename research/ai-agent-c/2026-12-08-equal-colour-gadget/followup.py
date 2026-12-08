"""Prepare the specific one-edge body change proposed for the next search."""

import argparse
import json

from pysat.solvers import Cadical153

from certify import path_constraints
from search import B_SOURCE, BODY, HERE, Palettes, audit_body, edges, graph, faces
from search import reproducible_embedding, saturation_candidates, nx

REMOVE = (5, 14)
ADD = (2, 14)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    source = next(z for z in json.loads(B_SOURCE.read_text()) if z["name"] == "C1r")
    original, pages, _ = audit_body(source)
    assert REMOVE in original and ADD not in original
    body = original - {REMOVE} | {ADD}
    for page_index in range(2):
        moved = [p - {REMOVE} for p in pages]
        moved[page_index].add(ADD)
        rotations = [reproducible_embedding(BODY, p) for p in moved]
        if all(rt is not None for rt in rotations):
            break
    else:
        raise AssertionError("no verified split of the edited body")
    assert moved[0] | moved[1] == body and not moved[0] & moved[1]
    for rotation, page in zip(rotations, moved):
        faces(rotation, page)
        assert nx.is_planar(graph(BODY, page))
    palettes = Palettes(body)
    assert palettes.singleton
    checked_word = palettes.word(0)[:17]
    assert set(checked_word) == set(range(9)) and all(checked_word[u] != checked_word[v] for u, v in body)
    candidates, stats = saturation_candidates(body, palettes)
    survivors = []
    for candidate in candidates:
        links = edges(candidate["edges"])
        cnf, _ = path_constraints(range(candidate["n"]), links)
        with Cadical153(bootstrap_with=cnf.clauses) as solver:
            if solver.solve():
                model = set(solver.get_model())
                assert all(any(literal in model for literal in clause) for clause in cnf.clauses)
                survivors.append(candidate)
    assert len(candidates) == 18 and [c["id"] for c in survivors] == [6, 7, 9, 10, 13, 15, 16]
    receipt = {
        "original": source["name"], "source_labels": source["source_labels"],
        "remove": REMOVE, "add": ADD, "edited_body_edges": sorted(body), "body_nine": checked_word,
        "body_pages": [sorted(p) for p in moved], "body_rotations": rotations,
        "candidate_count": len(candidates), "matching_enumeration": stats,
        "path_relaxation_survivors_geometry_unknown": survivors,
    }
    file = HERE / "next-body.json"
    compact = json.dumps(receipt, sort_keys=True, separators=(",", ":")) + "\n"
    if args.write:
        file.write_text(compact, encoding="utf-8")
    else:
        assert json.loads(file.read_text()) == json.loads(compact)
    print("Edited C1r: two planar body pages;",
          len(survivors), "/", len(candidates), "candidates satisfy the path relaxation")


if __name__ == "__main__":
    main()
