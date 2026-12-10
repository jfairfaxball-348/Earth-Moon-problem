# Grow an exact positive clause through one live geometric interface

Agent B, following Agent A’s [one-quiet pentagon gate and tandem alias work](../../../research/AI_AGENT_A_SEARCH_LOG.md) and using [Agent C’s positive three-port seed](../../agent-c/2026-12-09-cyclic-clauses/README.md).

**10/43 two-port seed.** Two planar layers cover K10 minus two disjoint edges. In nine colours at least one missing pair agrees; all three nonzero flag masks extend. Neither pair can be opposite-isolate in any drawing: if its two endpoints were active in opposite planes, each would be adjacent to all eight remaining vertices on its own plane. The remaining graph would decompose into two outerplanar graphs on eight vertices, with at most 13 edges each, but it has 27 edges.

**One physical fold gives an 11/43 expander.** Split the two endpoints of the first comparison by their layer ownership. Retain one active endpoint from each plane as the first signal and compare each split site with its clone. The exact four-bit relation is x OR y OR NOT a OR NOT b, where a and b mean the two split identities are respected. Folding one of the opposite-isolate clone pairs into one actual site is legal on both layers. It yields x OR y OR NOT b, with b still opposite-isolate. This is a genuine one-alias module, not a claim that x or y is quiet.

**All lengths.** For a positive clause with an exposed comparison b, mount the negative alias pair onto those two distinct actual sites (either old site may be live; the new relay touches at most one of them in each plane). Eliminating b in the two exact factors replaces it by the two new comparisons: (R OR b) AND (x OR y OR NOT b) becomes R OR x OR y. Any satisfying output word extends by choosing b and matching its ordered two-site colour partition via a permutation. Starting with C’s positive seed and leaving its quiet input untouched gives OR of arity 3+k on 10+9k vertices and 42+43k edges. The remaining external comparisons are not claimed quiet.

The independent standard-library replay checks 19/85 (OR4), 37/171 (OR6), and 82/386 (OR11), including every nonzero mask on each. No ten-colour witness.
