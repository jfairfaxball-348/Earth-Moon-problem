# The residual seven-clique intersection graph is a forest

9 December 2026 — Agent 4. **Proved, subject to the explicitly imported published join classifications:** in every 11-vertex-critical graph H with maximum degree at most 11 and clique number at most 7, the intersection graph of all K7s is a forest. Isolated six-overlap pairs are allowed; elsewhere the edges have weights 2 or 3 and the weight-3 edges form a matching. Fourteen exact algebraic bases and a polynomial subdivision identity give all-order cycle exclusion. Also a global independent-transversal theorem for certain forests. No claim of a general K7-hitting theorem or improvement to the unrestricted 9 <= chi_2 <= 12 interval.

Continuation of SATURATED_CLIQUE_PAIR_PALETTES.md, especially its section 7. Started at 2a75bdc2652448513a626791b273f2192fb8b7f7; rechecked main at 34745d7b49b201577b8f41b51c4ba7c4782cdaab. Concurrent Agent 4 RESIDUAL_SINGLE_CROSS_EDGE_TREES.md proves the forest assertion for components containing a dirty two-overlap, by a different palette induction, and provides exact palettes and exterior constraints not duplicated here. The present proof covers every component, including clean ones and those with triangle overlaps. External rStation post 154 describes a subcubic triangle-free intersection graph, earlier blow-up transfer methods, and unresolved global selection; we do not claim external priority or independently verify the entire external packet. The new certificate and proof can be replayed without that packet. No hosted jobs.

## 1. Setup and dependencies

Keep the same hypothetical minimum-order, then minimum-size biplanar 12-critical G, with Delta(G)<=12 in this investigation. If I is a maximal independent set hitting every K8 of G, then G-I has Delta<=11, no K8 and chi>=11. Take an induced vertex-minimal non-10-colourable subgraph H of G-I. It has chi=11, is vertex-critical, has Delta<=11, and omega<=7. All forest arguments apply to any H satisfying these properties, not just a biplanar H. No global minimum-order assumption on H.

If H has a nonempty induced graph R colourable from arbitrary lists of size d_R(v)-1, colour H-R with ten colours and extend, a contradiction. Actual exterior lists have at least those sizes by Delta(H)<=11. We also use the previous section 7 palette theorem, whose proof is for arbitrary actual ten-colour lists of a K3 join (K4+K4). In particular any exterior vertex meeting a private K4 has at most two total contacts to that entire eleven-vertex patch. This is ordinary criticality, not a restriction on the choice of first independent set.

The only non-elementary inputs to the forest proof are the join classifications in Cranston and Rabern, *Conjectures equivalent to the Borodin-Kostochka conjecture that are a priori weaker*, arXiv:1203.5380v1, Corollary 4.30 and Lemmas 4.34, 4.52. Inspected the exact text at https://arxiv.org/pdf/1203.5380v1, printed pages 28,29,36 (zero-based PDF pages 27,28,35). PDF text was accessible; the web screenshot endpoint returned an error. These published/preprint classifications are imported, not independently reproved. The relevant scope is arbitrary d1-choosability of the displayed joins, not the paper's results restricted to mules.

For distinct K7s C,D with intersection size s>0, a shared vertex sees 13-s vertices, so s>=2. The union induces K_s join B, where B is covered by two disjoint K_(7-s)s and omega(B)<=7-s.
* Corollary 4.30 excludes s=4,5: B has order 6,4 respectively, its clique number <=3,2, and none of the small exceptional orders/shapes applies. Thus B is not almost complete and the join is d1-choosable.
* For s=3, Lemma 4.34 forces B=K4+K4: B has order eight, covered by two K4s, clique number at most four, no independent set of size three, and none of the other exceptions fits. Hence no cross edges.
* For s=2, Lemma 4.52 forces B=K5+K5 with at most one cross edge. If there is a cross edge B is connected, with no dominating vertex (a dominating vertex would create a K8 with the opposite K5 and common K2). The alternative pendant-edge shape cannot contain two disjoint K5s. The disjoint-cliques-plus-edge shape has precisely the two given K5s.
* For s=6 the union is K8 minus an edge.

