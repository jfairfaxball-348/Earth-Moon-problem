"""Reconstruct A's literal 49/276 target and test an Agent C substitution."""

import argparse
import base64
import gzip
import itertools as it
import json
import re
import subprocess

from search import HERE, RESEARCH, BODY, ROOTS, Palettes, bitset
from search import check_word, edges, edge, faces, graph, nx

A_COMMIT = "10b7cf3d268c73089f262449b997a85713b188b7"
FRAME = set(range(15)) | {30, 31, 47, 48}
PORTS = [(7, (30, 31)), (2, (47, 48))]
BRIDGE = (30, 47)


def source_packet():
    log = subprocess.check_output(
        ["git", "show", f"{A_COMMIT}:research/AI_AGENT_A_SEARCH_LOG.md"],
        cwd=RESEARCH.parent,
    ).decode("utf-8")
    section = log.rsplit("Keep the spoke choices with a partial-root, even-body equality mechanism", 1)[1]
    blob, = re.findall(r"(?m)^(H4sI[A-Za-z0-9+/=]+)$", section)
    data = json.loads(gzip.decompress(base64.b64decode(blob)))
    target, = data["targets"]
    return target


def pentagon(banks):
    return set().union(*(
        set(it.combinations(sorted(banks[i] + banks[(i + 1) % 5]), 2))
        for i in range(5)
    ))


def frame_proof(links, banks):
    # Both copies force equality. The bridge then uses two different hues
    # and every original frame-body vertex sees both hues. Fifteen vertices
    # with independence number at most two cannot fit into seven hues.
    core = set(range(15))
    induced = {e for e in links if set(e) <= core}
    assert induced == pentagon(banks)
    assert all(any(e in induced for e in it.combinations(t, 2))
               for t in it.combinations(sorted(core), 3))
    assert BRIDGE in links
    for seat, roots in PORTS:
        assert all(edge(seat, r) in links for r in roots)
        assert roots not in links
        assert all(any(edge(v, r) in links for r in roots) for v in core)
    return induced


def locate_original():
    target = source_packet()
    full, native = edges(target["edges"]), edges(target["native"])
    assert target["n"] == 49 and len(full) == 276
    pages = [edges(p) for p in target["pages"]]
    assert pages[0] | pages[1] == native and not pages[0] & pages[1]
    assert full - native == edges(target["missing"])
    for page, rotation in zip(pages, target["rotations"]):
        faces(rotation, page)
        assert nx.is_planar(graph(range(49), page))
    check_word(target["nine"], 49, native, 9)
    check_word(target["ten"], 49, full, 10)
    frame_proof(full, target["banks"])

    kernels = []
    seen = set(range(15))
    for kernel, (seat, roots) in zip(target["kernels"], PORTS, strict=True):
        local = kernel["local"]
        mapping = kernel["embedding_map"]
        assert len(set(mapping)) == len(mapping) == 18
        assert set(mapping) & seen == {seat} and list(roots) == mapping[16:18]
        seen.update(mapping)
        local_links = edges(local["edges"])
        local_body = {e for e in local_links if e[1] < 16}
        assert local_body == pentagon(local["banks"])
        assert all(any(e in local_body for e in it.combinations(t, 2))
                   for t in it.combinations(range(16), 3))
        missed = {v for v in range(16) if (v, 17) not in local_links}
        assert missed == set(local["omissions"])
        assert all(e in local_links for e in it.combinations(sorted(missed), 2))
        assert all((v, 16) in local_links for v in range(16)) and (16, 17) not in local_links
        complement = set(it.combinations(range(16), 2)) - local_body
        pairs = sorted(edge(u, v) for u, v in nx.max_weight_matching(
            graph(range(16), complement), maxcardinality=True))
        assert len(pairs) == 8
        local_colours = {v: c for c, group in enumerate(pairs) for v in group}
        local_word = [local_colours[v] for v in range(16)] + [8, 8]
        check_word(local_word, 18, local_links, 9)
        global_links = {edge(mapping[u], mapping[v]) for u, v in local_links}
        assert global_links <= full
        assert {e for e in full if set(e) <= set(mapping)} == global_links
        external = sorted(e for e in full - global_links if set(e) & set(mapping))
        assert all(set(e) & set(mapping) <= {seat, *roots} for e in external)
        kernels.append({
            "seat": seat, "roots": roots, "local_graph": local, "local_nine": local_word, "embedding_map": mapping,
            "global_edges": sorted(global_links), "external_edges": external,
            "external_by_native_page": [sorted(set(external) & page) for page in pages],
            "external_missing_from_native": sorted(set(external) - native),
            "root_to_frame": [[v for v in range(15) if edge(v, r) in full] for r in roots],
        })
    assert seen == set(range(49))
    frame = {e for e in full if set(e) <= FRAME}
    assert full == frame | set().union(*(edges(k["global_edges"]) for k in kernels))
    return target, frame, pages, kernels


