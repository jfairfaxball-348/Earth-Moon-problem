"""Computer checks for README.md. They test the list-colouring steps, not the proofs.

    python check_delta12.py [SECONDS] [--solver]

Each check draws random palettes, biased towards the nearly uniform ones that come closest to an
obstruction, and list-colours the clique exactly by backtracking.
1. Theorem 1, Step 1: for k = 8..11, K9 - e with core palettes of at most k - 7 colours and tip
   palettes of at most k - 6 fails to colour exactly when all seven core palettes are one set U of
   k - 7 colours and some tip palette contains U.
2. Section 3, for k = 11: a K8 fails to colour exactly in the ways (a, q') and (b).
3. Lemma 2: if the degree-11 vertex q0 sees a colour sigma that some other vertex misses and the
   K8 fails, the failure is (a, q0) and sigma is not in the common palette.
4. Section 5: the lists in the merge rules always colour.
With --solver it also rebuilds K10 minus a triangle and runs the repository's exact solver and
drat-trim on it; the expected verdict is NOT_BIPLANAR (about four minutes).
"""

import itertools
import json
import random
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def colourable(lists, nonedges=()):
    """Exact list colouring of a complete graph minus the given pairs."""
    order = sorted(range(len(lists)), key=lambda v: len(lists[v]))
    apart = {v: set() for v in range(len(lists))}
    for u, v in nonedges:
        apart[u].add(v)
        apart[v].add(u)
    colour = {}

    def go(i):
        if i == len(order):
            return True
        v = order[i]
        used = {colour[u] for u in order[:i] if u not in apart[v]}
        for c in lists[v] - used:
            colour[v] = c
            if go(i + 1):
                return True
        return False

    return go(0)


def palette(rng, k, size, near=None):
    """A random set of at most `size` colours, usually equal to `near` or a small change of it."""
    if near is not None and rng.random() < 0.85:
        out = set(near)
        if rng.random() < 0.5:
            for _ in range(rng.choice((1, 1, 2))):
                out.symmetric_difference_update({rng.randrange(k)})
        while len(out) > size:
            out.discard(rng.choice(sorted(out)))
        return out
    return set(rng.sample(range(k), rng.randrange(size + 1)))


def check_pair(rng, stop):
    """Theorem 1, Step 1."""
    tried = blocked = 0
    while time.time() < stop:
        k = rng.choice((8, 9, 10, 11))
        common = set(rng.sample(range(k), k - 7))
        core = [palette(rng, k, k - 7, common) for _ in range(7)]
        tips = [palette(rng, k, k - 6, common | {rng.randrange(k)}) for _ in range(2)]
        lists = [set(range(k)) - p for p in core + tips]
        tried += 1
        fails = not colourable(lists, [(7, 8)])
        blocked += fails
        rigid = all(p == core[0] for p in core) and len(core[0]) == k - 7
        assert fails == (rigid and any(core[0] <= t for t in tips)), (k, core, tips)
    return f"K9 - e: {tried} palette families, {blocked} fail, each exactly as Step 1 says"


def failure_type(palettes, low):
    """'a' or 'b' if the K8 lists fail in one of the two ways, else None."""
    for q in range(8):
        rest = [palettes[i] for i in range(8) if i != q]
        if not low - {q} and all(len(p) == 5 and p == rest[0] for p in rest):
            return "a"
    if len(set.intersection(*palettes)) >= 4:
        return "b"
    return None


def check_k8(rng, stop):
    """The two failure types, then Lemma 2."""
    tried = blocked = lemma = 0
    while time.time() < stop:
        low = {0} if rng.random() < 0.5 else set()
        common = set(rng.sample(range(11), 5))
        palettes = [palette(rng, 11, 4 if i in low else 5, common) for i in range(8)]
        lists = [set(range(11)) - p for p in palettes]
        tried += 1
        ok = colourable(lists)
        assert ok == (failure_type(palettes, low) is None), palettes
        blocked += not ok
        if low and palettes[0] and not ok:
            for sigma in palettes[0]:
                if any(sigma not in palettes[x] for x in range(1, 8)):
                    lemma += 1
                    rest = palettes[1:]
                    assert all(p == rest[0] and len(p) == 5 for p in rest), palettes
                    assert sigma not in rest[0], palettes
    return (f"K8: {tried} palette families, {blocked} fail, each in way (a) or (b); "
            f"{lemma} cases fit Lemma 2 and have its form")


