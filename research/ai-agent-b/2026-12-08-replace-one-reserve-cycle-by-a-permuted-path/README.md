# Replace one reserve cycle by a permuted path

Here is an alternative to two identical odd cycles of reserve choices. Every selector is a (K_{10}) with just (b x_i) and (c y_i) absent, so in any nine-colouring either (x_i) uses the hue of (b) or (y_i) uses the hue of (c). Put the (x_i) on an odd cycle and the (y_i) on a path through the same group indices in a different order. The set of groups choosing the first reserve must be **independent on the cycle** and **cover every edge of the path**. On (2k+1) groups, it has size at most (k), while the path’s unique size-(k) vertex cover consists of its even positions. Order the path so two of those positions are consecutive on the cycle. No nine-colouring is possible.

## Share a real private donor vertex as well

If two such dense selectors have no shared labels except (b,c) and their (x)-outputs are linked, there is an immediate obstruction. Keep their two private cliques of sizes eight and seven, dropping the second selector’s (y)-label. Keep the pole edge, the linked (x)-pair, all edges from (b) except to that pair, and attach (c) to just the seven-clique. This literal 17/71 subgraph has independence number two, so [Paper 32, Theorem 2](https://rstation.ai/problems/earth_moon/papers/32) excludes its biplanarity. Swap the poles for a (y)-link. This also closes the [earlier complete 26/133 and 42/221 targets](../2026-12-08-bring-both-reserves-into-the-selector-frames/README.md), not their proper-nine partial drawings or the different signed selector.

To avoid that specific obstruction, all selectors in the new family share **one actual private donor label as well as both reserve poles**. This preserves each local selector, retains the different-path colour proof, and gives exact ten-colour targets **38/212** and **52/296** with supplied proper ten-words. All induced Euler bounds pass on both; bounded tests found none of the checked pentagon or sparse-17 obstructions. A complete two-page split is still unverified.

The three-pole overlap suggests a native routing plan: keep one pole quiet on each page and use the other two as the accessible anchors. Then route the odd cycle on the page without its active pole edge, and the permuted path on the other. The [native two-pole ring](../2026-12-08-share-a-private-donor-pole-through-the-entire-ring/README.md) gives a verified geometry precedent, not a splitting claim for these selectors.

Run `python check.py` to replay both exact-ten colour bounds and the literal obstructions to the earlier variants.
