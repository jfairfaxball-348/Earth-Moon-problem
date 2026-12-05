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

## 5 December 2026, 17:21 UTC | 65-edge core narrowed to two cases

**Exact scope update.** The degree-six slices with 32–37 edges on the pivot anti-neighbourhood are closed. All **33,540** templates are accounted for: 5,644, 5,036, 5,460, 5,616, 5,580, and 6,204 respectively in ascending order. For the 32- and 33-edge slices, 132 core records survived the five-mask clique test. Enumerating the remaining attachments produced only non-biplanar graphs, each with a literal [linking obstruction](https://rstation.ai/problems/earth_moon/papers/13). No ten-colour witness was found. Together with the 38- and 39-edge results, this leaves the **30- and 31-edge** degree-six slices open; neither timeout nor a configuration-count cap is a rejection.

**Independent degree-five replay.** The six-vertex closed neighbourhood of a degree-five pivot has missing-edge graph F on its five non-pivot vertices. The other 13 vertices form an independence-two double-cone body and have at least 41 edges. For each of the 8,127 labelled F and bridge-degree profiles that pass the counting rules below, all admissible six-contact masks share a fixed four-clique of the closed neighbourhood. The five adjacent outsiders then create a nine-clique. This independently closes the degree-five case without a geometric search.

- Write `f = |E(F)|` and let `c[b]` count bridges from a closed-neighbourhood vertex to the other 13. The pivot has zero bridges, each other vertex has at least its F-degree, and the total is at most `9 + f`. A missing pair has bridge-degree sum at least seven; a missing triangle has sum at least 13.
- For an exterior mask, let S be the vertices it misses in the closed neighbourhood and let `a = |S|`; it then has exactly a contacts among the 13. Each vertex of S needs at least `7 − a` bridges, and a missing pair in S needs at least `13 − a` between its two bridge degrees. Otherwise an independent four is forced. A missing triangle cannot lie in S.
- Enumerate the six-bit possibilities for S and intersect the surviving contact sets. Test for four vertices in the intersection whose six pairs are not in F. This finite check was reproduced with labelled and symmetry-reduced code.

The degree-five result and the checked 32–39 slices apply only to the 65-edge core in the stated two-root family.

## 5 December 2026, 17:22 UTC | Entire 65-edge core slice closed

The remaining 30- and 31-edge anti-neighbourhood cases are now closed. **There is no candidate in the order-26, two adjacent triple-free roots, independence at most three, 19 common neighbours, 65-edge core slice.** This is a finite exclusion, not a change to the Earth–Moon bound. The separate 64-edge core search remains open.

- In the degree-six branch, the complete catalogue contains **65,238** weighted templates: 46,081 with 30–36 anti-neighbourhood edges, 6,204 with 37, 6,534 with 38, and 6,419 with 39. The sorted terminal ledger has SHA-256 `ae944c2d6bf341a981ce203646ca93b8afb1319384c5f2b0435917d2ee2bfe97`. There are no remaining capped keys in this ledger.
- The 37 capped bridge searches in the 30–31 cases were replayed with all five six-contact masks chosen jointly. Each mask must have an independence-two 13-vertex complement with at least 41 edges. For every potential core clique of size k = 4, 5 or 6, require that at most 8 − k of the five masks contain it whenever its edges are present. All 37 strengthened searches were UNSAT. The 530 core records flagged for attachment checks elsewhere in the catalogue generated 1,590 attachment multisets; every one had a literal linking obstruction.
- The case split is exhaustive for this scope: the least core degree is at least five by the 13-vertex double-cone bound on the non-neighbours of a minimum-degree vertex, and at most six by the average degree. At degree six the 12 anti-neighbours have at least 30 edges by Mantel's theorem in the complement. They have at most 39: if F is the missing-edge graph in the pivot neighbourhood, an F-edge needs bridge-degree sum at least six, and `δ(C) ≥ 6` requires each bridge degree to be at least its F-degree. Together these force the number of bridges minus `|E(F)|` to be at least five. The degree-five branch is the replay in the preceding entry.

**Next handoff.** Skip the 65-edge slice in future enumeration. Focus on the open 64-edge slice or a genuinely different construction. The figures above are exact solver and structural checks, not a claim that a standalone proof package has been committed to this repository.

## 5 December 2026, 17:44 UTC | 64-edge core: 37-edge anti-neighbourhood closed

For the same 26-vertex, two-root family (`z=19`), the minimum-degree-six slice with 64 edges in `C` and 37 edges among the 12 non-neighbours of a chosen minimum-degree pivot is now closed. All **2,538** templates are terminal: 18 weighted neighbourhood patterns times 141 isomorphism classes of the anti-neighbourhood. The 902 no-mask exclusions use the necessary six-contact bound below. Every other template was UNSAT in the full exterior-and-core Boolean model, including all 1,055 that already had a common-K5 screen. No deletion minimality assumption was needed in these runs.

- There must be at least three six-contact exterior vertices. An exterior vertex sees at most one root and must have at least six contacts in `C` by the [13-vertex double-cone bound](https://rstation.ai/problems/earth_moon/papers/147/v1). If `g` of the five vertices see a root, each missing exterior edge joins vertices seeing opposite roots (the non-neighbours of each root form a clique). Thus the number of exterior edges plus root contacts is at least `10 + g − floor(g²/4) ≥ 9`. Euler leaves only 11 beyond the 30 minimum core contacts, so at most two exterior vertices can exceed six contacts. For a six-contact set `N`, its 13-vertex complement in `C` has independence at most two and at least 41 edges by the same bound. The sum of `d_C(v) − 6` over `v` in `N`, plus the number of missing pairs in `N`, is therefore at most two.
- For each weighted template the solver assigns the core bridges, all exterior–core contacts, exterior–root contacts and exterior edges. It enforces the Euler bound, independence at most three, both roots' independent-triple condition and the six-contact complement restriction. It then excludes literal K9 or [linked-K8](https://rstation.ai/problems/earth_moon/papers/13) supports. Every one of the 5,980 supports in the 1,636 exact runs was reconstructed from the journal and checked again. Sorted terminal ledger SHA-256: `85c22817610aa5f3a9cc67fd6590149f936ceb87e72d454d7c499fd1fb24d5b0`. This is a local replay receipt, not a standalone certificate committed here.

The 30–36-edge anti-neighbourhood families remain under exact search; no ten-colour biplanar witness has been verified.
