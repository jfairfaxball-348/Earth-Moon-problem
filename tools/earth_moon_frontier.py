"""Load a curated set of exact-ten targets from the agents' existing packets."""

import base64
import gzip
import json
from pathlib import Path
import re

if __package__:
    from . import earth_moon_certificate as evidence
else:
    import earth_moon_certificate as evidence

ROOT = Path(__file__).resolve().parents[1]
B = Path("research/ai-agent-b")
C = Path("research/ai-agent-c")
ROUTES = B / "2026-12-08-route-the-probe-colour-without-a-nine-clique"
TETRAHEDRON = B / "2026-12-07-draw-a-literal-tetrahedron-across-roomy-banks"
C_REPAIR = C / "mission-013-dense-frame-obstruction/README.md"
C_PARENT = (B / "2026-12-07-share-two-actual-private-sites-between-three-native-bodies"
            / "two-shared-sites.json.gz.b64")

FRONTIER = {
    "B-43-236": (43, 236, ROUTES / "real-route-43-228-to-236.json", ROUTES / "README.md", 228),
    "B-56-303": (56, 303, ROUTES / "real-route-56-294-to-303.json", ROUTES / "README.md", 294),
    "C-55-312": (55, 312, C_PARENT, C_REPAIR, 297),
    "A-65-368": (65, 368, TETRAHEDRON / "roomy-real-K4-and-31-control.json.gz.b64",
                 C / "mission-010-convergence-construction/CURRENT_BEST.md", 0),
}


def read_packet(path):
    return json.loads(gzip.decompress(base64.b64decode((ROOT / path).read_bytes())))


def load_candidate(name):
    n, size, source, note, placed = FRONTIER[name]
    parts = None
    if name.startswith("B-"):
        packet = evidence.read_json(ROOT / source)
        target = packet["target"]
        edges, word = target["edges"], target["ten"]
        parts = (packet["edges_part1"], packet["edges_part2"])
    elif name == "A-65-368":
        packet = read_packet(source)
        edges = packet["peeled_source"]["edges"]
        # The same labelled ten-word survives in B's three-edge supergraph.
        word = packet["literal"]["target"]["colouring10"]
    else:
        original, physical, _ = read_packet(source)[0]
        target = original["target"]
        collapse = target["homomorphism"].copy()
        if target["n"] != 54 or collapse[53] != 28:
            raise ValueError("unexpected parent of C's 55/312 repair")
        collapse[53] = 54
        reopened = {tuple(sorted((collapse[u], collapse[v]))) for u, v in physical["edges"]}
        removed = {(0, 11), (0, 12), (5, 12)}
        added = {(0, 17), (0, 18), (0, 19), (0, 20), (5, 19), (5, 20)}
        if not removed <= reopened or reopened & added:
            raise ValueError("C's documented repair does not match its parent")
        edges = sorted((reopened - removed) | added)
        word = target["colouring10"] + [7]
        ownership = re.search(r"^([01x]{312})\s*$", (ROOT / note).read_text(encoding="utf-8"), re.M)
        if ownership is None:
            raise ValueError("partial ownership missing from C's repair note")
        parts = tuple([edge for edge, owner in zip(edges, ownership[1]) if owner == str(page)]
                      for page in (0, 1))

    edges = evidence.normalize_edges(edges, n)
    if len(edges) != size or evidence.check_colouring(n, edges, word, 10) != 10:
        raise ValueError(f"frontier packet does not match {name}")
    data = {"num_vertices": n, "edges": edges, "coloring": word,
            "provenance": {"name": name, "source": source.as_posix(), "note": note.as_posix(),
                           "source_sha256": evidence.digest(ROOT / source),
                           "note_sha256": evidence.digest(ROOT / note)}}
    if parts is not None:
        pages = [evidence.normalize_edges(page, n) for page in parts]
        union = evidence.normalize_edges(pages[0] + pages[1], n)
        if len(union) != placed or not set(edges).issuperset(union):
            raise ValueError(f"partial drawing does not match {name}")
        data["partial_layers"] = pages
    return data