def frame_geometry(frame, native_pages, kernels):
    pages = [p & frame for p in native_pages]
    missing = sorted(frame - set.union(*pages))
    checks = []
    for assignment in it.product(range(2), repeat=len(missing)):
        layers = [p | {e for e, j in zip(missing, assignment) if i == j} for i, p in enumerate(pages)]
        failed = []
        for i, layer in enumerate(layers):
            planar, cert = nx.check_planarity(graph(FRAME, layer), counterexample=True)
            if not planar:
                bad = sorted(edge(u, v) for u, v in cert.edges)
                assert set(bad) <= layer and not nx.is_planar(graph(FRAME, bad))
                failed.append({"page": i, "kuratowski_edges": bad})
        checks.append({"assignment": assignment, "failures": failed})
    paths = []
    for i, page in enumerate(native_pages):
        for k in kernels:
            outside = graph(range(49), page - edges(k["global_edges"]))
            outside.remove_node(k["seat"])
            if nx.has_path(outside, *k["roots"]):
                paths.append({"page": i, "seat": k["seat"], "path": nx.shortest_path(outside, *k["roots"])})
    return {"native_pages": [sorted(p) for p in pages], "missing": missing,
            "all_native_ownership_completions": checks, "native_external_root_paths": paths}


def substitute(target, frame, kernels, candidates):
    full = set(frame)
    frame_body = frame_proof(frame, target["banks"])
    comp = set(it.combinations(range(15), 2)) - frame_body
    pairs = sorted(edge(u, v) for u, v in nx.max_weight_matching(graph(range(15), comp), maxcardinality=True))
    assert len(pairs) == 7
    groups = pairs + [(next(v for v in range(15) if all(v not in e for e in pairs)),)]
    colors = {v: c for c, group in enumerate(groups) for v in group}
    substitutions = []
    for j, (k, candidate, local_seat) in enumerate(zip(kernels, candidates, (0, 2), strict=True)):
        seat, roots = k["seat"], k["roots"]
        assert all(local_seat in nbrs for nbrs in candidate["neighbours"])
        labels = sorted(set(k["embedding_map"]) - {seat, *roots}) + [49 + j]
        other = iter(labels)
        mapping = [seat if v == local_seat else next(other) for v in range(17)] + list(roots)
        local_edges = edges(candidate["edges"])
        palettes = Palettes({e for e in local_edges if set(e) <= BODY})
        a, b = map(bitset, candidate["neighbours"])
        assert not palettes.distinct(palettes.allowed(a), palettes.allowed(b))
        check_word(candidate["nine"], 19, local_edges, 9)
        transported = {edge(mapping[u], mapping[v]) for u, v in local_edges}
        assert set(mapping) & set(colors) == {seat}
        full |= transported
        word = candidate["nine"]
        assert word[ROOTS[0]] == word[ROOTS[1]] and word[local_seat] != word[ROOTS[0]]
        rename = {word[ROOTS[0]]: 8 + j, word[local_seat]: colors[seat]}
        rename.update(zip(sorted(set(range(9)) - rename.keys()), sorted(set(range(10)) - set(rename.values()))))
        colors.update({v: rename[word[i]] for i, v in enumerate(mapping)})
        substitutions.append({
            "candidate": candidate["id"], "local_seat": local_seat, "global_seat": seat,
            "roots": roots, "embedding_map": mapping, "global_edges": sorted(transported),
        })
    word = [colors[v] for v in range(51)]
    frame_proof(full, target["banks"])
    check_word(word, 51, full, 10)
    return {"n": 51, "edges": sorted(full), "ten": word, "substitutions": substitutions,
            "frame_banks": target["banks"], "frame_edges": sorted(frame), "bridge": BRIDGE}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    target, frame, pages, kernels = locate_original()
    candidates = json.loads((HERE / "body-audit.json").read_text())["candidates"]
    result = {
        "source": A_COMMIT, "A49": target, "kernels": kernels,
        "frame": frame_geometry(frame, pages, kernels),
        "substitution": substitute(target, frame, kernels, [candidates[2], candidates[7]]),
    }
    location = HERE / "integration.json"
    compact = json.dumps(result, sort_keys=True, separators=(",", ":")) + "\n"
    if args.write:
        location.write_text(compact, encoding="utf-8")
    else:
        assert json.loads(location.read_text(encoding="utf-8")) == json.loads(compact)
    checks = result["frame"]["all_native_ownership_completions"]
    print("49/276 source, verified 266-edge drawing, literal equality kernels and exact ten")
    print("19/93 frame:", sum(not row["failures"] for row in checks), "/", len(checks),
          "completed with all inherited frame edges fixed")
    print("Exterior paths in native pages:", result["frame"]["native_external_root_paths"])
    print("Substituted target", result["substitution"]["n"], len(result["substitution"]["edges"]),
          "edges: exact ten by the two local equality proofs, plus checked ten-word")


if __name__ == "__main__":
    main()
