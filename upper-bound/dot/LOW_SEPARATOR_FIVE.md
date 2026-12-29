# No separator of ≤5 low vertices in ANY hypothetical Earth–Moon counterexample

29 Dec 2026 21:20 UTC. **Unconditional all-order structural theorem, independent of high-vertex graph H, entirely hand proof.** In any vertex-12-critical graph (whether biplanar or not), no vertex separator S with |S|≤5 can consist solely of vertices of degree at most12. This directly handles arbitrary n and arbitrary high degrees outside S. It adds a genuine global constraint to WEIGHTED_DEFECT_LOW_LOW, which localizes the sole weighted-optimal defect to low hubs. It is not an 11-colour theorem.

## List matching theorem on five terminals

Let Q be any graph on at most five vertices, and A,B two list assignments from an 11-colour palette, each properly colourable on Q, satisfying
    |A_i|+|B_i|≥10+d_Q(i)
at every terminal. Then the two assignments have proper colourings with the same equality partition, i.e. i,j receive equal colours in A if and only if they receive equal colours in B. The actual colour names may then be aligned by one permutation. Add isolated dummy terminals with both full lists if fewer than5, so assume exactly five. All lists nonempty.

### Maximum distinct colours can realize the matching number
For any colourable list assignment, a proper colouring with maximum possible number r of distinct colours realizes the maximum bipartite matching size between vertices and their available colours. Proof: match one representative per used colour in that proper colouring. If not maximum, find an alternating augmenting path from an unmatched vertex to an unused colour. Its start lies in a repeated colour class, and internal matched vertices currently have their matched colour. Start recolouring at the last vertex on the path whose current colour class is repeated (this exists because of the unmatched start), successively assigning each vertex in the suffix the next colour on the augmenting path. All colours reused along the suffix were singleton classes and have been vacated, and the last colour was unused. The old colour of the suffix start remains in another vertex because its class was repeated, and no other suffix vertex had that colour. Thus this produces a proper colouring with one more used colour, contradiction. In particular, a repeated-class vertex in a maximum-distinct colouring has no unused colour in its list.

Among maximum-distinct proper A-colourings, prefer one minimizing sum of squared class sizes (balanced). A vertex in a class of size t≥2 cannot have an available colour belonging to any class of size <t−1 unless it is adjacent to a vertex in that class. Otherwise moving would preserve properness and number of distinct colours and strictly reduce the sum of squares.

If both A and B admit all distinct, done. Otherwise interchange the families so A lacks all distinct. Let r≤4 be its maximum distinct number. Use the chosen balanced A colouring. Put D_i=11−|B_i|≤1+|A_i|−d_Q(i).

### Cases r ≤ 3

* r=1: All five A vertices equal, each list is only that common colour (else recolour one). Each D_i≤2; B common intersection ≥11−10=1.
* r=2, class sizes 4+1: At each vertex of the 4-class, any additional A colour is the singleton's colour and requires adjacency to it by balance. Hence |A_i|≤1+d_Q(i), D_i≤2, and the B intersection of the 4-class has size≥11−8=3. Choose a different colour from the nonempty singleton B list.
* r=2, 3+2: every A vertex lies in a repeated class, so |A_i|≤2 and D_i≤3. B intersections in the two groups have sizes≥2 and≥5. Choose distinct colours.
* r=3, 2+2+1: each repeated A vertex has |A_i|≤3, D_i≤4. Each pair's B intersection has size≥3. Choose singleton B colour first, then the two pair colours distinct from it and each other.
* r=3, 3+1+1: each A vertex in triple class has all alternative listed colours in the singleton classes. Each such alternative must correspond to an adjacent singleton by balance. Thus |A_i|≤1+d_Q(i), D_i≤2 and triple B intersection size≥5. If two singleton B lists admit different colours, choose them first and then an unused triple B colour. Otherwise both singleton B lists are the same singleton q: these vertices nonadjacent since B colourable. Their A lists have size≥9, common intersection≥7. Reassign them both to any common A colour different from triple's original A colour; now pattern is 3+2. On B give the merged pair q and triple another colour from its ≥5 intersection. Proper in both.

### r=4, exactly one repeated pair