def place(rng, palettes, i, gamma, size, keep=True):
    """Put gamma into palette i (or take it out), keeping at most `size` colours."""
    if keep:
        palettes[i].add(gamma)
        while len(palettes[i]) > size:
            palettes[i].discard(rng.choice(sorted(palettes[i] - {gamma})))
    else:
        palettes[i].discard(gamma)


def check_merges(rng, stop):
    """The list facts behind the four merge rules of section 5."""
    tried = 0
    while time.time() < stop:
        rule = rng.randrange(4)
        low = {0} if rule in (0, 3) else set()
        common = set(rng.sample(range(11), 5))
        palettes = [palette(rng, 11, 4 if i in low else 5, common) for i in range(8)]
        if rule == 0:  # two links: q0 = 0 sees g0, missed by x = 2; q = 1 sees g1, missed by x' = 3
            g0, g1 = rng.randrange(11), rng.randrange(11)
            place(rng, palettes, 0, g0, 4)
            place(rng, palettes, 2, g0, 5, False)
            place(rng, palettes, 1, g1, 5)
            place(rng, palettes, 3, g1, 5, False)
        elif rule == 1:  # three links: q0 = 0 sees g1, g2 missed by x1 = 1, x2 = 2; q1 = 3 sees g3,
            # missed by x3, which is not q0 (x3 = 1, 2 or 4)
            # (if s1 and s2 have the same colour, q0 sees it twice and has at most four colours)
            g1, g2, g3 = rng.randrange(11), rng.randrange(11), rng.randrange(11)
            place(rng, palettes, 0, g1, 5 if g1 != g2 else 4)
            place(rng, palettes, 0, g2, 5 if g1 != g2 else 4)
            if not {g1, g2} <= palettes[0]:
                continue
            place(rng, palettes, 1, g1, 5, False)
            place(rng, palettes, 2, g2, 5, False)
            x3 = rng.choice((1, 2, 4))
            place(rng, palettes, 3, g3, 5)
            place(rng, palettes, x3, g3, 5, False)
        elif rule == 2:  # one colour twice: q1 = 0 has at most four colours, one of them g;
            # q2 = 1 sees g; z = 2 does not
            g = rng.randrange(11)
            palettes[0] = palette(rng, 11, 4, common)
            place(rng, palettes, 0, g, 4)
            place(rng, palettes, 1, g, 5)
            place(rng, palettes, 2, g, 5, False)
        else:  # shared colour: q0 = 0 low and q = 1 see g; z = 2 does not
            g = rng.randrange(11)
            place(rng, palettes, 0, g, 4)
            place(rng, palettes, 1, g, 5)
            place(rng, palettes, 2, g, 5, False)
        tried += 1
        assert colourable([set(range(11)) - p for p in palettes]), (rule, palettes)
    return f"merge rules: {tried} palette families, all colour"


def check_solver():
    """K10 minus a triangle is not biplanar: exact solver, then drat-trim."""
    python = ROOT / ".venv/bin/python"
    solver = ROOT / "tools/earth_moon_solver.py"
    drat = ROOT / "artifacts/tmp/native/bin/drat-trim"
    edges = [[u, v] for u, v in itertools.combinations(range(10), 2) if not (u >= 7 and v >= 7)]
    with tempfile.TemporaryDirectory() as work:
        work = Path(work)
        (work / "k7_join_3.json").write_text(json.dumps({"num_vertices": 10, "edges": edges}))
        subprocess.run([python, solver, "check", work / "k7_join_3.json", "--out", work / "out",
                        "--split-first", "--seconds", "600", "--drat-trim", drat,
                        "--proof-seconds", "600"], capture_output=True)
        run = next((work / "out").iterdir())
        found = json.loads((run / "result.json").read_text())["verdict"]
        verified = subprocess.run([python, solver, "verify", run, "--input", work / "k7_join_3.json",
                                   "--drat-trim", drat, "--proof-seconds", "600"],
                                  capture_output=True, text=True)
        replayed = json.loads(verified.stdout[verified.stdout.index("{"):])["verdict"]
    assert found == replayed == "NOT_BIPLANAR", (found, verified.stdout)
    return (f"K10 minus a triangle ({len(edges)} edges): {found}; the independent replay with "
            f"drat-trim also gives {replayed}")


if __name__ == "__main__":
    numbers = [a for a in sys.argv[1:] if not a.startswith("--")]
    seconds = float(numbers[0]) if numbers else 30
    rng = random.Random(1)
    for check in (check_pair, check_k8, check_merges):
        print(check(rng, time.time() + seconds / 3))
    if "--solver" in sys.argv:
        print(check_solver())
