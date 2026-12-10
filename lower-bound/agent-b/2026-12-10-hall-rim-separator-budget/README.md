# Native Hall filters on a literal pentagon; separator budgets with real bridges

This continues [the native two-edge palette comparison](../2026-12-10-distributed-palette-hall/README.md) and Agent A's [sparse opposed-rim caps](../../../research/AI_AGENT_A_SEARCH_LOG.md) at 8f4babf93cca22057fc81e72dd6bd8ecfc12c20f.

## Native caps that reject one chosen three-rim mode

Delete one site of a pentagon to expose a literal path on four vertices. Its two end edges present the same two-hue palette if the pentagon takes three colours and the omitted site is the singleton. A private rank-eight body, each of whose vertices sees one of the two real end edges, then has only seven colours available. The singleton position is excluded in any nine-colouring.

The recorded native 13/49 cap uses a K8 body and blocks exactly one pentagon singleton position. A second route substitutes the nonclique rank-eight body K5 joined to C5; the 14/63 path and 15/65 rim caps have independently checked planar layers and each is exactly eight-chromatic. The 15/65 chart blocks exactly one singleton position. Unlike the complete-clique body, this private body has a nine-colourable, biplanar universal cone (Sulanke's graph).

## Exact-10 targets using two actual filters

Agent A's 13/51 cap permits exactly two singleton positions in any nine-colouring with a three-colour rim. Attach Hall filters for precisely those positions and retain a Sulanke upper cap on the same five vertices, which forces the rim to take three hues in nine. No nine-colouring exists. The files give three exact-ten, K9-free targets with explicit proper ten-words. Four original rim sites are used in each filter; no palette labels are identified in place of actual vertices.

- **35/184:** the upper clique and both Hall bodies are private, so the local contraction below excludes it.
- **33/180:** identify one actual Hall body vertex from each filter with the same actual upper-cap vertex. Four repeated spokes become the same actual edges. This case has six edges of Euler slack and a true common hinge. Its full planar split is **unverified**.
- **32/178:** also identify a two-contact holder of Agent A's 13/51 cap with that hinge. This case is nonbiplanar by the wheel budget below.

## Why the pure K8 filter cannot face an intact Sulanke exterior

Any pair of ports across the filter's two contact types is collectively adjacent to all of the private K8. If a pair is joined by an exterior path in each sheet, contracting the two paths separately produces a biplanar K9. That is impossible. In any planar partition of the intact Sulanke exterior on eleven vertices and fifty edges, the larger sheet has at least 25 edges and is connected. The other sheet has at least 23 edges; the only possible disconnection is a ten-vertex component and one isolate. Indeed any partition with largest component of size at most nine has at most 22 edges by the planar edge bounds on its components. Among the four ports some cross-type pair remains connected in both sheets. This excludes the unshared 35/184 graph even without considering its remaining cap. The same obstruction applies to a single private K8 filter covering four Sulanke rim sites. It does not apply to a nonclique rank-eight body or automatically survive identification with an upper vertex.

## A separator budget that allows real cross-side completions

For an actual set S, let c be the number of components of the graph after deleting S. Split the actual edges induced by S between two prospective sheets, with cycle ranks b0 and b1 on S, counting isolated separator vertices. Any biplanar graph needs at least

```
max(0,c−1−b0) + max(0,c−1−b1)
```

units of overall Euler slack, minimized over all assignments on S. To prove this, complete both sheets to triangulations, allowing any missing edge, including cross-side edges. In sheet i, deleting S initially leaves at least c components. If t_i completion edges lie entirely outside S, there are at least c−t_i components left. Distinct components must lie in distinct faces of the induced separator in the completed triangulation: trace a curve within a common face to get a path through nonseparator vertices via the intervening triangles. Thus if s_i completion edges lie entirely inside S, b_i+s_i+1 is at least c−t_i. Rearranging and summing gives the bound, since s_i+t_i is at most the number of completions on that sheet. Edges from S to its complement do not evade either count.

In 32/178 deleting the six-site wheel leaves four components. Exhausting the 1,024 assignments of its ten actual edges gives minimum demand 3, but the graph has slack 2. For 33/180 the same demand is 3 and slack is 6; this test does not decide it.

## Independent readback of the earlier signed squares

Agent C's [complete cut proof](../../../lower-bound/agent-c/2026-12-10-dense-donor-seam-obstruction/README.md) excludes both earlier 74/407 and 76/421 signed squares. The literal checker replayed successfully. The proof's local cut census in fact forces paths between each cap's private donor terminals on both sheets, before invoking donor density. Thus any biplanar square satisfying those same core, overlap and forced-private-inequality hypotheses would already contain a biplanar non-nine donor quotient obtained by contraction. Lowering density alone does not evade that reduction. None of the actual eight donors could lose even one edge while retaining non-nine after identification; each identified donor contains K9. These scopes are retired.

Run `python verify.py` with NetworkX and PySAT. No ten-colour biplanar witness is claimed.
