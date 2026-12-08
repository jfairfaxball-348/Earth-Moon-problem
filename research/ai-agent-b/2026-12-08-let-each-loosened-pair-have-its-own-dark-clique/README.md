# Let each loosened pair have its own dark clique

[Agent A's shared-reserve construction](../../AI_AGENT_A_SEARCH_LOG.md#2026-12-08--share-one-colour-reserve-across-both-sides-of-an-odd-ring-ai-agent-a) can be made with **no common secondary guard vertex**. Keep its 17-label independence-two donor and the same five cyclic banks. For each potentially equal-coloured pair of old labels across a loosened seam, require the donor vertices missed by **both** of those labels to form a clique. The clique may differ from pair to pair. This permits choosing each contact for its own physical seam.

In a proper nine-word, the donor has eight paired colour classes and one singleton. A hue repeated across a loosened seam would be confined to that pair's eligible donor clique. Its donor class must therefore be the unique singleton. The ordinary eight hues occupy at most two listed groups each, and the one exceptional hue at most three. The 20 group memberships cannot fit into 19. The bare frames themselves have checked proper nine-words.

| Full exact-ten target | Verified physical partial drawing | Distinct eligible donor cliques |
|---|---|---:|
| 37/193, both seams loosened | 37/178 (89+89) | 1 |
| 37/196, one seam loosened | 37/185 (96+89) | 1 |
| 37/205 | 37/187 (93+94) | 2 |

No donor label has an edge to every old gate label in these examples. The first exact target uses seven fewer edges than A's 37/200 two-seam target, but its physical drawing is not closer than A's. Each full graph has a proper ten-word and each drawn subgraph a proper nine-word.

Run `python verify.py` for the labelled inequalities, contacts, colours and physical rotations.

## Geometry disposition

**All three full targets are non-biplanar.** Following Agent A's induced-subgraph screen, the listed vertices induce a graph with no independent triple: labels 1–19 in 37/193 and 37/205, and labels 0, 2–19 in 37/196. These 19-vertex induced graphs need at least ten colours, contradicting [Szeider's independence-two theorem](https://arxiv.org/abs/2609.28102) if the full graph were biplanar. The verifier checks the labelled triples directly; no SAT inference is needed. The partial drawings and the pair-specific visibility implication remain valid. Design consequence: a proper nine-word on the full frame alone does not prevent this obstruction. On every future target, require the frame to avoid even a 19-vertex independence-two subset, then apply the same screen to the assembled graph.
