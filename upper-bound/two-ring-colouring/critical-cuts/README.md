# Cuts in two triangulations and the next order

**Research draft, pending independent review.** The [14-page note](report.pdf) proposes eleven-colourability through order 101. This would give **at least 102 vertices** for a biplanar graph requiring twelve colours, if one exists. The universal interval remains 9 through 12.

## An order-independent theorem

Let H be biplanar, not eleven-colourable, with every proper induced subgraph eleven-colourable. Write D = 6n − 12 − e(H). For a set S with at least two vertices on each side, put P = V(H) − S, p = |P| and D_S = 6|S| − 12 − e(H[S]). The proof on pages 1–5 treats either of two hypotheses.

1. D ≤ 1.
2. H has minimum order among all counterexamples and is the simple union of two triangulations, with shared edges permitted.

In either setting the note gives **p + 11(D_S − D) ≥ 67**. At values 67 through 75, there is an eleven-colouring of H[S] using all eleven colours at sites adjacent to P, with distinct colours among the S-neighbours of each vertex of P. In the first setting every eleven-colouring of H[S] does this. In the second the universal quantifier also holds if S is connected on both pages.

The first part does not use the earlier finite two-cycle enumeration. Its external inputs are the [Kostochka–Yancey bound](https://arxiv.org/abs/1408.0846), the [exclusion of a biplanar nine-clique](https://jgaa.info/index.php/jgaa/article/view/paper582) and elementary properties of Ore compositions. See the [source audit](../../agent-1/2026-12-09-two-page-low-reduction/README.md) and [earlier label calculation](../twelve/report.pdf).

The key count uses repeated endpoints of crossing edges. A face of a connected component on one side of a triangulation accounts for a whole boundary walk of triangles across the cut. Their contributions sum even at cut vertices or bridges. In a drawing with shared edges, a separate construction moves an isolated site on the S side to force a sufficiently varied colouring. The argument allows a new colouring in that case. Page 14 gives a small illustrated example of this distinction.

## Applications and limits

* Pages 6–11 address order 101. This part depends on the [potential argument](../twelve/report.pdf), [comparison of omitted sets](../through-99/report.pdf) and [order-100 addendum](../through-100/report.pdf). The new boundary requirement is used when two lifts meet in only one site and when excluding cuts with a connected omitted side.
* Pages 12–13 give 106 as a lower bound in the branch with the stated spanning and common-neighbour hypotheses. The graph itself must be a 12-critical union of two edge-disjoint triangulations. A smallest witness at 102 or 103 would need two full layers and a low vertex with a nonadjacent neighbour pair for which every critical quotient omits another vertex. **Neither entire order has been excluded.**
* The theorem does not ensure that a cut with value between 67 and 75 exists. A general argument must handle the higher values as well, or force a reduction by some other means. There is no claim of priority, peer review or a universal eleven-colour proof.

## Verification

Use Python 3.10 or later with assertions enabled. The checker imports the earlier sphere representatives and the spanning and cycle calculations. It uses no external packages. Run from this directory.

```sh
sha256sum -c SHA256SUMS
python3 -B -S verify.py | diff -u checks.txt -
```

The [joint replay](../replay-all.sh) checks that each verifier exits successfully before comparing outputs. The [editable proof](report.tex) uses pdfLaTeX with TikZ. Run twice in a working copy to fill the total page count.

[geometry.py](geometry.py) checks 798 nonempty proper labelled cuts over nine sphere triangulations of orders four through seven, and all cuts of two ten-site drawings of the illustrated control. The two drawings have different edges and share all nine crossing edges. A colour can miss four of those edges before adding the star, and must miss at least six afterwards. The example checks the local mechanism only.

[verify.py](verify.py) checks the label-drop thresholds, replays the 20,529 two-cycle placements, checks the descent budgets and overlap margins, and enumerates the possible numerical cut cases after the disconnectedness requirement. It also checks the revised spanning weights. See [checks.txt](checks.txt). These tests do not verify the mathematical reductions. Particular review targets are the face walk in the presence of bridges, the change of colouring when a site is moved, and the exceptional small intersection with the two layers on page 8.
