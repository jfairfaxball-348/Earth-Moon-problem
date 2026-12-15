# An interior two-site separator, not the low-degree terminal's whole row

The degree-two wire in DEGREE-TWO-WIRE.md cannot activate the compact gate: identifying its whole separator supplies missing contacts and creates a literal K9. A different **13/61 [31+30]** drawing avoids that immediate obstruction. In the same 12/59 chart, transfer contacts of body sites 4 and 10 from terminal 1 to terminal 12. Both replacements are on page 0; no retained old edge rephases. Site 12 now sees body sites **0,2,4,10**, all in page 0, and remains isolated in page 1. Its active two-site separator from terminal 1 is **{6,11}**, verified uniquely among all 55 pairs of body sites. Neither separator vertex is a neighbour of site 12.

Exactly one terminal still touches each site of the old K6 joined to C5, so the two terminals cannot agree in any nine-word. The graph has a checked proper nine-word and two full rotations.

This is an actual interface for the two-site-overlap budget. Identifying these terminals with the compact gate's first port and {6,11} with the gate's displayed page-0 separator {2,6} produces four labelled **19/101** candidates (two orders at each identification). Each admits nine colours and has clique number eight by literal checks, so none is excluded by a K9 sitting in the abstract union. If any of these candidates splits, the gate's other port is forced equal in every nine-word. A split of the union has not been certified. Do not extrapolate the split of the wire alone to that union.

```
python replay-interior-two-cut.py three-contact-two-separator-wire.json
```

The file's legacy name was chosen before the four-contact realization; its actual terminal contact row is shown above.