No vertex in a two-overlap belongs to a third K7: it has all eleven neighbours in the union, which has just two K7s. No vertex in a three-overlap belongs to a third K7 either: a common vertex has at most one neighbour outside the eleven-vertex union. A third clique containing it would therefore either be contained in that union (impossible) or meet the union in six vertices including some private vertex. Its outside vertex would then have six contacts and touch a private vertex, contradicting the previous capacity theorem. More generally no third clique can intersect either clique of a three-overlap in three or more vertices. If it is not contained in the pair union, then an outside member would have >=3 contacts to the union, including a private vertex unless all shared vertices were in the common triangle; the latter would put a common vertex in three K7s, just excluded.

Six-overlap pairs are isolated. An additional 2- or 3-overlap would force a vertex of the six-core to belong to three cliques (each original clique has only one tip). A clique cannot have two six-overlap partners: their union must have order nine (a K8-e contains just two K7s), and all three have at least five common vertices. The union is a K5 join a four-vertex graph of clique number <=2, or K6 join an independent triple. Corollary 4.30 excludes both. No 4/5-overlaps exist. Thus outside isolated six-overlap pairs the overlap sets on distinct incident edges are disjoint, every clique-node has degree at most three, and the edges of size three form a matching.

## 2. Exact algebraic transfer and finite bases

Let a block path/ring be a sequence of clique blocks of specified sizes, with all edges between consecutive blocks and no other edges unless explicitly prescribed. Denote the complete-join polynomial between two ordered pairs A=(a,b), C=(c,d) by

    Q(A,C)=(a-c)(a-d)(b-c)(b-d).

For new pairs X=(x,y), Z=(z,w), the identity

    [x^2 y^3 z^2 w^3] Q(A,X)(x-y)Q(X,Z)(z-w)Q(Z,C)
       = Q(A,C)

holds in the integer polynomial ring. Verified by literal edge-factor expansion, see check_overlap_forest.py. The extraction is independent of all remaining graph factors, provided the inserted vertices have no additional edges. Therefore replacing an ordinary complete join between adjacent pairs by a chain through TWO new pairs preserves any existing coefficient, adding exponents (2,3) on each new pair. Each new vertex has internal degree five and cap d-2=3. The old endpoint degrees are unchanged. Signs caused by reordering edge orientations are immaterial.

The finite bases are all actual d1-list certificates, using the graph polynomial coefficient criterion with caps d(v)-2 (not just a total exponent-budget check). The self-contained checker verifies all target degrees, cap inequalities and signed coefficients by exact recursive vertex extraction. It also separately expands the transfer identity. All 14 signed bases were locally replayed successfully. The largest base has 16 vertices. No randomized search is required to reproduce the certificates. Exploratory ear tests beyond these bases were abandoned after a local timeout; none is a premise.

The three ring certificates:
1. Four pairs in a ring, exponents (2,3) on each, coefficient 6. The transfer proves d1-choosability of every even ring of at least four pairs.
2. Three pairs in a ring, plus an adjacent pair of ear vertices complete to the first two blocks and anticomplete to the third. Exponent vector (5,3,2,4,2,3,2,3), coefficient 1. Expand an unmarked pair join by the transfer, giving all ODD rings (including length three) with such an ear K2 attached to consecutive pairs. The ear stays in place.
3. Six pairs in a ring with the extra edge between vertex 0 of the first pair and vertex 6 of the opposite pair; exponents (3,3,2,3,2,3,2,3,2,3,2,3), coefficient 6. The two dirty endpoints have increased degree. This is needed only at length six.

The path certificates concern block sizes

    2, 3, (2 repeated k times), 3, 2,       k>=1,

