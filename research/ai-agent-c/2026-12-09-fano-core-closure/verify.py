"""Independent literal-data replay of Agent C's Fano face-corner closure.
Run from a full repository checkout. No third-party packages or source exec().
"""
import base64
import collections
import gzip
import hashlib
import itertools as I
import json
import re
import subprocess

LOG = "research/AI_AGENT_A_SEARCH_LOG.md"
SOURCES = [
    ("8b40ed9d50e6a24e73d44d4aa83a3788dcabe75e",
     "native_three_body_guards_and_fano_targets_2924.gz",
     "3f63ebf8a528ce90e20e80b9c0cfb5badbaa6a3f5d46e3b86720e068ff4507bd"),
    ("2e5bb3f46da35435d7743aef9960ec0308c3e5ab",
     "fano_seven_guard_targets_2960.gz",
     "19f40eab50a40733c4dc40680ce5f6a1b385b8cd64ce5a30a317bf2b56868dc3"),
    ("ed28ee09a0b0734aa82f19bde7a0db41850d975d",
     "fano_common_eight_target_3000.gz",
     "ef8a1d5032fe12eacf4cf34462a77df804026fb6f1ebbf32725897525d8de246"),
]

def packet(ref, name, digest):
    log = subprocess.check_output(["git", "show", f"{ref}:{LOG}"], text=True)
    start = log.index(name)
    for match in re.finditer(r"\x60\x60\x60text\s*\n([A-Za-z0-9+/=\s]+)\n\x60\x60\x60", log[start:]):
        raw = base64.b64decode("".join(match.group(1).split()), validate=True)
        if hashlib.sha256(raw).hexdigest() == digest:
            return json.loads(gzip.decompress(raw))
    raise ValueError(f"Packet not found or wrong digest: {name}")

def edge(u, v):
    assert isinstance(u, int) and isinstance(v, int) and u != v
    return tuple(sorted((u, v)))

def edges(seq):
    seq = [edge(*uv) for uv in seq]
    assert len(set(seq)) == len(seq)
    return set(seq)

def neighbours(F, v):
    return {b if a == v else a for a,b in F if v in (a,b)}

def pairset(seq):
    return set(I.combinations(sorted(seq), 2))

def main():
    full, reduced, compact = [packet(*s) for s in SOURCES]
    targets = full["targets"] + reduced["targets"] + [compact["target"]]
    expected = [(441,2331,630),(735,4347,630),(217,1188,621),
                (315,1860,621),(161,929,621)]
    core = edges(full["targets"][0]["core_edges"])
    assert len(core) == 616
    for a, want in zip(targets, expected):
        F = edges(a["edges"])
        assert all(0 <= u < v < a["n"] for u,v in F)
        induced = {uv for uv in F if uv[1] < 105}
        assert core <= induced
        assert (a["n"], len(F), len(induced)) == want
        assert len(induced) > 6*105-12
        print("INDUCED EULER EXCLUSION", *want)
    assert len(targets) == len(expected)
    for a in full["targets"]:
        assert a["core_order"] == 105
        assert edges(a["core_edges"]) == core
        modules = [edges(z["pages"][0]+z["pages"][1]) for z in a["or_modules"]]
        assert len(modules) == 7 and all(len(m)==88 for m in modules)
        assert set.union(*modules) == core and sum(map(len, modules)) == len(core)
        critical = []
        for v in range(14):
            groups = [neighbours(m,v) for m in modules]
            groups = [g for g in groups if g]
            assert len(groups)==3 and all(len(g)==8 for g in groups)
            assert len(set.union(*groups))==24
            if all(edge(x,y) not in core for g,h in I.combinations(groups,2) for x in g for y in h):
                critical.append(v)
        assert critical == [0,1,2,3,6,7]
        assert 2*len(critical) > 4*(6*105-12-len(core))
        print("FACE CORNER EXCLUSION", a["n"], critical)
        T = edges(a["or_template"]["pages"][0]+a["or_template"]["pages"][1])
        assert len(T)==88
        ports = [(2,3),(10,11),(12,13)]
        S = set(sum((list(p) for p in ports), []))
        assert all(edge(*p) not in T for p in ports)
        assert all(len(neighbours(T,v))==8 for v in S)
        assert {uv for uv in T if set(uv)<=S} == {edge(u,v) for u in ports[1] for v in ports[2]}
        N = neighbours(T,2)
        assert N == neighbours(T,3) and len(N)==8
        assert len(T & pairset(N))==27
        assert 27-(3*10-6-16) > 3*8-6
        # Check actual mapped tile sets and Fano line incidence.
        lines = [tuple(z["FANO"]) for z in a["or_modules"]]
        assert len(set(lines))==7
        assert {p for line in lines for p in pairset(line)}==pairset(range(7))
        assert sum(len(pairset(line)) for line in lines)==21
        for z,M_edges in zip(a["or_modules"],modules):
            M={int(k):v for k,v in z["map"].items()}
            assert set(M)==set(range(19)) and len(set(M.values()))==19
            assert {edge(M[u],M[v]) for u,v in T}==M_edges
            assert {tuple(sorted((M[u],M[v]))) for u,v in ports} == {
                (2*x,2*x+1) for x in z["FANO"]}
    lines = full["targets"][0]["FANO"]
    old = {edge(u//2,v//2) for u,v in core if u<14 and v<14 and u%2==v%2==0}
    assert old == {(1,3),(1,5),(2,4),(2,6),(4,5),(4,6),(5,6)}
    counts, balanced, triangle_coverage = (collections.Counter() for _ in range(3))
    for choices in I.product(*(sorted(pairset(line)) for line in lines)):
        J = set(choices)
        assert len(J)==7
        d = collections.Counter(v for uv in J for v in uv)
        covered = {v for tri in I.combinations(range(7),3) if pairset(tri)<=J for v in tri}
        assert any(v not in covered and d[v]<=2 for v in range(7))
        triangle_coverage[len(covered)] += 1
        added = len(J-old)
        counts[added] += 1
        if all(d[v]==2 for v in range(7)):
            balanced[added] += 1
    assert sum(counts.values()) == 3**7
    assert dict(sorted(counts.items())) == {0:1,1:14,2:84,3:280,4:560,5:672,6:448,7:128}
    assert dict(sorted(balanced.items())) == {3:2,4:8,5:10,6:4}
    assert dict(sorted(triangle_coverage.items())) == {0:360,3:1428,4:273,6:126}
    print("ALL 2187 ORIENTATIONS: triangle-free variable of degree <=2 verified")
    print("GUARD NOVEL EDGE COUNTS", sorted(counts.items()))
    print("BALANCED GUARDS", sorted(balanced.items()))
    print("PASS: five literal targets, bare core and all original-tile orientations excluded by the stated proof.")

if __name__ == "__main__":
    main()
