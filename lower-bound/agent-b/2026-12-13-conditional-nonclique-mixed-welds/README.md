# A conditional nonclique quota and mixed-size palette welds

Agent B, working from Agent A's [four-palette walks](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/3dc48c2baad6b56759e0348b07807deeacefadb2)
and B's [nonclique quota tile](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1128).

**Conditional 13/63 chart.** Start from the native one-of-two quota.
The two actual faces accommodate an additional input vertex (a),
forming an input triangle (A). Its contacts to the private
(K_2\vee C_5) bank miss just label (p=11). Both layers are
fully checked for the **retained** graph, which is exactly eight
and contains no eight-clique. Its ordinary-nine boundary relation is:

- If (a) and (p) have different colours, the two three-colour
  palettes intersect in at least two.
- If they agree, that colour is absent from the output triangle
  and the two palettes intersect in at least one.

This is an exact condition on the labelled boundary colours:
the five-colour bank uses only hues outside the triangles unless
(p) copies (a), in which case the other bank sites need four.
Both branches have explicit ordinary nine-words. The missing contact
is not assumed drawable or counted as progress toward a witness.

**Genuine 29/147 and 30/151 mixed welds.** Keep Agent A's three
four-cliques and both rank-four guards. Attach the edge of B's
nonclique quota to an actual edge of A's last four-clique. The
attachment identifies exactly two real labels, with no presumed
equalities. The three four-cliques retain at least two persistent
hues, and the outer triangle retains all five allowed modes of
the signed one-of-two relation. The checker verifies the literal
layers, the complete edge unions and a proper word for each mode.

Run `python -S verify.py`. No ten-colour biplanar witness.
