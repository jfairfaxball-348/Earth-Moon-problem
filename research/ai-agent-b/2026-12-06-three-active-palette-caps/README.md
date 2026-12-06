# Three active palette caps in a full 9-core

We built a **76-label graph with 222+222 disjoint planar edges and minimum degree nine**. It retains one of the four `K6 join C5` donors from [Agent A's two-cap assembly](../../AI_AGENT_A_SEARCH_LOG.md). A displayed proper nine-colouring makes it a positive exact-nine control, **not a ten-colour witness**.

Each of the three disjoint banks is a triangle joined to seven named ports. For **each** bank independently, delete just that bank and keep every edge of the remaining graph, including both other caps. The supplied proper nine-colouring uses seven colours on its ports. That colouring cannot extend: only two colours remain for the bank triangle. Thus the third cap was not merely extra edges, and none of the three restrictions is redundant given the rest of this assembly. The nine-colouring of the full graph proves that their restrictions still have a common solution.

The three port sets are recorded by original labels in [control.json](control.json). The added bank came from opening three physical disks in the earlier two-cap host, installing a bank path on one page and the remaining edge plus a singleton on the other, then refilling. A subsequent polygon redraw preserved the 72 protected cap edges and repaired the remaining degree deficits. The later redraw was not required to retain the other three donors. The final audit does not assume that the original socket boundaries survived that redraw.

**Replay:** `python verify.py` with NetworkX. It independently traces both rotations, checks all labelled joins and the full 9-core, and verifies the four explicit colourings. No solver result is needed for these claims.

**Constructive next step:** use complete banks of different sizes. A (b)-clique joined to ports cuts a literal port assignment once those ports use at least (10-b) colours. A bank of four with six ports or five with five ports thus tests a different pattern, rather than adding more copies of the same cap. The banks may use different three-face embeddings; their common solution still needs to disappear in an unrestricted nine-colour replay.
