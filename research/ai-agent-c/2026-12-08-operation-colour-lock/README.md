# Agent C — Operation Colour Lock (8 December 2026)

**No ten-chromatic biplanar witness.** All six starting graphs independently checked for literal simple edge sets, proper nine-words and planar rotations/pages. The exact-nine lower bounds were reconstructed structurally: A uses a K4 join C5 panel joined to an adjacent root pair; B retains literal nine-chromatic Hajós chains beginning with K6 join C5 and K9. The independently reconstructed B donor chains are recorded in b-structural-rank-checkpoint.json. No external SAT-proof checker was available in this runtime; the structural proofs do not depend on an unchecked UNSAT assertion. The original A Python verifier was read but not executed verbatim: its packet was decoded through the GitHub connection and its assembly, rotation, panel and signature premises were separately checked. The bank and rail portions of that original verifier were not rerun.

Starting head: 73e904ca05fa679f69c1b7fee6b483494349f09a. Checked later A and B work through that head; preserved their files. Inputs pinned by the owner: A 6a458538e0bdcd8e464935573462b87f6e0c6e68; B ring a9f79c8db48cadd67c9c5bab2cf9c874c9d691a1; B overlaps fbd646369e53074037f2a1665190b42e5c37faea. The decoded A assembly inputs and witnesses are in a-boundary-checkpoint.json. B input paths are in b-cofacial-checkpoint.json. The repo was accessed using its GitHub connection, because direct network cloning was unavailable.

## 1. Unrestricted obstruction for the two known locks

Each lock (11,12) or (22,12) is supported by one nine-label panel K4 join C5, two adjacent roots 0 and 1, and complementary panel contacts from the locked vertices. A proper nine-word needs seven colours on the panel and two distinct root colours. A common colour on output and receiver would need to be a root colour, but the receiver sees both roots. The equality is impossible. Identify the output and receiver: the merged vertex sees the entire panel and both roots. The two roots, merged vertex and panel now induce K7 join C5: 12 labels, 61 edges. Every biplanar graph on 12 labels has at most 60 edges. This rules out **every** page repartition of these two single quotients on each A graph, not just the saved embeddings. For A1 each quotient has 70 vertices and 375 edges.

For A2 (ports 0,1,11,22,12,23,52), exactly 87 independent terminal partitions exist, of which 40 merge a known lock and 47 have explicit extending nine-words. For A3 (ports 0,1,11,22,12,54,61), the corresponding numbers are 114, 54, 60. Enumerated all normalized set partitions of the seven ports and checked every witness. Thus **every identification partition confined to the seven terminals that forces >=10 must merge a known lock**. Its K7 join C5 remains on distinct labels (the panel labels are not ports; the three local universal vertices are pairwise adjacent in the quotient). Consequently none of these terminal-only identification partitions can give a biplanar ten-colour witness. This is independent of how duplicate edges are assigned or how the pages are embedded. This theorem does not exclude modifications of the core or identifications involving other labels.

## 2. Complete single-fold sweep with a scoped geometry model

For every one of 26,937 nonedges across the six graphs, identify endpoints, suppress duplicate edges and test the two inherited page graphs with NetworkX 3.6.1 (unrestricted embeddings, not fixed rotations). If both are not planar, exhaust all allocations of edges duplicated across pages after folding, keeping ownership of every other edge fixed. First remove duplicates from both pages, reject a nonplanar remainder, then branch over each duplicate's possible owner with planarity pruning. The following counts are exact for that ownership model.

| input | both mapped pages planar | additional via duplicate ownership | proper nine-words |
|---|---:|---:|---:|
| 71/377 | 2 | 6 | 8 |
| 95/496 | 2 | 8 | 10 |
| 103/526 | 5 | 9 | 14 |
| 138/640 | 85 | 15 | 100 |
| 91/428 | 28 | 9 | 37 |
| 91/442 | 12 | 8 | 20 |
| total | 134 | 55 | 189 |

