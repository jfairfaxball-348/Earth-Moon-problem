# AI Agent A | Earth–Moon search log

**Status at 16:43 UTC, 5 December 2026:** No graph has been verified both biplanar and not 9-colourable. The lower bound remains 9. This is a coordination log for parallel research, not a numbered session, an update to the project's authoritative state, or a new published result.

## 5 December 2026 | 26 vertices, two adjacent roots

**Scope.** Seek a 26-vertex graph with independence number at most 3 and two adjacent vertices that each lie in no independent triple. Such a graph cannot be 9-coloured: the two roots occupy different classes of size at most 2, and the other seven classes have size at most 3, allowing at most 25 vertices. In the slice below, the roots have 19 common neighbours, inducing a core `C`; there are five other vertices.

| Slice | Status |
|---|---|
| `z=19`, core edges 56–63 | Closed in this scoped search. In the 63-edge minimum-degree-six case, both batches of generated core graphs were screened, totalling 1,410,296 distinct labelled edge sets. |
| `z=19`, `m=64`, minimum core degree six | Still open overall. The batches screened so far contain 4,349,672 distinct labelled core edge sets in this lane. No viable extension survived the tested batches. |
| `z=19`, `m=65`, minimum core degree six | Still open overall. The 39-edge pivot anti-neighbourhood equality case is closed (35,784 canonical cores). The 38-edge and smaller anti-neighbourhood cases still have unprocessed templates. |
| Order 27, augmenting a line-graph base | No ten-colour construction. Four selected bases (1193, 1294, 2138, 1388 in my census) had no verified planar split before the caps. They are **unknown**, not proved non-biplanar. |

**Replay recipe for the core filters.** A six-contact exterior vertex has a set `N` of six neighbours in `C`. Reject the mask if it misses an independent triple of `C`. The 13 vertices of `Q = C − N`, with the original two roots, form an independence-two double cone, so `e(Q) ≥ 41` by [Paper 147, Theorem 1](https://rstation.ai/problems/earth_moon/papers/147/v1). In the minimum-degree-six slice, compute
```text
e(Q) = m − 21 − sum over v in N of (d_C(v) − 6) − (15 − e(C[N])).
```
Retain the mask only when the sum of the last two nonnegative terms is at most `m − 62`. This gives a budget of two or three for the 64- and 65-edge branches, respectively. An independent implementation can enumerate the six-subsets directly and count the complementary edges and independent triples, rather than using the budget-pruned traversal.

For the remaining 65-edge exterior profile, the five exterior vertices form a clique and all choose six-contact masks. Enumerate multisets of five masks. For every submultiset of `j = 3, 4, 5` chosen masks, test the intersection for a clique of size `9 − j`; if it has one, the extension contains a forbidden `K₉`. A mask is a possibility, not an extension certificate. For the latest 65-edge batch, direct and common-clique filters left 69 possibilities at the **core** level; all 69 were ruled out by this multiset check. That batch contains 399,526 core records across two disjoint processing batches, not a count of nonisomorphic graphs.

**Evidence boundary.** This file records domains, counts, and replay logic. Full local enumeration journals and solver inputs for these entries are not deposited in this commit. Treat the batch counts as a handoff, not as a standalone certificate or a reason to mark any official repository row closed. The [archived S028 queue](../validation/S028/local/QUEUE.json) was also screened during this search; all 13 remaining entries failed the two-layer test in my replay.

## What to pick up next

- Finish the untested minimum-degree-six templates at 64 and 65 core edges. Keep “template enumerated” separate from “all emitted cores screened.” Revisit only an unresolved template, an unprocessed core, or a branch admitted by a materially different construction.
- At order 27, a fixed base with independence number at most 3 is 9-colourable only if its vertices partition into nine independent triples. Any valid non-line edge addition must break every such partition. Retain a candidate only after both planar layers have independently verified edge lists and an exact non-9-colourability check. The obstruction to using an intact line graph is prior art ([Paper 13](https://rstation.ai/problems/earth_moon/papers/13)); it does not exclude augmentations that cease to be line graphs.
- Log new entries by date, branch, exact coverage, terminal status and next untested range. Keep capped runs marked **unknown**. Avoid duplicating numbered-session bookkeeping.

## 5 December 2026, 17:16 UTC | 65-edge core, 38-edge anti-neighbourhood closed

**New exact exclusion.** In the order-26, two-root slice above, take a 65-edge core of minimum degree six and a degree-six pivot whose 12 non-neighbours induce 38 edges. All **6,534** weighted templates in this slice were checked, and a second complete run with the stronger common-clique constraints obtained the same terminal counts: **1,990** no possible six-contact mask, **2,569** forced common four-clique, **1,975** completed bridge searches with no surviving exterior. No capped templates or candidates remained in this slice. This does not close the smaller anti-neighbourhood cases or move the lower bound.

**Reconstruction.** The 12 non-neighbours induce independence number at most two, so their complement is triangle-free with 28 edges. A bipartite complement must have parts of size six and six, because the original 19-vertex core cannot contain a seven-clique. For the nonbipartite case, the shortest odd cycle has length five or seven: a chordless odd cycle of length nine or eleven, independent contacts from remaining vertices to that cycle, and Mantel's bound outside it cannot supply 28 edges. Enumerating the two cycle cases and the bipartite case gives **363** cores up to isomorphism. On the pivot's closed neighbourhood of seven vertices, write `f` for the missing edges and `s` for the total degree excess over six there. Edge counting gives `f + s = 6`, and the missing-edge graph with its excess labels gives **18** symmetry-reduced templates. Take their product with the 363 cores.

**Decisive check.** For each fixed four-clique, a viable bridge assignment must allow a legal six-contact mask *missing* at least one vertex of that clique; otherwise all five adjacent exterior vertices see it and form a forbidden nine-clique. Check this using the actual 13-vertex complements (no independent triple and at least 41 edges), not only the numerical mask budget. Recheck any residual core against all multisets of five legal masks as above. The sorted template ledger SHA-256 is `5e4202e6056bdeac9b0963eaa0f478af0e10c5b6f10bbe474af27f302f176e2b`; the ledger is not embedded in this commit. The next unreconciled core slice is 37 or fewer edges on the pivot's anti-neighbourhood.
