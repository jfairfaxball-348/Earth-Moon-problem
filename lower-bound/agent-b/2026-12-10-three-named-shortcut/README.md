# Three distinct names through a single real comparison edge

This checkpoint pairs a two new **native 14/64 and 14/65 three-name sources** with [Agent A's split-vertex path-parity receiver](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/46c21543b0801d38ae669c7f51e810b58d7d5987). The source and receiver have independently drawable layers. Their direct 23/122 composition is exact ten, but a short disconnected-density proof shows it is **not** biplanar. The sources remain useful as a separate native palette relation.

## Native source

Keep the actual edges 01 and the triangle on 2,3,4. Private J is the join of K4 and C5. Both 2 and 4 see every site of J. Use two roles:

- Every private site outside B sees 3.
- Every site in B sees both 0 and 1 instead.

For the 14/64 control, B consists of one clique site and one pentagon site. The old core after removing 0 and 1 is isomorphic to Agent A's 12/59 one-tip selector: its complement is a C5 with a two-edge tail, plus five isolated vertices. The pair B is an actual edge, so the new vertices 0 and 1 and their five new edges can also be introduced by gluing a planar K4 to that edge, on its owning page. A second native drawing uses one clique site and two pentagon sites in B, giving 14/65 with the same three-name guarantee.

The body J needs seven colours. If 3 shares colour with 0 or 1, then every private site avoids the same three distinct colours: the hues of triangle 2,3,4. This is impossible in nine. Thus sites **0,1,3 have three distinct colours although only 01 is a literal edge**. The two universal anchors 2 and 4 adjacent to J already require nine together with J, and the stored proper nine-word proves exact nine.

## Agent A's three-port veto

The low port of the original 13/60 receiver has two spokes, one to each middle site of the private path. They never enter the proof of the forbidden boundary modes. Deleting both spokes and the isolated low port leaves a native **12/58** module on actual ports 0,1,3. Its private body is K5 joined to P4; all nine sites see 1 and 3, and the K5 and both path ends also see 0.

If 0,1,3 are all distinct, the private body has precisely seven available names after excluding 1 and 3. The clique uses five of them but cannot use 0. The two path endpoints must therefore use the other remaining name, not 0. Both middle sites would have to use 0, though they are adjacent. Conversely, if the three inputs use at most two names, any seven-colouring of the private body from the other names extends. This is exactly the 11/15 projected spectrum of Agent A's original receiver, with no dependence on the low port.

This receiver cannot be given both actual edges 01 and 03: the 12/60 graph then has complement a C5 disjoint from an edge, plus five isolated vertices. Equivalently it is (K7 minus one edge) joined to C5. A K6 of those seven vertices, the outside endpoint of the missing edge, and the pentagon form the standard pentagon-star obstruction: two among three same-page spokes give a diagonal between nonadjacent pentagon sites, completing K9 with their common pentagon neighbour and the K6. This screens the literal-square parity mounts, not Agent A's original path-shaped candidate, where 03 is absent.

## Exact-ten composition and the geometric exit

The native source and veto intersect on just the three labels 0,1,3, so their nine-colour conditions conflict. A stored ten-word checks the chromatic upper bound on the 23/122 union.

For biplanarity, the veto contains a private K7 completely adjacent to its two common ports 1 and 3. Any monochromatic path between 1 and 3 using only the source would then complete K9 by contraction. In particular, restrict each page to the set V(J) plus {1,2,3,4}; these two vertices must be disconnected. This restriction has 13 vertices, so each page has at most 30 edges. Yet the restricted union has 61 edges: 31 in J, 18 common spokes to 2,4, three triangle edges, and nine spokes that go to 1 or 3. This closes the whole K4-plus-pentagon architecture regardless of B, not just a fixed drawing or the 14-vertex source above.

For a replacement seven-chromatic J on h private sites, the same necessary condition is `e(J) <= 3h+3`. A 7-Ore body on 13 sites has 41 edges and passes this condition. It is important to vary the actual shape, not just the old roles. In that Ore case the restricted layer sizes must be 41+42, with one isolated vertex on each page. One isolate is 1 and the other is 3, so their support spokes must go to opposite pages. A support B must hit every private K6 **at least twice**. Zero hits give a K9 with triangle 2,3,4. Exactly one hit gives K9 minus the edge from 3 to that site, with 3 isolated on its second page. Adding the missing edge as a bridge on that page would give a biplanar K9. A 7-Ore body therefore needs at least four support sites across its two sides. Two left sites (one a split endpoint) and two right sites adjacent to that endpoint give a connected real aperture candidate rather than two detached pairs.

Run `python verify.py` to check the labelled native pages, projected obstructions and the ten-word with the Python standard library. No improvement to the lower bound is claimed.

The viable size here is not an arbitrary search cutoff. Restrict J to a seven-critical subgraph and keep the induced role assignment. The disconnected-page count still applies. Since its two common anchors are adjacent, J cannot contain K7. [Gallai's exact minima](https://kostochk.web.illinois.edu/docs/2016/cca14-y.pdf#page=2) rule out orders 9–12, and the order-8 critical case does not exist. The [Kostochka–Yancey bound](https://arxiv.org/pdf/1408.0846#page=3) first gives h≤16. For a non-Ore graph their stronger Theorem 6 gives `e(J) >= (40h−16)/12`, which is strictly above `3h+3` when h≥14. A 7-Ore graph has order 1 modulo 6, ruling out 14–16 as well. Thus the only critical-body sizes left for this design are **13 sites and either 41 (Ore) or 42 edges**. At 42 edges both restricted pages are extremal. A four-site support must bound a quadrilateral after deleting port 1. The explicit 42-edge body in their Construction 60 (take k=7 and t=2) has a real K4 spanning the two private six-cliques: choose that K4 as a second concrete candidate support, without assuming this construction exhausts the edge count.
