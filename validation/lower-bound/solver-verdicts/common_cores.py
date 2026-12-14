"""Group the refuted cores in verdicts.jsonl by shape and write common-cores.json.

    python common_cores.py QUEUE

A shape is the graph induced on a row's `core_vertices`, up to isomorphism. Only cores smaller than
their graph and with at most 20 vertices are grouped.
"""

import json
from pathlib import Path
import sys

import networkx as nx

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "tools"))
import earth_moon_certificate as evidence  # noqa: E402
import earth_moon_cores as cores  # noqa: E402


def main():
    queue = Path(sys.argv[1])
    inputs = {e["id"]: queue / e["input"] for e in evidence.read_json(queue / "queue.json")["entries"]}
    shapes = []
    for line in (HERE / "verdicts.jsonl").read_text(encoding="utf-8").splitlines():
        row = json.loads(line)
        core = set(row.get("core_vertices", ()))
        if row["verdict"] != "NOT-BIPLANAR" or row["id"] not in inputs or len(core) >= min(row["n"], 21):
            continue
        _, edges, _ = evidence.read_graph(inputs[row["id"]])
        graph = nx.Graph([e for e in edges if core.issuperset(e)])
        for known, ids in shapes:
            if cores.isomorphism(known, graph) is not None:
                ids.append(row["id"])
                break
        else:
            shapes.append((graph, [row["id"]]))
    shapes.sort(key=lambda shape: (-len(shape[1]), len(shape[0]), shape[0].size()))
    out = []
    for graph, ids in shapes:
        graph = nx.convert_node_labels_to_integers(graph, ordering="sorted")
        out.append({"n": len(graph), "m": graph.size(), "graphs": len(ids),
                    "edges": sorted(sorted(e) for e in graph.edges),
                    "missing_edges": sorted(sorted(e) for e in nx.complement(graph).edges), "ids": ids})
    (HERE / "common-cores.json").write_text("[\n" + ",\n".join(json.dumps(x, separators=(",", ":")) for x in out)
                                            + "\n]\n", encoding="utf-8", newline="\n")
    print(f"{len(out)} shapes cover {sum(x['graphs'] for x in out)} refuted graphs")
    for shape in out[:8]:
        print(shape["graphs"], "graphs:", shape["n"], "vertices,", shape["m"], "edges, missing", shape["missing_edges"])


if __name__ == "__main__":
    main()
