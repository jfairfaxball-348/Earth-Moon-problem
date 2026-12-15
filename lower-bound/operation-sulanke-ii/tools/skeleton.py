"""Fractional-colouring skeletons: protected non-edges that keep chi_f <= k.

skeleton_from(graph, weights): take an exact optimal fractional colouring, relabel the vertices to
template order (heavy first, then S, then other lights) and return the sets, their weights and
all pairs inside sets (to be protected as non-edges)."""
import sys, json
from fractions import Fraction
from itertools import combinations
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import emk, hajos


def sulanke_pair_skeleton():
    n, E, E1, E2 = emk.load(emk.ROOT / "validation/sulanke.json")
    S = (n, list(E1), list(E2))
    (N, P, Q), m2 = hajos.join(S, (0, 1), S, (0, 1))
    EE = sorted(set(P) | set(Q)); A = emk.adj_masks(N, EE)
    fc = emk.frac_certificate(N, A)
    w = fc["dual_weights"]
    heavy = [v for v in range(N) if w[v] == 2]
    Sset = [6, 7, 8, 9, 10]
    other = [v for v in range(N) if w[v] == 1 and v not in Sset]
    order = heavy + Sset + other
    lab = {v: i for i, v in enumerate(order)}
    sets = [(sorted(lab[v] for v in emk.bits(Sx)), str(q)) for Sx, q in fc["primal"].items()]
    pairs = sorted({(a, b) for s, _ in sets for a, b in combinations(s, 2)})
    return {"n": N, "H": len(heavy), "L": N - len(heavy), "sets": sets, "protect": pairs,
            "chi_f_upper": str(fc["upper"])}


if __name__ == "__main__":
    sk = sulanke_pair_skeleton()
    print(sk["n"], sk["H"], sk["L"], len(sk["sets"]), len(sk["protect"]), sk["chi_f_upper"])
    Path(sys.argv[1]).write_text(json.dumps(sk))
