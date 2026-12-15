# Deficit, cuts and eleven colours through order 105

**Research draft for independent review.** The [27-page note](report.pdf) proposes that every biplanar graph on at most 105 vertices is eleven-colourable. A witness requiring twelve colours would therefore need at least **106 vertices**. Its existence is open. The universal interval remains **9–12**.

## Results without an ambient order bound

* **Cuts** (pages 2 and 22–24). Let G have minimum order among biplanar graphs without an eleven-colouring. Write D = 6n − 12 − e(G). For a cut of size W with at least two vertices on each side, W + D ≥ 20. With at least three on each side, **W + D ≥ 21**. Complete the two layers independently. The sharper count uses only additions across this cut and counts shared crossings by occurrence. At twenty occurrences, a two-colour Hall obstruction has at most ten boundary sites on the two-colour side. For a one-colour obstruction, at most one colour can see eleven opposite sites. The choice of which component to contract can depend on that colour.
* **Spanning** (pages 3–5). In a 12-critical biplanar graph, call a degree-eleven vertex good if every nonedge among its neighbours admits a spanning 12-critical choice after deleting the vertex and merging the pair. With b other degree-eleven vertices, **120n + 411b ≥ 12744 + 414D**. This implies the suggested 120n ≥ 12672 + 376D when b = 0, with no common-neighbour restriction. The weights charge clique components of the degree-twelve neighbours. A rotation with a three-cycle and two runs of three between high sites shows why the raw weights alone fail. They pay 156 + 216 < 411 for two degree-thirteen sites. Either the runs coalesce or a low diamond prohibits that case.
* **One split** (page 20). A 12-critical graph that becomes biplanar on splitting one vertex with one preimage per edge has order at least 38. Below 49 the split graph must be full. Through order 88 the quotient has potential at most 78. With a path between the terminals through omitted vertices on one page, the corresponding critical quotient has order at least 60. Compare [Vertex Squeeze, section 2](../../vertex-squeeze/README.md#2-size-of-one-inequality-core).
* **Conditional comparison** (page 21). In a critical minimum counterexample with D = 0, either all two-sided potential drops are at least 152 or a maximum-size side of drop at most 150 forces an additional omission for one of the permitted pairs. This covers the full eleven-label range of [K](../critical-cuts/report.pdf). Forcing such a side and ruling out that omission both remain open.
* **Colour labels** (pages 25–27). In that same setting, if such a side S exists, every maximum-size one has induced deficit at most two and complement size 45–75. In the critical graph on this complement and the eleven colour labels, for each colouring of S some ordinary low root has a neighbour pair forcing a further ordinary omission. Each such critical choice retains at most one label. A single retained label permits separate planar contractions. A second mixed identification rules out deficit three. At deficit two, a mixed pair forcing an omission must use an ordinary terminal with no crossing and a spoke in a page with no crossing at the root. These restrictions do not require the full eleven-label graph to be biplanar.

## Audit of the finite-order argument

The preceding [nonspanning proof](../nonspanning/report.pdf) ends with the numerical possibility W = 20 at 104. Its reductions cannot simply be reused at the new endpoint. The following are the main review points, with local page numbers in this note.

1. Pages 6–8 use the cut and potential estimates to get at least sixteen omissions. The Gallai block calculation adapts [Vertex Squeeze II, section 3](../../vertex-squeeze/PACKING.md) and [its verifier](../../vertex-squeeze/check_packing.py), adding [the unused-colour restriction](../../agent-2/LIGHT_PALETTES_AND_HEAVY_C5.md). The margin at twelve omissions and deficit zero is one edge.
2. Pages 9–10 handle a split low even at potential 80. At high excess two, retaining the edges from high to degree-twelve vertices and checking the one-gap case are both important. The resulting ceiling of 78 excludes deficit one and also excludes a lost edge in a first descent.
3. Pages 11–15 extend the interior argument down to 58 in the first quotient. At depth two the potential can be 62 or 64. The small-order argument proves the interior estimate **before** bounding the third quotient's order. It uses [Gallai's theorem](../through-26/report.pdf), an independent-triple estimate and the partial-contact argument on an enlarged low clique. The exceptional sites are never assumed to give a biplanar quotient.
4. Pages 16–19 use fewer identifications than earlier proofs. A mixed pair is used only with at most four neighbours across the cut at its omitted-side end. A pair that cannot be protected together costs at most one counted edge in the relevant case. The local estimate needs only shortcuts within the omitted side. Non-low crossings give a lower bound of 16 against upper bounds of 0 and 12 at 104 and 105. This route needs just the twenty-edge lemma. The stronger lemma of pages 22–24 independently excludes that cut.

The first quotient could have potential 78 with one lost edge at order 106. At 107 even the new spanning inequality alone permits b = D = 0. These are arithmetic possibilities. Neither gives a graph. At arbitrary order the absolute ceiling on lift potential does not bound its difference from the original potential. A lower bound on the total size of a quotient also does not specify how the retained vertices split across a second cut.

## Reproduce the checks

Run in this directory using Python 3.10 or later with assertions enabled.

```sh
sha256sum -c SHA256SUMS
python3 -B -S verify.py > /tmp/deficit-checks.txt
diff -u checks.txt /tmp/deficit-checks.txt
python3 -B -S crosscheck.py
```

[verify.py](verify.py) uses integer arithmetic, doubling the half-integral charges. It checks the capacity recurrence, short rotations including an empty page, contact bounds, spanning margins, small-order ranges, the intersection comparisons, all 20,529 relevant labelled placements on the two cycles, the numerical cases for twenty crossings and the label-count bounds. See [checks.txt](checks.txt). The optional [crosscheck.py](crosscheck.py) independently forms the connected components on both cycles and enumerates all 1,355 affordable charge multisets. The [joint replay](../replay-all.sh) also checks the earlier notes. These finite tests do not certify the structural reductions, cited theorems or exhaustiveness of the mathematical case analysis.

For the PDF, compile [report.tex](report.tex) twice with pdfLaTeX to resolve page totals. Run `python3 collect-proof.py` in the parent directory to rebuild the [collected proof](../earth-moon-proof.pdf) with pypdf 6 and pdfLaTeX. The new note starts on PDF page 60.
