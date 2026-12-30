# Seven universal K4 neighbors: exact common-triple lock and full private-component case

30 Dec 2026 ~12:48 UTC. **Unconditional local extension/forced lock** at arbitrary outside graph order. With prior private-helper and saturated-seed results, closes ALL orders in Δ13 family where H components either K4-free or isolated K4 and low contacts of each isolated K4 are private to it. Overall universal bound still12.

Let B K4 of degree13 vertices in minimum G, U seven common low neighbors, and assume these are all common LOW neighbors (>=8 dealt with previous files). Each b has exactly3 additional neighbors outside B∪U. Color exterior by minimality. Let F_b be color set of those three neighbors, |F_b|<=3. Actual U lists satisfy |L_U(x)|>=d_U(x)+3, omega(U)<=4. We prove if F_b NOT all the SAME three-element set, exterior can be extended. This works for arbitrary actual F_b and U graphs under hypotheses.

## 1. Free-label compression

Palette compression from UNIVERSAL_HIGH_CLIQUE_LIST_REPAIR applies to U n=7, slack3:
- with ONE chosen free label c, a proper coloring minimizing charged labels has <=6 charged (if >=7, >=7 singleton charged>4, <=3 unused charged labels; two nonadj singleton vertices share unused label).
- with TWO chosen free labels a,b, <=5 charged (if >=6, >=5 singleton charged>4, <=3 unused charged labels).
Thus always total used<=7 (n=7), and choice of free labels gives control: with two free labels, in a 7-color U coloring both free labels necessarily used; in a 6-color U coloring at least one free label used.

For a set C of colors unused by U, the B lists are C−F_b. Need Hall for these four lists.

## 2. Common intersection nonempty

Write J=intersection of all four F_b.

If |J|=2, take J as free. Among other nine labels at least four unused by U. Every B list there excludes at most one further label. Their extra forbidden sets have empty common intersection (otherwise J bigger), so Hall: each list >=3, all four union whole unused palette. Done.

If |J|=1, let c be that free label. The remaining ten labels have <=6 charged used by U, so C0 (unused labels outside c) size>=4. Each F'_b=F_b−{c} size<=2 and has empty common intersection across four. If |C0|>=5, Hall; if |C0|=4, only possible failure is three identical F'_b of size2 both in C0 (their union of lists size2). If no such repeated triple of rows, done. If repeated pair P exists, choose a∈P and now make c,a both free. At most5 charged labels besides c,a used. If a unused, C0 has size>=5 and done; if a used, C0 size>=4 but cannot contain P. No other DIFFERENT pair can be shared by three of four rows. Hence Hall.

If |J|=3, all F_b identical triples; unresolved in this local extension argument. That is the ONLY regime we retain.

## 3. Empty common intersection

For any unused C, union of all four B lists is C because common F intersection empty.

- |C|>=6: every list>=3 => Hall.
- |C|=5: every list>=2, so only failure is three F_b identical 3-set T all contained in C.
- |C|=4: every list>=1; two-list failure iff two F_b identical 3-set T contained in C (both lists same singleton). Three-list failure iff their common intersection contains >=2 colors of C. Four-list failure impossible.

Choose two free labels A to hit ALL possible |C|=4 conflicts: every repeated pair of identical triples and every intersection of three rows having size>=2. Additionally if three rows share identical triple T, choose BOTH free labels inside T, to handle |C|=5. Such a choice EXISTS:
- If three identical triples T, the fourth F is disjoint T (empty common intersection), so all conflicts come from T; choose any two labels in T.
- Otherwise repeated identical triples arise from disjoint pairs of row positions. If two different repeated triples T1,T2, no common intersection means T1,T2 disjoint; no triple of rows has large intersection. Choose one label from each.
- If just one repeated pair T, any triple of rows includes one member of that pair, so any large triple intersection is subset T. In fact among ALL triples of rows there is at most one intersection size>=2: two distinct such intersections disjoint (their intersection equals all-four intersection), yet a row belonging to both would contain >=4 colors, impossible. Thus choose one label from the large triple intersection if it exists, otherwise from T. Second label arbitrary distinct.
- If no repeated pair, at most one large triple intersection by same argument; choose label hitting it, another arbitrary.

Color U with A free, at most5 charged. If |C|=4 (seven used), both A labels used, so C misses at least one color of every conflict above. If |C|=5 (six used), at least one A label used, and if a triple of identical 3-sets T exists both A⊂T, so C cannot contain T. If |C|>=6 no failure anyway. Hall always, QED.

Therefore **EVERY proper exterior 11-coloring has identical 3-element F_b across all four rows**, with three outside neighbor colors distinct per row.

## 4. Forced degrees on partial lows, and the arbitrary-order private family theorem

Exactly the same single-vertex recoloring argument as EIGHT_UNIVERSAL_K4_PALETTE_LOCK: any remaining partial low p adjacent some but not all of B must have NO spare exterior color. A change to another label of common triple reduces cardinality of an incident row, a change to other color changes an incident row while a nonincident row remains unchanged. Either extends G by previous sections. Since p low degree<=12 and at least one deleted B neighbor, exterior degree>=11 forces original degree12, EXACTLY ONE B contact, ZERO U contacts. In particular every partial low that touches two or three B vertices would be reducible here.

If B is an isolated component of H, all remaining B-outside contacts low and partial, hence there are TWELVE distinct low partial neighbors each touching one B member. If each contact private to B (no high outside B), they are twelve eligible helper candidates in PRIVATE_K4_BATCH_SEED_REPAIR, far above threshold6.

Combine:
1. H K4-free components can be seeded by saturated clique orbit theorem.
2. If every isolated-K4 component has >=6 private nonuniversal helper candidates, apply simultaneous defective-coloring/Haxell batch (valid across arbitrarily many interacting low neighborhoods) and BK9.
3. Otherwise take such a component B with <=5 private candidates and assume all its low contacts private. The 40 outside incidences force >=7 universal lows (at <=6, universal incidences <=24 and partial<=15, total<=39). >=9 universal lows impossible by local clique list repair; at 8 common lows, forced pair lock means eight distinct private partial candidates; at7 triple lock means twelve distinct. Contradiction in all cases.

**All-order corollary (conditional on BK9): every biplanar G of maxdegree<=13 whose high graph components are K4-free or isolated K4, such that all low neighbors of each isolated K4 have no high neighbor outside it, is 11-colorable**, when using the edge-maximal minimum G hypothesis if needed only for the original goal. Careful hereditary issue: the local arguments use that proper remainder of a counterexample is 11-colorable by GLOBAL minimality, not minimality within this nonhereditary structural subclass; degree13 vertices may change under deletion. To prove standalone theorem for every such G, select an induced 12-critical subgraph J; its degree13 vertices are a subset of original ones, so the K4-free/isolated-K4 component condition and privacy are inherited (an original high that becomes low may be a new partial neighbor, but in surviving isolated K4 all four members still degree13 hence retain all their original neighbors; no originally high outside that component adjacent to it). Thus J inherits assumptions. Any proper induced subgraph of J is 11-colorable and all local proofs apply. Therefore standalone corollary valid without global-minimality assumption. No-low-K8 not used.

Remaining Δ13 cases include high components with embedded K4 (non-isolated) and shared contacts to different high components. Δ14+ remain. This is not a universal solution and not a finite graph-order exclusion; there may be arbitrarily many isolated cliques and arbitrarily large H K4-free components.
