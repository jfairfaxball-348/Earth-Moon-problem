# Native alternative selectors, and the size of their actual colour proofs

Seven labelled ordinary-nine selectors came from verified native drawings. In each, the reference matches exactly one site of a real three-site triangle; each choice has an explicit nine-word. They include the 13/62 and 16/80 alternate compact sources and the larger 23/121, 26/139 and 29/155 sources. The check uses the actual two sheets and gives small actual old subgraphs that already enforce the positive three-way condition. Those subgraphs were found by exact support deletion, with the tip triangle kept, and are checked by standalone clique-pinned colour enumeration after adding their three comparisons. They are not hypothesized nonedges drawn as planar. Their native version is the original subgraph with the comparisons absent.

## Design lesson for the exact-ten palette coupling

If two selectors share a reference and the two tip palettes are forced disjoint by cross contacts, their union cannot use nine colours. Measure slack on the **actual retained proof supports** (G_1,G_2), not on the full, larger sheets. Write (s_i=6n_i-12-m_i), let the proof supports share (t) actual sites and (delta) actual edges, and suppose there are (k) distinct cross edges not already in those proofs. The induced union of these edge sets (a subgraph, whether or not induced by all its vertices) has slack (s_1+s_2+12-6t+delta-k). An excessive edge count in this literal subgraph already forbids biplanarity.

All **28** recorded shared-support shells of sizes 50/284 and 53/302 contain such excessive subgraphs, even though the large shells pass their own edge bounds. In the audited cases the small contradictory footprints are **35/202** or **27/157**. The exact labels are reproduced by the supplied maps and retained proof edges; no timeout is used. This explains why investing in those particular large shells does not improve the chance of a witness.

A constructive use is to keep a genuinely different, geometrically slack colour proof, supply the bridge pressure by fewer real contacts, or make the true overlap carry some of the proof instead of merely extending its surroundings. These results do not rule out paired selectors built on a different proof or with different cross requirements.

Run `python -S replay.py`. The packed input is gzip/base64 and all certificate checks use only the Python standard library. No lower-bound change is claimed.
