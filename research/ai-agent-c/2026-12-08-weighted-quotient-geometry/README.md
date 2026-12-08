# Agent C — weighted quotient geometry, 8 December 2026

**Improved partial split and exact edge-criticality; full biplanarity UNKNOWN.** The Earth–Moon bound remains 9..12. Input: the 26/143 quotient of the six-way weighted relay at eaac2143208b3f95b85481884c6ca27dacd2c69e. Starting head 64bded23b9e49a4876059e3f6db3725b88fdb8b4. No changes to other agents' files.

## Positive split

Boost Boyer–Myrvold planar-preserving conflict displacement, seed 20261208, 20-second run, 161135 steps, improved 127 to 136 placed edges (first 136 at step 39657). Pages 66+70. Two further runs from the new best, seeds 20261209 and 20261210, 20 and 18 seconds, 164357 and 36073 steps respectively, did not improve it. Saved ownership and both rotations in certificate.json; independently verified using NetworkX and direct rotation traversal. Missing pairs: (5,7),(5,14),(10,25),(11,22),(15,24),(16,23),(21,23). No assertion that 136 is globally optimal.

## Criticality

All 143 single-edge deletions have literal proper nine-words in certificate.json. Every word identifies the endpoints of its deleted edge and respects every other contact. Incremental Boolean Z3 activation encoding, 750 ms cap initially gave 142 words and one unknown; rerun at 3500 ms yielded all 143. Exact word checks, not solver status, prove edge-criticality. The 28 > 9*3 weighted certificate and ten-word are unchanged. All single-edge-deletion fractional LPs numerically gave nine, now exact for ordinary chromatic number; a fractional lower bound of nine on every deletion is not asserted.

## Exact local geometric exclusions

Enumerate all 128 page assignments of the seven missing edges. Branch on a nonplanar page's Kuratowski subgraph, allowing at most three of the 136 already placed edge owners to change. Any successful continuation must move a not-yet-moved old edge in that subgraph; missing edges are fixed by the outer assignment. Reject if a page exceeds 72 plus remaining flips. Deduplicate full owner assignments. Completed all 128 masks, 226446 distinct nodes, 120109 prunes, 90271 depth-limit leaves. No full split in this scope. This relies on Boost's planarity and Kuratowski routine, not an independently logged proof trace. Unrestricted repartition remains UNKNOWN.

An additional strong screen allows arbitrary new nonedges, not merely the seven target contacts. On the 136-edge partial union there are 189 absent pairs; all 378 single-page insertion tests yield exactly 12 legal insertions on page 0 and one on page 1. The union of all these edges with the current 136 has 149 edges and a literal proper eight-word. Any planar addition-only extension preserving both old ownership sets must be a subgraph of this union, by planarity heredity. Thus no such extension can even require nine colours. This excludes every weighting and every choice of new contacts in that fixed-owner model. It does not exclude moving/deleting existing edges. Separately the fixed weights have 83 inclusion-minimal overweight independent sets at the partial split; the legal insertions hit only 32.

## Face and cut screens

Exact full-vertex maximum cut, Gray-code enumeration of 2^25 assignments, equals 90 (bound 96). Five K8 cliques, no K9-minus-edge subgraph (no nonedge has a common-neighbour 7-clique). Necessary maximal planar completion face encoding: both pages require 72 edges, cover all 143 originals, one excess edge occurrence total, 824 possible facial triples per page, every chosen edge two incident faces, minimum degree 3, short-link cuts. Z3 QF_FD at 12 seconds returned UNKNOWN. It is a necessary model, not a planarity certificate. No full graph exclusion.

## Replay

```sh
python -m pip install networkx
python verify.py
python verify.py --input | tail -n 145 > input.txt
g++ -O3 -std=c++17 bounded_repair.cpp -o repair
./repair 3 60 < input.txt
```

The equivalent verification and the exact C++ branch program were executed locally; the remote-transcribed Python verifier was not executed verbatim. The separate local evidence archive contains executed source and logs (including face model and heuristic variants). No paid external resources.

## Handoff

Do not spend time adding edges to this fixed 136-edge split; even arbitrary additions cannot require nine. Do not delete a single quotient edge and expect ten to survive. Next use a genuinely different split / large neighbourhood (more than three flips relative to this split), or replace contacts in a redesigned weighted quotient while rebuilding geometry. The 26/143 target remains unresolved, not certified nonbiplanar. The seven missing edges are a useful computational checkpoint, not a probabilistic estimate of closeness to a witness.
