# Eleven colours through order 99

**Proposed bound, pending independent review.** The [12-page argument](report.pdf) would imply that any biplanar graph requiring twelve colours has at least 100 vertices. The deficit-one case at 100 is excluded as well. This leaves the case of two disjoint triangulations at order 100 and the broader problem at larger orders. The project interval remains **9 through 12**.

## How the argument works

1. Pages 1–4 extend the potential estimates of [the earlier order-95 draft](../twelve/report.pdf). A first nonspanning critical quotient lifts to at least 50 vertices and has induced potential at most 208. The earlier final bound is unnecessary as a separate hypothesis.
2. Pages 4–6 exclude the alternative in which all first choices span. At degree twelve, sets of clique neighbours arising from the low vertices either coincide or meet in at most one vertex. The charge calculation gives at least 102 vertices in that branch.
3. Pages 6–8 compare a minimum omitted set with every first descent rooted there. Even if the omitted sets intersect in only the root, a bound on edges between their exclusive parts gives the needed local rule.
4. Pages 8–10 count degree-twelve edges using the two facial cycles. The sole exhaustive step of the new argument is inequality (4) on page 9. The resulting cut has at most eighteen edges.
5. Pages 10–12 use Hall's theorem and each layer's face lengths separately. Only three configurations could expose eleven boundary sites. The last two pages exclude them, including the possibility of one isolated vertex in a drawing.

## Replay and review

Use Python 3.10 or later with assertions enabled. No external modules or solver are required.

```sh
sha256sum -c SHA256SUMS
python3 -B -S verify.py | diff -u checks.txt -
python3 -B -S cycles.py | diff -u cycles.txt -
```

The [joint replay](../replay-all.sh) checks both this directory and its predecessors, propagating script failures before comparing output. Rebuild the PDF by running `pdflatex report.tex` twice in a working copy.

* [verify.py](verify.py) uses sets and simultaneous updates on all 20,529 labelled placements with at most four exceptional positions. Other routines audit the potential arithmetic, the old spanning estimates in the new ranges, the charge recurrence, the protected-neighbour cases and the cut inequalities. In the depth-one equality case at order 81 the additional strict argument is on page 9 of the earlier draft.
* [cycles.py](cycles.py) independently implements the local calculation using bit masks and immediate updates on one cycle at a time. It combines the per-cycle minima by all allowed length and exception splits. The two programs agree on minima 150, 120, 96, 60 and 38. This cross-check addresses the enumeration only. Both programs implement the same mathematical rule.
* The proof still requires mathematical review. In particular check the extended one-label argument, the disjoint-or-identical count, preservation of the intersection under identification, and the equality of the boundary walks with the eleven exposed labels. No program here enumerates all biplanar graphs or verifies the whole proof.

## Dependencies and scope

The [earlier sources](../twelve/README.md#sources-and-limits) and [density audit](../../agent-1/2026-12-09-two-page-low-reduction/README.md) record the Kostochka–Yancey potential bounds and the exclusion of biplanar K₉. Pages 2–3 use the earlier interior and lifted rotation estimates with explicit range checks. The comparison on page 7 uses the induced-edge identity also used in [Vertex Squeeze II](../../vertex-squeeze/PACKING.md). No claim of priority is made.

At order 100 with 588 edges, the potential is 64. In the earlier one-label proof the pairing lower bound can now miss one pair and the strict comparison with 86 + 22t can become equality. The range extension on page 2 stops before that case. A sequence of increasing finite order bounds alone does not establish eleven-colourability at all orders.
