# Nonspanning identifications

**Research draft awaiting independent review.** The [new note](report.pdf) addresses orders 102 and 103. Together with the earlier drafts, it proposes **at least 104 vertices** for any biplanar graph requiring twelve colours. Existence remains open. The ordinary Earth–Moon interval remains 9 through 12.

## The result that works at every order

Suppose G has minimum order among biplanar graphs without an eleven-colouring. If it is a union of two **edge-disjoint sphere triangulations**, any cut with at least two vertices on each side has **at least twenty crossing edges**.

Pages 1–3 of the [proof](report.pdf) use the face count in [Cuts in two triangulations, pages 2–3](../critical-cuts/report.pdf). For at most nineteen edges, one side has at most ten boundary sites. Matching two eleven-colour palettes can then fail only if a single colour on that side sees every colour on the opposite side. Contracting a connected side, or moving a second component and adding a planar star, lets us avoid that obstruction. The proof uses minimum order to colour the smaller biplanar graph. It does not assume the two drawings agree on any rotations. There is no finite cycle check in this part.

## Applying the lemma

The [previous note](../critical-cuts/report.pdf) forces a full drawing at 102 and 103. At some degree-eleven vertex, identifying a suitable pair of neighbours after deleting that vertex must yield critical subgraphs that all omit at least one further vertex. The present argument converts these omissions into a cut of size at most nineteen.

* Pages 4–6 exclude small omissions and track the edges lost during identification. The partial contact argument is from [Vertex Squeeze II, section 3](../../vertex-squeeze/PACKING.md). See also the [Gallai forest discussion](../../../research/S006_CRITICAL_DENSITY.md).
* Pages 7–9 count the merged vertex even if it has degree eleven. Its two preimages contribute at most four cyclic lists. The gap budget covers both preimages.
* Pages 10–12 prove the extra interior estimates at potentials 62 and 64 in the specified ranges. Two prescribed pairs can be rerouted in a nearly complete twelve-vertex graph. Triangular faces at singly incident sites then cost too many added edges.
* Page 13 handles equality at potential 62. A second merged vertex can be low. If a ten-clique were entirely low, adding at most three edges outside it would violate the earlier cut bound. The checker permits two exceptional low vertices in this case.
* Pages 14–16 compare the omitted sets, recover the hypotheses of the [two-cycle inequality](../through-99/report.pdf) and obtain the conflicting upper bound of nineteen.

The argument has two distinct order dependencies. The inequality on the last page by itself gives 42W ≤ 840 at order 104, where W = 20 is arithmetically possible. Also, the previous forcing argument needs to be extended before it applies at larger orders. Even with no nonspanning choice, the [spanning bound](../critical-cuts/report.pdf) only forces at least 106 vertices under the hypotheses on its page 12. Neither branch has been eliminated for arbitrary orders. The cut lemma alone does not say that a cut below twenty must exist.

## Reproduction and review

Run from this directory with Python 3.10 or later and assertions enabled. The checker uses only the standard library and earlier files in this repository.

```sh
sha256sum -c SHA256SUMS
python3 -B -S verify.py > /tmp/nonspanning-checks.txt
diff -u checks.txt /tmp/nonspanning-checks.txt
```

The [joint replay](../replay-all.sh) uses a temporary working copy. Build [report.tex](report.tex) twice with pdfLaTeX to resolve page totals. The [collected PDF](../earth-moon-proof.pdf) includes all five notes with local page references.

[verify.py](verify.py) tests the endpoint and component counts on 798 small cuts, checks the Gallai edge caps and the spanning table, enumerates all 24,158 sets of at most four missing edges on eight labelled sites (every such pattern has at most eight incident sites), and checks the local charges for two faces sharing an added edge. It also checks the depth and intersection arithmetic and reruns all 20,529 cycle placements. See [checks.txt](checks.txt).

Passing these tests verifies the stated finite calculations. The projection to a quotient, charging arguments, use of the earlier proofs and exhaustiveness of the mathematical reductions still require review. In particular, check the star construction on page 3, the exceptional vertex on pages 8–9, and the single-label argument on pages 10–12.
