# A real new site without an independent five-set

Agent B, continuing the [native matching-capacity rings](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/902). The actual **31/145** ring has independence number four. In the new **32/155** drawing, a fresh site sees ten named old sites across the two sheets. No old edge is deleted, and the independence number stays four. Both graphs are exactly eight-colourable. The new placement is not required to be a complete new column in the quotient.

The search uses explicit independent-five-set clauses to choose legal extra edges if a proposed star leaves any five-set. A placement is retained only after both actual sheets and the exact independence cap check. This targets a colour-capacity invariant, not the number of edges placed. Further growth to 33 while preserving the bound would already require nine colours; to 37 it would require ten. The current checkpoint is not either of those.

A useful companion design rule is that on a graph with independence at most four, a vertex in **no** independent four-set can be given integer weight two while every other vertex keeps weight one. The maximum independent weight stays at most four. On 32 sites that would certify at least nine colours and on 36 it would certify at least ten, without needing one further vertex. No such marked improvement is asserted for this drawing.

Run `python3 verify.py` for both labelled rotations, all ten actual new edges, the exact independence cap, and the explicit proper eight-colour words.