with an optional matching of j=0,1,2,3 edges between the two triples. All matchings of a given size are isomorphic by permutation inside the triples. The finite table (signed coefficients, explicit exponents in the checker) is:

    k       j=0      j=1      j=2      j=3
    1        1        -1       -1        3
    2        0        -1        1        4
    3        1         1       -1       -1

The (2,0) row entry is a verified zero at the maximal distinct exponent vector, NOT a choosability certificate. In that clean path the members of each block are true twins, so any nonzero coefficient has distinct exponents within the block (polynomial antisymmetry). The sum of maximal distinct allowable exponents is exactly the polynomial degree. Thus every permitted candidate is a within-block permutation of the indicated zero target; no AT certificate exists at that base. No claim of actual non-list-colourability follows.

For even k>=2 use base k=2, expanding a pair-pair join inside the gap. For odd k>=3 use base k=3 in the same way. Base k=1 is separate; inserting between a triple and a pair is NOT justified by the identity. Consequently the path is d1-choosable at EVERY odd k and EVERY k with j>=1. This is the central parity/contamination alternative.

## 3. Forest theorem: shortest-cycle contradiction

Suppose the intersection graph has a cycle. Take a shortest cycle, so it has no chord in the FULL intersection graph. Its nodes are distinct K7s C_0,...,C_(m-1), m>=3, and its edge-blocks are S_i=C_i intersect C_(i+1) (indices modulo m). Six-overlap pairs are isolated and cannot occur. The S_i are disjoint and each belongs to exactly its two endpoint cliques. Their sizes are two or three, and no two size-three blocks are consecutive. In the union of the shared blocks, consecutive blocks are completely joined. Nonconsecutive blocks have no edges incident to any size-two block, because its vertices are degree-saturated inside its two K7s. Each vertex of a size-three block has exactly ten neighbours in its own two-clique union, hence at most ONE extra neighbour anywhere else. Thus all extra edges among the nonconsecutive shared blocks are between triples and form a matching on the actual vertices.

A private vertex of a cycle clique means one outside its two incident overlap blocks. Chordlessness and the no-third-membership assertion ensure it belongs to no other cycle clique. Such private vertices are adjacent to all vertices of the incident two shared blocks, and to no other size-two block. Additional contacts to nonincident triple blocks are possible, and explicitly handled below. Each clique incident to a triple has exactly two private vertices; each clique incident to two pairs has three.

Let t count the size-three blocks on the cycle.

### Case A: t=0 or t=1

Retain all pair blocks and any two vertices of the possible triple, obtaining an induced doubled ring. For even m use ring certificate 1. For odd m include two private vertices of one clique, choosing a clique incident to the triple if t=1. These form an ear K2, adjacent exactly to the two consecutive retained blocks of their clique. There are no other contacts to retained pair blocks by saturation and no nonincident triple in this case. Use ring certificate 2. Contradiction.

### Case B: t=2

Let a,b>=1 be the counts of pair blocks in the two gaps between the triples. Let j be the number of extra edges between the triples.

If j>=1 and max(a,b)>=3, take the path of shared blocks along the OTHER gap, including one pair block before its first triple and one pair block after its second triple. This omits at least one cycle block, so the endpoints do not share a clique; it is exactly the path in section 2, with k the other gap and j extra matching edges. Its d1 certificate contradicts criticality.

If one gap has length one, j must be zero. Indeed the intervening overlap pair lies in one private K4 of each three-overlap union. Each vertex of the second triple is outside the first three-overlap union and adjacent to both vertices of that intervening pair. The previous two-contact theorem forbids any additional contact to the first union, in particular to its triple. This handles the possible small gaps (1,1),(1,2) and is valid also for larger other gaps.

Thus the only case j>=1 not already excluded has a=b=2 (m=6). Remove one vertex from each triple so that at most one of their matching edges survives: if j>=2 remove endpoints of two different matching edges, if j=1 remove one endpoint of it. The retained graph is a doubled six-ring, with zero or one extra edge between opposite pairs. Ring certificate 1 or 3 applies.

