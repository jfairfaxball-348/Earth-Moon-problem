> Follow-up: this specific 385/2295 original-label graph is [proved nonbiplanar](../2026-12-07-cross-A-sparse-banks-and-close-one-fill-shape/README.md#tight-385-label-control-corrected-geometry-status). Its physical nine-coloured drawing remains valid.

# Use mixed donor orders with actual cross-bank trees

Build a genuinely different 385-label target from two 65-label and three 85-label donors, instead of copying one row five times. The old literal 425-label frame is stripped of four optional edges. The two donor types were already certified to require nine colours; here they are remounted with their real left probes, reserves and common roles on one frame. The 2287-edge mixed nominal target has eleven units of combined Euler slack. Eight new real cross-donor edges yield a **385/2295 exact-ten target** with three units of slack. The exact labelled induced-density screen returned `NO_DENSITY_VIOLATION 5282`. This is a necessary check, not a split.

The physical **445-label** drawing has **1145 + 1150** planar edges and a literal proper nine-word. On each layer four actual edges between private vertices form a spanning tree on the same five banks. All eight have unduplicated endpoints. Every drawn edge projects to exactly one target edge. This proves real cross-bank connectivity on both layers, **not** that the 385 labels already have a planar split. A different 405-label mixed attempt incurred an induced density failure; its page lift is not comparable evidence. Keep the checked mixed 385 drawing and preserve its eight cross edges while testing the remaining port identifications.

### Colour proof on the original labels

The two frame cliques of orders five and eight share at least four colours in any nine-word. At most one of those colours is the colour of the borrowed right vertex. For each of the remaining at least three colours, the matched left and right vertices must be a frame nonedge; the same right vertex is adjacent to that row's reserve. The donor in that row needs all nine colours, and its probe sees all donor vertices except the borrow, reserve and two shared outputs. The borrow and reserve cannot supply the matched colour, so the probe's colour must occur on an output. Two actual output labels cannot supply three distinct colours. All eight cross edges preserve the supplied ten-word.

Run `python check.py` with NetworkX. The certificate checks both physical rotations, nine and ten words, every original row and cross edge, and the exact edge bijection.
