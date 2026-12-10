# Odd geometry on shared poles; signed colour circuits without a common hub

The objective is an actual ten-colour biplanar graph. The native controls here take four colours. The compact exact-ten target is proved nonbiplanar; the two sparse exact-ten targets have **uncertified geometry**. None is a lower-bound witness.

## Native all-sealed odd rings

The [two-hinge controls](../2026-12-10-one-hinge-parity-seams/README.md) show that a single seam can seal on both sides of both sheets. Here an entire odd ring does so while its connector edges really exist. The shared poles and flanks are important, not a cosmetic identification.

On a sheet put the hub x, two flanks u,v, and all rim ports on separate h–j paths, where h,j are common poles. Put the two flank paths immediately before and after x to draw the edges x–u and x–v. The remaining paths are consecutive. The first sheet owns a spanning path of the odd rim; the other owns the closing edge and reverses the port order as needed. Fresh midpoints in the second sheet keep its h/j-to-port and h/j-to-x legs disjoint from the first sheet's edges. Each cap uses the common poles and flanks and two adjacent rim ports. In each cap, on each sheet, adding a hub-to-port edge creates a K3,3 subdivision: the triple {h,j,x} talks to the two flanks and that port. Thus all comparisons are sealed in both books even though the actual adjacent-port edges are present.

The checked controls have 18/39, 24/53, 30/67 and 36/81. The odd rim with one pole gives a four-colour lower bound, and the supplied four-words give equality. They give drawable host geometry, not a colour lock.

**Why the shared region matters.** In a ring of at least five cups whose non-neighbours meet only in x, consider the actual connector edge p(i−1)–p(i) in cup i on sheet g. If x connects to p(i−1) within cup i−1 on g, that path followed by the edge is exterior to cup i+1 except at its endpoints, and contracting it makes x–p(i) addable there. Otherwise x–p(i−1) is addable in cup i−1 by disconnection. In particular, with that disjoint-outside-hinges hypothesis two consecutive seams cannot both be sealed on both sides of this sheet. The new controls avoid the hypothesis through literal, genuinely common poles and flanks.

## Four signed OR cells without a common hub

Use two distinct real anchors 0 and 3. The literal tips for 0 are 1,2; the tips for 3 are 4,5. Add real edges 1–2 and 4–5. A literal holds when its tip has the anchor's colour; a variable may have neither literal, but cannot have both.

For all four choices (u,v) from {1,2}×{4,5}, attach an independently checked native OR-cap: in every nine-colouring either 0=u or 3=v holds. The four caps have private interiors; only real boundary sites are identified. If the composite had a nine-colouring, choose a false literal at each anchor. The corresponding cap forbids their joint falsity. This proof does not assume exactly one true literal, common names for the two anchors, or coverage of auxiliary virtual edges.

Three explicit targets are recorded:

| n / m | Cell mix | Geometry |
| --- | --- | --- |
| 30 / 167 | four K10 minus two disjoint edges | **Nonbiplanar**, for the overlap reason below |
| 76 / 421 | alternating 21- and 22-vertex quiet-comparator positive OR cells | Uncertified |
| 74 / 407 | four 21-vertex folded-star OR cells | Uncertified |

The inputs are drawn from the previously checked native OR cells. Independent replay below checks the exact local graph and excludes joint inequality in each literal cap, verifies the four-clause contradiction, and checks an actual proper ten-word. The complete targets are K9-free. Local charts do not establish a global split; even independently rotating the four fixed charts and resolving duplicate edge ownership did not yield one. Bounded repartition attempts do not exclude the two sparse targets.

**The compact repeat cannot work.** In a compact cell, adding either missing literal edge leaves K10 minus one edge, which contains K9. Consequently either literal pair is sealed in *both sheets of every planar partition* of a compact cell. Two cells using the same literal meet in its two terminals and the other variable's anchor, and in no other sites. The [one-hinge gluing lemma](../2026-12-10-one-hinge-parity-seams/README.md) requires one side to admit the missing edge on each book. This contradiction proves that 30/167 is nonbiplanar. More generally, two such compact cells cannot share a literal at an intersection of at most three real sites. Do not rerun a partition search on it. The verified fixed charts of the sparse cells also have sealed literals, but absence of an opening in those charts does not prove that all sparse charts seal.

This split topology can be used constructively without insisting on the full four-clause assembly. Two positive clauses sharing one literal and routing opposite tips of a second variable would force an actual equality on the common pair. That is a useful input for Agent A's latest conditional destination gates, provided the geometry is certified with real shared sites. It is not justified to infer equality merely from an available edge or a possible colour word.

Run `python verify.py` with NetworkX and PySAT. `python rings.py` reconstructs the labelled odd-rim controls.