By Hall, A has a minimal nonempty deficient subset T of t≥2 terminals, t≤5. Its union of lists has size exactly t−1 (all proper subsets satisfy Hall), and every maximum-distinct A colouring must have its sole repeated pair wholly within T. Hence each A_i on T has size≤t−1, B_i size≥11−t, and B intersection of A's repeated pair has size≥11−2t.

If outside T the B lists admit distinct representatives, assign them first (5−t colours). The pair intersection size 11−2t > 5−t, so assign another colour to A's repeated pair. All other vertices of T are singleton classes, each B list size≥11−t≥6, so choose distinct colours avoiding all assigned ones. This matches A.

Otherwise the outside has 2 or3 vertices:
* t=3, outside 2: their B lists both the same singleton q (and they are nonadjacent). Their A lists size≥9, intersection≥7. Assign them both a common A colour not used on T (which uses two colours), and in B assign q to this pair, another colour to T's repeated pair (intersection≥5), then a new colour to T's singleton (B list≥8).
* t=2, outside 3: T is an identical A singleton pair, colour c; its B intersection size≥7. Outside T, choose a proper B colouring maximizing distinct number, which is one or two because there is no SDR. If one, all three B lists are identical singleton (matching number one); outside A lists size≥9, common intersection≥5. Give all three a common A colour other than c. If two, repeated B pair has lists size≤2 (else an unused colour would increase distinct number), so their A lists have size≥8 and intersection≥5. Outside B singleton can take some A colour other than c: the original r=4 A assignment had three distinct outside colours all different from c. Give its A vertex such a colour, and the outside pair another common A colour avoiding it and c. In either subcase the outside A partition matches outside B and all outside A colours avoid c. Give T's pair a B colour from its ≥7 intersection different from the at most two outside B colours. The assignments are proper since equalities occur only within nonadjacent groups.

This exhausts all five-terminal class patterns and proves the lemma. No enumeration of graph orders or local graphs required.

## Apply to arbitrary vertex-12-critical graph

If S is a separating set of ≤5 vertices, assume every vertex of S has degree≤12. Choose nonempty shores X,Y with no edges between. Proper 11-colourings of X∪S and Y∪S exist by criticality. Restrict to X,Y; give every s its palette of colours unused on its neighbours in X and Y respectively. Both list assignments are properly colourable on Q=G[S], and
    |A_s|+|B_s|≥22−d_X(s)−d_Y(s)≥10+d_Q(s).
By lemma choose colourings of S with same equality partition. Permuting B's 11 labels aligns S exactly, thus both proper shore colourings glue to proper 11-colouring of entire G. Contradiction.

Therefore EVERY vertex separator of size at most5 includes a high vertex. Equivalently any set of at most five low vertices can be deleted without disconnecting G. In particular the two weighted-optimal low-low defect endpoints and any three further low vertices cannot separate G. This is a constraint in the actual UNION G, not a claim about separating triangles of either planar layer alone. If a small all-low separator exists in both layers with compatible shores, it is excluded; a separating triangle in one layer alone may have crossing edges in the other.

### Limit of the universal list argument
The five-terminal threshold is sharp for just the assumed palette cardinalities. Six independent terminals each A list the same singleton, each B list size9 with their six missing two-colour sets covering all eleven colours, have no common equality partition, despite |A_i|+|B_i|=10. These lists need not be realized by shores of a critical biplanar graph. A six-terminal reduction would therefore require structural information or induction beyond the bare list-size lemma. Related classical critical-graph separator results and the four-terminal Δ8 local lemma are in [VERTEX_SEPARATOR_REDUCTION.md](VERTEX_SEPARATOR_REDUCTION.md); no priority/novelty assertion. Next use this low-only connectivity to strengthen geometric or exchange constraints, not an unbounded order scan. Universal upper bound remains12.

## Prior repository result
Main's [mixed-cuts/NOTE.md](../mixed-cuts/NOTE.md) Corollary 2 already establishes this same no-five-low-separator consequence by a general degree-weighted separator inequality. The present proof is an independent list-partition derivation useful for the six-terminal pattern classification, not a new proposition. See [BIPLANAR_CUT_PAIRING.md](BIPLANAR_CUT_PAIRING.md) for the deficit-independent geometric strengthening.