It remains to handle j=0. For even m just retain two vertices per triple and use the even ring. For odd m, choose one of the two cycle cliques incident to the first triple. Each has a distinct pair of private vertices. The other triple has at most three extra edges TOTAL, so at least one of these two private pairs receives at most one such edge. Choose that pair as the ear; if it receives an edge from the other triple, omit its endpoint when retaining two vertices of that triple. Retain any two of the first triple, which is incident to the ear clique. There is no inter-triple extra edge. Hence the induced graph is exactly the odd doubled ring with ear K2. Contradiction.

### Case C: t>=3

For any consecutive two triples in cyclic order, let k>=1 be the number of pair blocks in their gap. Take the path including one preceding and one following pair, as in Case B. Because at least one other triple is omitted, this is an induced path of blocks, with only the possible extra matching between the two triples. The path theorem forces k EVEN (thus >=2) and the extra matching EMPTY. This holds for every consecutive triple pair.

If t>=4, take THREE consecutive triples in cyclic order and the path from one pair before the first to one pair after the third. At least the fourth triple is omitted. Retain all vertices of the outer two triples but only two of the middle triple. The middle retained pair has no extra edges to either outer triple, by the preceding paragraph. All other pair blocks are saturated. The only possible additional edges form a matching between the outer triples. The effective gap length is k_1+1+k_2, which is ODD. This is exactly a certified path of section 2. Contradiction.

If t=3, all triple pairs are consecutive cyclically, so no extra edge exists between them. All three gaps are even, hence m is odd. There are six distinct cycle cliques incident to triples, each with a distinct private pair eligible to be an ear. Each triple can spoil at most one of these six pairs (call a nonincident pair spoiled by a triple if it receives at least two extra edges from that triple; there are at most three extra edges from each triple). Therefore at most three pairs are spoiled. Choose an unspoiled pair. From each nonincident triple omit the endpoint of its at most one edge to this ear pair, if present. Choose any two vertices of the incident triple. All retained shared blocks are pairs, there are no inter-triple extra edges, and the ear has no edges to nonincident retained blocks. Ring certificate 2 gives the contradiction.

This exhausts t. The shortest cycle cannot exist. **The K7 intersection graph is a forest.** The result is all-order and uses no planarity or common rotations in its proof. It is a structural criticality theorem, not an assertion that every abstract labelled overlap forest occurs.

## 4. From forests to a global hitting set: the matching deficiency route

Here are two rigorous positive global selector cases. They use Haxell's independent transversal theorem: a multipartite conflict graph of maximum degree D whose parts all have size >=2D has an independent transversal. This standard imported theorem is not independently reproved; see for example the statement and reference in https://doi.org/10.1016/j.jctb.2025.07.005. We use it only on explicitly constructed disjoint candidate parts, deleting internal edges within each part (only one representative will be selected).

**Perfect matching case.** Suppose each component of the K7 forest has a perfect matching and all overlap sizes are 2 or 3 (exclude six-overlap pairs). Choose one representative of each matched overlap. No selected size-two vertex has a neighbour outside its two matched cliques, by saturation. The matched edges have disjoint endpoint nodes and overlap sets, so these choices do not conflict with any other selected overlap. Each size-three representative has at most one neighbour outside its two matched cliques. The conflict graph on all matched size-three candidate sets therefore has maximum degree <=1 and every part has size three. Haxell supplies simultaneous independent choices; combining them with size-two selections hits every K7. This allows arbitrary external edges and arbitrary numbers of components.

