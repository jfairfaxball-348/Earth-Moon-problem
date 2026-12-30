# Eight universal low neighbors of a degree13 K4: exact common-pair lock

30 Dec 2026. Unconditional actual-list extension and forced palette lock, building on UNIVERSAL_HIGH_CLIQUE_LIST_REPAIR. All graph orders and arbitrary outside high graph. This also removes u=8 from the private-helper-small all-order obstruction.

Let B be a K4 of original degree13 vertices in minimum G. Let U be eight common low neighbors. If there are nine or more, prior lemma already excludes. Each b∈B has exactly two outside neighbors beyond B∪U. Color remainder G−(B∪U) with 11 colors, possible by minimality. Write F_b for actual set of colors on its two remaining neighbors, |F_b|<=2. As before U has omega<=4, |L_U(x)|>=d_U(x)+3.

## 1. Charged color bounds

By palette compression lemma with n=8, a=3, k=11:
- with no free color, m<=7, since m>=8 gives >=8 singletons>4, unused<=3, pair shares unused label;
- with ANY specified free color c, m_charged<=6, since m_charged>=7 gives >=6 singleton charged>4, unused charged<=3.
These are guaranteed for the actual lists, without needing common lists on U.

## 2. Only identical 2-set F_b can obstruct extension

Case A: intersection of all four F_b contains c, but not a second color. Use c free; choose U coloring with <=6 charged colors besides c. Among the other ten there are >=4 unused. Each B list there forbids at most one extra color. Hall fails only if exactly4 unused and all four forbid same extra color. That would be a common second color, contradiction.

Case B: intersection of all F_b empty. Use ordinary coloring U with <=7 labels, leaving C of size>=4. If |C|>=5, each B list>=3 and all four union=C (no common forbidden label), hence Hall. If |C|=4, each list>=2. Failure only if THREE lists union <=2, since all four union=C and any two size>=2. Thus three specific F_b must be equal to same pair {a,b} (both in C). If no repeated triple pair, done. If such triple pair exists, choose a as free and recolor U to use <=6 charged labels. If a used, total used<=7 but a no longer in C, so that triple cannot cause failure; there cannot be another different pair shared by three of only four positions. If a unused, total used<=6 gives |C|>=5, done.

Case C: common intersection size2. Then all four F_b are IDENTICAL two-color set. This case not proven extendible by palette compression; optimal U coloring with both colors free might still have six charged colors. We do not claim otherwise.

Thus **in every proper 11-coloring of G−(B∪U), all four F_b must be the identical pair of distinct colors.** Any other exterior coloring extends G, contradiction. This is a strong actual equality/invariance statement, not a list condition sampled finitely.

## 3. Any partial low neighbor is degree12, unique to B member, anticomplete U

Let p outside B∪U be adjacent to at least one B vertex. It is not universal if U is full common neighborhood (a universal high outside would add to B's degree count but still P position; analysis below only for partial). Suppose p misses at least one member of B and is LOW. In every exterior coloring p has one color a of common pair {a,b}. If p has an alternative available color, recolor only p. If new label b, then one incident B row loses its pair (two same-color neighbors). If new label different from both, some incident B row becomes different while a nonincident B member retains {a,b}. Either contradicts forced pair lock. Therefore p cannot have any spare color in exterior. It has exterior degree>=11. But original degree<=12 and has t_p>=1 B contacts and |N(p)∩U| deleted contacts; hence MUST have original degree12, exactly ONE B contact, and ZERO U contacts. This is independent of size and degrees of any other vertices.

If p is a universal high outside B, its t=4 means it is not covered by the partial argument. But all low common neighbors belong U (we excluded >=9), so every remaining low contact is partial. Thus if all eight residual B-outside incidences go to lows, they go to EIGHT distinct original degree12 partial vertices, with exactly one B contact each, anticomplete U. No root11 or multi-B low partial contact.

## 4. Consequence in isolated-K4 private-helper regime

If B is isolated component of H, all residual B-outside contacts low. If moreover all contacts private to B (no high outside B), its eight distinct partial vertices above are eight eligible private nonuniversal helper candidates. This exceeds required six in PRIVATE_K4_BATCH_SEED_REPAIR. Therefore a minimal counterexample with H all K4 or K4-free components and all low contacts of each K4 private has at least one K4 with <=5 private candidates by batch lemma, cannot have >=9 universal lows (previous local theorem), cannot have <=6 universal lows by incidence 40, and now CANNOT have u=8. Only u=7 remains in that particular arbitrary-order family, with 12 outside partial incidences distributed over at most5 low vertices. Since each partial contacts at most3, there are at least4 such vertices, and many multi-contact. General shared contacts, non-isolated K4s, and Δ>13 remain open.

Universal upper bound still12; this is an unconditional forced palette/degree lock and further global-family narrowing, no generic finite enumeration.
