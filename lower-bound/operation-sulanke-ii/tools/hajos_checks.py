"""Replay the Hajós computations behind Theorem H (THEOREMS.md). Writes data/hajos.json.

* tau_t profiles of Sulanke's graph for the three edge types (LP floats, informational);
* all 24 labelled joins S Δ S of the representative edges: biplanarity (both layers planar) and
  exact chi_f (rational certificate checked by emk.check_frac), compared with Theorem H;
* Sulanke stars with r = 1, 2, 3 clique-edge leaves: exact chi_f vs (8.5+7.5r)/(1+r);
  9-chromatic by Hajós' theorem, also DRAT-certified non-8-colourable here.
"""
import json, sys
from fractions import Fraction
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import emk, hajos

HERE = Path(__file__).resolve().parents[1]


def exact_chif(N, P, Q):
    EE = sorted(set(P) | set(Q))
    assert emk.check_split(N, EE, P, Q)
    A = emk.adj_masks(N, EE)
    fc = emk.frac_certificate(N, A)
    lo, up = emk.check_frac(N, A, fc)
    assert lo == fc["lower"] and up == fc["upper"]
    return lo, up, EE


def main():
    n, E, E1, E2 = emk.load(emk.ROOT / "validation/sulanke.json")
    S = (n, list(E1), list(E2))
    A = emk.adj_masks(n, E)
    C5 = [c for c in emk.complement_components(n, A) if len(c) == 5][0]
    types = {}
    for e in E:
        types.setdefault(sum(v in C5 for v in e), []).append(e)
    out = {"tau_profiles": {}, "joins": [], "stars": []}
    for t, es in sorted(types.items()):
        e = es[0]; Ed = hajos.delete_edge(n, E, e); Ad = emk.adj_masks(n, Ed)
        out["tau_profiles"][str(t)] = {"edge": e, "chi_f_minus_e": str(emk.frac_certificate(n, Ad)["lower"]),
                                       "tau": {str(tt): hajos.tau(n, Ad, e[0], e[1], tt) for tt in (7.5, 7.75, 8, 8.25, 8.5)}}
    slope = {0: 1, 1: 2, 2: 2}
    for t1 in sorted(types):
        for t2 in sorted(types):
            if t2 < t1:
                continue
            e1, e2 = types[t1][0], types[t2][0]
            for o1 in (e1, e1[::-1]):
                for o2 in (e2, e2[::-1]):
                    (N, P, Q), _ = hajos.join(S, o1, S, o2)
                    lo, up, EE = exact_chif(N, P, Q)
                    pred = Fraction(17, 2) - Fraction(1, slope[t1] + slope[t2])
                    out["joins"].append({"types": [t1, t2], "e1": o1, "e2": o2, "n": N, "m": len(EE),
                                         "chi_f": str(lo), "exact": lo == up, "theorem_H": str(pred),
                                         "agrees": lo == pred})
    K6 = [v for v in range(n) if emk.popcount(A[v]) == n - 1]
    match = [(K6[0], K6[1]), (K6[2], K6[3]), (K6[4], K6[5])]
    for r in (1, 2, 3):
        g = S
        for e in match[:r]:
            g, _ = hajos.join(g, e, S, (K6[0], K6[1]))
        N, P, Q = g
        lo, up, EE = exact_chif(N, P, Q)
        dr = emk.drat_certify(N, EE, 8, HERE / "certificates" / f"sulanke-star-{r}", "non8")
        col = emk.kcolour(N, EE, 9)
        pred = (Fraction(17, 2) + Fraction(15, 2) * r) / (1 + r)
        (HERE / "certificates" / f"sulanke-star-{r}" / "graph.json").write_text(json.dumps(
            {"n": N, "E1": P, "E2": Q, "nine_colouring": col}))
        out["stars"].append({"r": r, "n": N, "m": len(EE), "chi_f": str(lo), "exact": lo == up,
                             "formula": str(pred), "agrees": lo == pred, "non8_drat": dr["status"],
                             "nine_colouring_ok": col is not None})
        print(out["stars"][-1], flush=True)
    assert all(j["agrees"] and j["exact"] for j in out["joins"])
    (HERE / "data" / "hajos.json").write_text(json.dumps(out, indent=1))
    print("joins", len(out["joins"]), "all agree with Theorem H")


if __name__ == "__main__":
    main()
