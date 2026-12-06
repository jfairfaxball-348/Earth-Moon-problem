# Six-port boundary on the order-33 root

For the order-33 root from the
[complete five-port check](../2026-12-06-five-port-k9free-closure/README.md),
choose six vertices, add arbitrary contacts only among those
vertices, then take any subgraph. For **1,107,405 of the 1,107,568
port sets**, every resulting biplanar graph is nine-colourable.
The remaining **163 sets are not certified here**.

* Literal rainbow nine-colour palettes cover 1,107,383 port sets.
  For any such set the palette remains proper after adding every
  edge of its port clique.
* For 22 more sets, the full six-port augmentation has no K9-free
  non-nine-colourable subgraph. Twenty are verified by literal
  clique and palette certificates; two are literal isomorphisms.
* Each of the 163 unresolved sets contains at least one of the
  six previously identified exceptional five-sets. Their two
  groups of original labels are `{11,12,13}` and `{19,20,21}`;
  each exceptional five-set omits one label from the union.

The independent `python verify.py` replay uses only the standard
library. It checks actual palettes and all subsets, and proves the
augmented-subgraph certificates by branching on the certified
literal K9s. A partially edited graph containing K9 cannot be
biplanar. No claim is made about the 163 remaining port sets, edits
with wider support, or other roots.
