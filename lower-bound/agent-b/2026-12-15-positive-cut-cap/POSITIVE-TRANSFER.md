# Opposite-quiet positive transfer and a reciprocal join

A genuine biplanar transfer can **accept a hard pair as its input**, not merely outguess a missing-face check. This is a constructive complement to the [quiet output comparison](QUIET-OUTPUT-VETO.md). The two devices have different geometry: the comparison puts two otherwise isolated *outputs* together on one page; the transfer takes two *inputs* that are isolated on opposite pages.

## The transfer

Start with the same 18/91 native positive cap. Move apex spoke (1,17) from page 0 to page 1 and move old edge (2,7) the other way. No edge is removed. Split the apex into vertices 17 and 18, one owning each page's spokes; vertex 18 is isolated on page 0, and 17 is isolated on page 1. The result is a literal **19/91 [45+46]**, still K8-free. If the two inputs agree in a proper nine-colouring, all 17 old sites avoid that hue, so at least one of the eight old cut pairs agrees: otherwise the old nine-chromatic graph is eight-coloured. Each of the eight singleton demands occurs at equal inputs. Distinct inputs with every cut pair different also occur. The latter mode is essential: the transfer is not an unconditional inequality device.

Let a transfer have distinct input labels that are isolated on opposite pages. To mount it at any distinct host sites, identify one input to each site. Keep the private labels disjoint. In each page there is only one possible common nonisolated vertex. The union is planar by a vertex sum (allowing disconnected components), so there is no requirement that the host sites share a face, and the new component gives no return between them on either page. If there are both an equal-input and a distinct-input proper nine-word, then **any** proper nine-word of the host extends across this mount: choose the matching input pattern and permute the hues. In particular a tree of such separately mounted transfers cannot by itself raise the chromatic number; genuine feedback, a stronger constrained terminal, or a shared private support is required.

The **35/182 [90+92]** control mounts the unit directly on gap (1,12) of the original cap. That input pair is separately noncofacial on both original host pages, even allowing re-embedding with the edges assigned to those pages. The actual rotations and eight target words show that when the host uses this gap as its singleton, the child can realize any one of its eight singleton choices. A ninth word has different child inputs and no child gap equal. Neither the graph nor a forced-colour extension is inferred solely from the geometry.

## Positive feedback with four shared labels

Make a second copy of the transfer and in each direction put its input pair on gap (12,1) of the other copy. Orient it so that both pages contain the same seam edge in the two copies: page 0 shares (12,17), page 1 shares (1,18). On each page the other two shared labels are each isolated in one copy. Removing those isolated occurrences leaves an edge sum, so the actual union is planar on both pages. The complete literal **34/180 [89+91]** graph, with the two shared edges counted once, is K8-free.

Let (a,b) mean the respective input pairs agree; let (r,s) mean that at least one **other** old gap in the respective unit agrees. The reciprocal identifications exchange the two distinguished gap bits with the opposite input bits. Thus
[
aRightarrow (blor r), qquad bRightarrow(alor s).
]
The 12 bit words satisfying these two implications all have a saved proper nine-colouring; the other four are excluded by the old donor argument. The hub remains a control. In particular **0000** survives (all guards distinct within their pairs), and **1100** survives (the two copies use only the reciprocal equalities). This is not closure of the lower-bound question. It shows true bidirectional geometry without single-page exterior returns for the individual hard-gap mount, and makes the self-supporting active and dormant states explicit targets for stronger crossed interfaces.

Run `python replay-positive-transfer.py` from this packet. It checks the source donor obstruction, all labelled edge maps, the rotations, clique bounds and all saved words. No SAT claim is used for the 12-word completeness.