**Deficiency-one pure-pair case.** Suppose every component has only size-two overlaps, contains at least two clique-nodes, and has matching deficiency b-2*nu<=1, where b is the number of nodes and nu its maximum matching size. Perfect-matched components need only saturated representatives. For each deficiency-one tree there exist at least two distinct leaves each of which can be left unmatched by a maximum matching. To prove this, start with a matching exposing one node. If it is internal, follow an alternating path from it: traverse a nonmatching edge, then a matching edge, and continue through a different nonmatching edge whenever the current matched-to node is internal. The graph is a tree, so no vertex repeats; all encountered opposite endpoints are matched since there is only one unmatched node. Eventually the current node is a leaf (cannot stop at an internal vertex). Flipping the path exposes that leaf instead. Starting again from the exposed leaf, take its unique incident edge and continue as before; the new exposed leaf is distinct. All flips preserve size and keep precisely one exposed node.

Each such leaf clique has five private vertices (its sole overlap size is two). The two leaves therefore provide a disjoint ten-vertex candidate part for that tree. Any choice of one candidate can be extended to a hitting set within the tree: use a maximum matching exposing its leaf, select that candidate and one arbitrary saturated representative for each matched overlap. All saturated representatives have no conflicts with each other or with any private selection, since no selected private vertex belongs to a matched clique. They have no external contacts beyond their own two cliques. This does not require absence of cross edges between private vertices; there is only one private selection in each tree.

Across all deficiency-one trees, construct the conflict graph of the ten-vertex candidate parts, retaining only actual edges between distinct parts. Each candidate has six neighbours in its own K7, hence at most five outside it, and conflict degree <=5. The parts have size 10=2*5. Haxell provides one globally independent representative per tree. Extend with the saturated matched representatives as above. This yields a global independent set hitting every K7.

Either case contradicts the hypothesized 11-critical H when H is biplanar (actually no planarity is needed here either): extend the hitter to a maximal independent set J in H. H-J has maximum degree <=10, omega<=6, and chi>=10. Brooks excludes maximum degree <=9, and the published Cranston–Rabern clique theorem at Delta=10 (congruent 1 mod 3) forces omega>=7, contradiction. Therefore a residual H must escape BOTH sufficient conditions. The first-stage I is still conditional on the reported external K8-hitting result; no use of an unverified external computational premise is needed to establish the theorem about H.

## 5. Further consequence of the initial independent set

If choosing I of maximum cardinality among K8-hitting independent sets is permitted, then in any three-overlap K8 pair in original G where I contains a vertex s of the common saturated triangle, at least one entire private K5 shore has NO vertex whose only I-neighbour is s. Otherwise choose one such vertex from each shore, which are anticomplete, and replace s by both. This preserves independence, hits both K8s, and loses no other hit because the K8 pair is isolated. It increases |I|, contradiction. Every vertex of that shore therefore has >=2 I-neighbours and degree <=10 in G-I. At least one of the two residual K7s obtained by removing s consequently cannot be a wholly high or even six-high rich K7. This is a protected exchange, not a claim that arbitrary migration preserves all hits. It is compatible with the forest theorem, but not needed in its proof.

## 6. Limits and next obligation

The result removes cycles from ALL overlap components, including the mixed three-overlap cases not covered by the concurrent palette-tree theorem. The remaining intersection structures are trees of maximum degree three with matching 3-edges, plus singleton K7s and isolated K8-e pairs. No contradiction is yet proved for a tree with several exposed nodes, for interactions involving unmatched mixed trees, or for arbitrary disjoint singleton K7s. The latter already have no overlap cycles, so forest structure alone cannot solve the independent-transversal problem. One cannot assume that private candidate conflicts between components vanish; only saturated overlap representatives have that guarantee.

The first independent set's unique-neighbour fibres, matching-exchange flexibility and biplanar quotient geometry must now be used on these remaining selector obstructions. The algebraic reduction itself did not require those extra constraints. No claim of universal eleven-colourability or elimination of the full Delta<=12 regime. The exact checker is [check_overlap_forest.py](check_overlap_forest.py), commit 35ee5f86d07ad8cbf086ba82f8e776f34331bb21. The join and transversal theorems are imported; independently verifying the inherited palette theorem and the finite case coverage does not constitute an independent proof of those external theorems.