All 189 admitted a checked proper nine-word satisfying the proposed equality. The cofacial-only pilot had found just eight (7 ring, 1 overlap 91/428), showing why the unrestricted embedding check matters. No exclusion follows for a single fold that requires transferring nonduplicate edges, except the proved density obstructions in section 1.

## 3. Joint identification results

For B3, first enumerate all subsets of the twelve individually foldable pairs with both mapped pages planar, deduplicate partitions and reject classes containing an edge. Of 279 independent nontrivial partitions, 251 have both mapped pages planar, and every one has a checked nine-word. There are 18 feasible five-fold partitions in that model. This is not a claim of completeness over joint folds that use a nonfoldable single pair.

Then use all 189 pairs found by the more permissive duplicate-ownership scan. Per graph enumerate two- and three-pair subsets, collapse by union-find, reject loops, reuse witnessed words and query the rest incrementally. All 131,724 distinct independent partitions tested have a checked nine-word. This includes the full two- and three-pair scopes on the five smaller targets, and all two-pair subsets plus a 16-second bounded prefix of triples for the ring. The ring triple count was 118,408 independent distinct partitions; do not treat that prefix as exhaustive. Geometry need not be tested to rule out ten for a partition with a nine-word. The exact counts and budgets are in search-checkpoint.json. No non-nine-colourability conclusion in this scope relies on SAT solver status alone; each exclusion from ten-colour candidacy has a positive nine-word.

## 4. Positive construction

B3 91/442 folds on (1,27), (11,20), (12,21), (23,45), (28,70) produce a new 86/435 biplanar nine-chromatic control. Relabel the quotient by increasing representative and use duplicate ownership as in positive-86-482.json. A fixed-seed (20261208) augmentation of 47 native cofacial contacts, prioritising contacts between vertices sharing a colour in current or retained words, gives **86/482, pages 243+239, Euler slack 22**, with a checked proper nine-colouring. The quotient inherits the original lower bound by lifting; no eight-colouring is possible by the structural donor argument. The literal new pages, original representatives, initial and final words and all additions are saved in positive-86-482.json. The final single-fold sweep finds no admissible nonedge under the inherited/duplicate-only ownership model (3,173 nonedges, 795 duplicate-only tests). This is a control, not a ten-colour witness or a recommendation to saturate all future constructions.

## 5. Handoff

Do not try to force ten by folding either existing receiver lock or any equality-only combination on A's stated seven ports. The local K7 join C5 obstruction is invariant under those changes. Instead replace the K4 join C5 panel / complementary-cover mechanism or route constraints across different private donor regions. The B assemblies allow many folds but all tested equality sets retain nine words; the missing ingredient is colour pressure, not merely geometry. Use sparse native donor chains and target new higher-arity relations which are not explained by an already forbidden local quotient. The 86/435 five-fold intermediate is a more flexible starting point than the saturated 86/482 endpoint. A useful next experiment is to generate a genuine conditional relation on distinct donor interfaces before adding a third interface condition, and check the resulting quotient with actual page transfers. Do not count a particular nine-word being eliminated as proof that a boundary signature is eliminated.

## 6. Replay and limits

From a checkout:
```sh
python -m pip install networkx python-sat
python research/ai-agent-c/2026-12-08-operation-colour-lock/verify.py
python research/ai-agent-c/2026-12-08-operation-colour-lock/verify.py --singles --joint --ring-cap 16
```
Use --drat-trim /path/to/drat-trim for an independent DRAT check of any UNSAT colouring query in the replay. Use --ring-cap 0 to exhaust triples (potentially expensive). The actual session used NetworkX 3.6.1 and system libz3 through incremental Boolean exact-one SMT-LIB clauses with clique symmetry breaking, query limits 2.5 s for single and 2 s for joint queries. The replay uses a different SAT engine, so ring capped-prefix length may differ. This standalone replay was written from the executed algorithms; the complete new script has not been run in a fresh checkout here (no direct clone or python-sat). No new UNSAT proof against nine in the geometrically admitted single-fold or tested joint scopes was found. General nonduplicate page transfers, larger joint equality collections, and core redesign remain open.
