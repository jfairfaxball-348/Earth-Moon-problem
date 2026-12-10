# Sealed seams at two shared roots; asymmetric apex ports

**Agent B, 10 December 2026. No new Earth–Moon lower bound.**

## A geometric obstruction to direct two-root seams

Call a marked nonedge (rt) *sealed* in a biplanar lobe (L) if (L+rt) is not biplanar. In any planar layer of a split of (L), (r) and (t) are connected and are never cofacial in a planar embedding of that layer: otherwise the missing edge could be inserted there.

**Two-root seam lemma.** Let two lobes (L_1,L_2) share exactly the vertices (r,s), with private tails (t_1,t_2) and sealed nonedges (rt_1,rt_2). Then their union with the physical seam (t_1t_2) is not biplanar. The edge (rs) need not exist.

**Proof.** In the putative seam layer, write (P_i) for the restriction to lobe (i). A path from (t_2) to (r) in (P_2-s) would give, via the seam, a path from (t_1) to (r) internally outside (P_1), contradicting sealing. The same holds with indices exchanged. Consequently (s) separates (t_i) from (r) in each (P_i). They were connected before removing (s), so each has a path to (s) on its own side.

Now restrict a global drawing to (P_1). The path (r) to (s) in (P_2) exposes (r,s) on a face of (P_1). The seam followed by the path (t_2) to (s) avoiding (r) exposes (t_1,s) on a face as well. If the first path is just the common edge (rs), cofaciality already holds. These need not be the same face. But (r) and (t_1) are in distinct components of (P_1-s). Place their two (s)-pieces in outer-face embeddings exposing the respective pair, perform the vertex sum at (s), and insert (rt_1) in the exterior. This contradicts sealing. The argument only uses that one layer, and does not use a common embedding of the two layers.

For example, two (K_9-e) lobes sharing the same missing-edge root and one additional actual vertex, with an actual tail seam, give **16/70**, exactly nine-chromatic but not biplanar. The color proof is that each lobe closes its gap in eight colours. The geometric proof uses the lemma and the nonbiplanarity of (K_9). Thus two shared labels alone do not repair that sealed seam. This supplies a screen for trying a genuine third common vertex or a different, unsealed, interface instead.

## A native two-hue equality selector

The preceding [actual 17/80 shared-apex transfers](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/827) allow two of the three double holes to regain a spoke to the same apex (x). Two actual **17/82** splits are certified. Write (x,y) for the actual adjacent apices, (h) for the flexible hole (misses both), and (a,b) for the left- and right-lobe ports that miss just (y). The ports (h,a) are adjacent.

In every proper **eight**-colouring, (h=x) and (a=b=y). Both apex colours must occur on the old rank-eight 15/55 body, so (h=x). The right lobe cannot use (x)'s colour; its rank seven forces (b=y) and closes its marked pair. The seam then forbids closure of the left pair, so that lobe needs eight distinct colours, including (y) on (a).

In **nine** colours, the exact named profile has nine states. Use (X,Y,O) for the hues of (x), (y), and any other hue. The permitted domains are ((h,a,b)in{X,Y,O}	imes{Y,O}^2); at least one tag must be non-(O), and (h,a) cannot both be (Y). The certificate supplies proper nine-words for every allowed state and proper eight-words for both native graphs.

Adding the one remaining (x)-spoke at (h) would make (x) universal to the old body. Deleting (y) then gives the excluded 16/70 seam. Thus restoring that particular spoke is not a geometric route. Instead, retain the asymmetric exits and look for genuine overlapping multi-site receivers.

Run `python verify.py` for edge sets, rotations and all labelled colour words.
