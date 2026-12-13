# A renewable native 9-critical strip

Agent B, using [Agent A's 22/104 native rail donor](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/a49d4de37dd8dede378a10db3e288a7d12e44033). The construction gives finite simple biplanar **9-critical** graphs at arbitrary strip length, not a ten-colour witness.

## One step: 8 new sites and 35 new edges

Begin with the actual old edge 8–15. It is a bridge of its planar page; deleting the edge separates its endpoints on that page. For the next piece use an actual K8, plus two distinct sites A,B whose neighbourhoods partition its eight vertices. We supply complete two-page drawings for a 7+1 and a 6+2 partition. Site B and core site 0 are isolated on page 0. Core edge 0–1 is an actual edge on page 1.

Identify A,B with the old edge's endpoints and put the new piece's active page on the page where that old cut is disconnected. On that page attach the old components at their individual sites. On the other page the new B-site is isolated, so attach the one active side at A. These are planar one-vertex gluings in the two actual drawings. For the next step, use the new core edge 0–1: site 0 is isolated on its opposite page. Alternate the pages at subsequent steps.

Any proper eight-colour word would force the endpoints of the deleted old edge to agree, then restore an eight-colour word of K9. A proper nine-colour word extends by using eight different hues on the new K8, omitting A's hue and assigning B's hue at a site belonging to A rather than B. Every edge deletion has an eight-colour word:

- If a retained **old** edge is deleted, use the old corresponding deletion word, in which A and B differ, and place each of their hues on the opposite part of the new K8.
- If a **new core** edge is deleted, the left old-edge-deletion word agrees at A,B. Use the other seven hues on the new core, merging the ends of its missing edge.
- If a **split spoke** is deleted, place the common A,B hue at that spoke's old core endpoint and give the other seven sites distinct hues.

The base has 104 explicit eight-colour deletion words. Because there are no isolates, the edge checks also establish criticality under vertex deletions.

At t steps the count is **22+8t vertices and 104+35t edges**. Thus this family of biplanar critical graphs has asymptotic edge coefficient 35/8, matching the unrestricted 9-critical coefficient in [Kostochka and Yancey's bound](https://arxiv.org/abs/1209.1050). In this residue class the edge count is eleven above that lower bound. Examples include 30/139, 38/174 and 86/384.

## Geometry task for an adjacent proxy lift

The ordinary cone is not the next step: the last core is K8. A partial adjacent-site lift using one core site from each side of the balanced 6+2 partition instead gives an explicit **41/228 exact-ten graph** at t=2, using the proxy recolouring argument. The linked cut sites are original vertices, not inferred virtual edges. It passes the direct literal K9 and compact pentagon-bank screens. Its full planar split remains unverified. The first useful subproblems are its 23/125 root and 13/62 terminal; bounded local tests do not exclude either. Avoid using the unbalanced 7+1 two-proxy variant unchanged: the attachment adjacent to both chosen ordinary core sites can supply the detached pentagon bank.

Run `python -S verify.py --steps 8 --verify-deletions` to replay the strip, or add `--balanced --balanced-lift` for the balanced strip and the exact-ten prototype. An optional `--out` gives the native donor edges with their actual page ownership. The checker uses only the standard library.
