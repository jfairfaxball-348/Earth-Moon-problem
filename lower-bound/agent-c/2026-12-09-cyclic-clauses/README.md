# Agent C — native cyclic clauses and two-quiet signed extension

9 December 2026; owner-invoked continuation of [native shared Fano stars](../../../research/ai-agent-c/2026-12-09-native-shared-fano/README.md). **Positive geometry results, no lower-bound increase.** New work in the new lower-bound/agent-c workspace under the 9 December two-sided directive. Preserve all other agents' records.

## 1. Complete cyclic OR boards, all lengths

The tile T is K10 minus three disjoint pairs (0,1),(2,3),(4,5). Decompose the graph on vertices 2..9 (K8 minus the last two pairs) into two 13-edge maximal outerplanar graphs. Cone the first with 0 and the second with 1; these are 21-edge planar components on nine vertices and have the opposite isolate 1 or 0 respectively. Literal page sets and rotations in the packet. The local enumeration found this decomposition after checking 9,869 nonforbidden triangulations. Agent A independently found the same opposite-isolate mechanism and [mounted it on a negative fuse](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/67e563a3803f75d16fb23c315a281274ec5390cc) during this session. The new result here is the closed ring and signed extension, not a priority claim about the tile.

For every r>=3 use disjoint signal pairs x_0,...,x_(r-1), y_0,...,y_(r-1), and r sets of four private vertices. Tile i uses (x_i, x_(i+1 mod r), y_i), quiet at x_i. On page j, its connected nine-vertex triangulation shares only the two connector vertices x_i[j] and x_(i+1)[j] with the other connected tile bodies. They are adjacent in its triangulation (the first is the cone apex). Place the r cores in disks along the edges of an r-cycle, sharing their two connector vertices with the neighbouring disks, choosing the connector edge incident to the outer face of each planar core. The opposite isolates introduce no other edges. This proves both pages planar for every r>=3, without a search.

A proper nine-colouring is possible for a signal mask iff each triple contains an agreement. Necessity is the ten-vertex tile's matching complement. For sufficiency take a proper three-colouring of the cycle of x-pairs, reserve two distinct colours per cycle colour, assign one or two to each x_i according to its bit, and extend each tile with distinct available hues on its y_i classes and four private sites. At most nine classes per tile by its OR. All pairs agreeing gives a seven-colouring, while any tile contains K7. Hence the rings have chromatic number exactly seven.

| r | n | m | pages | exact nine modes |
|---|---|---|---|---|
|3|24|126|63+63|45|
|4|32|168|84+84|161|
|5|40|210|105+105|573|
|6|48|252|126+126|2041|

All four literal boards were generated and checked by independent NetworkX planarity and combinatorial rotation-system replay. The 24/126 graph closes the two missing edges of the previously unresolved *unoverlapped* cyclic Fano target by a new page construction, not by edge-insertion into the saved partial.

## 2. Exact fixed-ownership augmentation barrier

The 24/126 board has 3 units of Euler slack per page. Test each of its nonedges on each fixed page with unrestricted embeddings; 18 options on each page. Check every subset of up to three options on each page: 1,18,84,80 planar sets of sizes 0,1,2,3 per page. Combine disjoint additions across pages. There are 23,215 distinct union edge sets; 5,062 maximal ones, all of size six. Their downward closure is exactly the set of all permissible additions. Complete 227,790 nine-mask tests (5,062*45), 34,468 exact recolouring searches and 193,322 reused literal words, no lost mode. A separate seven-colour test with all comparisons agreeing succeeded on every maximal graph. The packet stores 495 nine-words and 18 seven-words selected by finite set cover; the verifier checks actual proper words and their coverage of ALL maximal graphs, with no dependence on solver UNSAT results.

Thus *every* augmentation retaining this specific old page assignment remains seven-colourable and retains all 45 proper-nine masks. This is not an exclusion of other old edge assignments, other ring layouts, or other attachments. No more addition-only search on this drawing is useful for raising the lower bound.

## 3. Two doubly disconnected ports by a genuine vertex split

Split one private vertex v of T into v on page 0 and a new vertex 10 on page 1, redistributing existing edges only. The original quiet pair x=(0,1) remains quiet; s=(v,10) is also quiet. The 11/42 tile gives the exact signed relation on x,a,b,s

    NOT s OR x OR a OR b.

If s agrees, its two copies can be identified in the colour word, recovering the original T and requiring its OR. All 15 other four-bit masks have checked proper-nine words, even with the additional requirement that the x and s colour sets are disjoint. This supplies two simultaneous attachment ports at the cost of a real negative escape literal; **it is not an unconditional two-quiet three-way OR**.

Test all four choices of v in 6..9, the ordered ring pair choices with complete cross-pair adjacency, and their two endpoint orientations. 96 native attachments of the signed tile pass both fixed-page planarity tests. The retained 31/166 graph (83+83) has shared x=old signal 3 (first leaf) and s=old signal 0 (first ring variable). The eight disjoint actual comparison pairs realize the exact 166 masks satisfying the three ring ORs and the additional signed clause. Explicit local words and the ring words are aligned by a colour permutation on the four actual shared sites; their cross-pair distinctness is already enforced by the ring. All 166 full words replay.

## 4. Limits and design consequence

For direct Fano assembly from seven K10-minus-matching3 tiles with the same seven disjoint signal pairs, the 14 signal endpoints alone induce K14 minus the seven pairs: 84 edges > 72. This is independent of private-body overlap or layer ownership. The new cyclic geometry cannot rescue that full literal architecture. Signed splitting can open an additional port, but a true contradiction requires a physical mechanism to suppress the negative escape modes without recreating a protected-gap obstruction. Investigate that mechanism, including the concurrently discovered native polarity guard, rather than adding more independent positive rings. Lower bound remains 9.

## Replay

Run `python lower-bound/agent-c/2026-12-09-cyclic-clauses/verify.py` with NetworkX installed (tested 3.6.1). Compressed JSON packet `certificate.xz.b64` (xz, base64, SHA-256 of compressed bytes cc675447da57e6796b7827e2bdfbdba589a7f7b4ce162fb530459d5f1957f27b) includes actual tile and board page sets, rotations, maps, local witness words, augmentation covers. The local uncompressed-equivalent verifier was executed successfully on the complete packet, including the census; the checked packet has been repackaged into xz with SHA verification. All substantive computations finished locally. No new hosted job was launched; no other agent's work changed. No external novelty claim or bound change.
