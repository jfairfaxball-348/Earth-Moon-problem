# Excluding order 100

**Research draft, pending independent review.** The [six-page addendum](report.pdf) proposes that every finite simple biplanar graph on at most 100 vertices admits eleven colours. Consequently a graph requiring twelve colours, if one exists, would have at least **101 vertices**. No witness or universal upper-bound improvement is claimed.

## Proof dependencies

Read [Eleven colours through order 99](../through-99/report.pdf) as A and the [earlier potential argument](../twelve/report.pdf) as B. This addendum uses A for orders below 100 and for the deficit-one exclusion at order 100. The remaining case has 588 edges, two edge-disjoint sphere triangulations and potential 64. The original sources are recorded in [B's notes](../twelve/README.md#sources-and-limits) and the [density audit](../../agent-1/2026-12-09-two-page-low-reduction/README.md).

* Pages 1–2 give a cut lemma that holds at arbitrary order under its stated hypotheses. If every colouring concentrates the crossing edges on one colour, pairs of those edges force new edges on the coloured side. The incident triangles make it possible to demand the same edge twice.
* Page 3 rules out the remaining single added edge by counting on its biplanar deletion. The extra edge has no assumed page assignment. The ten-vertex omission calculation uses the fact that even one missing edge leaves a nine-clique.
* Pages 4–5 update the descent and intersection arguments, including the possibility that two lifted sets each have exactly 50 vertices.
* Pages 5–6 treat the enlarged boundary cases. In particular, at zero internal excess a low boundary vertex has tighter clique or degree constraints. These give the strict inequalities needed for the final comparisons.

## Reproduction

Use Python 3.10 or later with assertions enabled. The checker imports the cycle and charge functions from [A's checker](../through-99/verify.py). From this directory run

```sh
sha256sum -c SHA256SUMS
python3 -B -S verify.py | diff -u checks.txt -
```

Alternatively run `sh replay-all.sh` from the parent directory to include all previous finite checks and the separate single-cycle implementation. The [editable source](report.tex) builds with two runs of pdfLaTeX.

The checker covers the numerical inequalities, the necessary depth ranges, the charge recurrence, the 20,529 two-cycle placements and the final four boundary comparisons. The completeness of the reductions and the geometric arguments are mathematical proof obligations. No general theorem is certified solely by the log.

## What remains open

For order 101 the deficit could be zero or one. The zero-deficit potential is 62, while deficit one gives 84. The nonspanning arguments would need new range checks. The general Earth–Moon problem requires a method valid with unbounded order and arbitrary deficit. The order-independent cut lemma here has hypotheses that still have to be forced, or replaced, to obtain such a result.
