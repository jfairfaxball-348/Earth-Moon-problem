# Global vacancy-support bridge fails even in critical biplanar graphs (at smaller palette)

31 Dec 2026, 04:06 UK. **Explicit negative result on a proposed all-order reachability bridge**, not a proof of 11. No finite-order frontier search or lower-bound search.

## Quantified obligation and proposed bridge

Let G be arbitrary minimum-order edge-maximal biplanar with chi(G)=12 and arbitrary high-induced H, or use an edge-critical spanning F. In trying to turn the exact rank-root allocation (GLOBAL_RANK_COMPONENT_ROOT_ACCOUNTING) into genuine colouring moves, a tempting global bridge is that a singleton vacancy orbit from a degree-11 root must explore a large part of the ORIGINAL graph, possibly every vertex, purely by criticality. Then one could hope to turn small rooted exchange regions into a contradiction at arbitrary order.

The general critical-graph version is false, even with hereditary average degree below the critical chromatic number, and the biplanar version is already false at q=3 for (q+1)-critical graphs. This demonstrates that criticality, sparsity, and two-page topology cannot simply be substituted for a proof of global vacancy reachability. It does NOT refute the special q=11/K9-free/biplanar proposition.

A vacancy state is a proper q-colouring with one vertex omitted. A move transports the omitted vertex across an edge to a neighbor whose colour is unique among the omitted vertex's neighbors. This is the same reversible move as in GLOBAL_VACANCY_STATE_CONSERVATION. No arbitrary global recolouring or additional Kempe switches are included.

## 1. General critical Ore construction with a bounded vacancy-support trap

Fix q>=3. Let B be a (q+1)-critical graph with a vertex z such that some proper q-colouring f of B-z uses every colour at least twice on N_B(z). Split z into two nonadjacent vertices a,b: attach to a the neighbors of colour 0, and to b all remaining neighbors. Keep all other edges of B. Add a fresh clique C of q-1 vertices, complete to both a and b. Thus the other side A is K_(q+1)-ab, on C+a+b. Denote the result by J. This is an Ore composition, but the needed criticality can be proved directly.

Non-q-colourability: in any q-colouring of A, its q-1 clique uses q-1 distinct colours, so a and b must use the SAME remaining colour. Merging them to z then q-colours B, a contradiction.

For deletion of any edge on the split-B side, take a proper q-colouring of B with the corresponding edge deleted. Give both a,b its colour at z, and use the other q-1 colours on C. This colours J minus that edge.

For deletion of any edge on A, use f on B-z, give b colour0 and a any nonzero colour, say1. Their exterior neighbors avoid these colours by construction. The graph A minus any one of its edges permits a proper q-colouring for ANY specified distinct colours at a,b: if a clique edge in C is deleted, give its two ends one common colour, use the q-2 colours other than a,b on C; if ac is deleted, give c the colour of a and give the other q-2 clique vertices the colours other than those of a,b (symmetric for bc). Therefore J-e is q-colourable for every edge. J is (q+1)-edge-critical and also vertex-critical, since every vertex has an incident edge.

Start a vacancy at c in C, with f fixed on B-z, a=1, b=0, and the other q-2 vertices of C using the other q-2 colours. This is a proper q-colouring of J-c. The root has degree exactly q, hence every one of its neighbors is a possible immediate singleton move. Thus all q+1 vertices of A are reachable.

But neither a nor b can EVER transfer a vacancy to the B-z side under these moves: every exterior neighboring colour occurs at least twice among its fixed neighbors in B-z. No vertex of C has an exterior neighbor. By induction along any move sequence, the exterior coloring remains unchanged and no vacancy ever leaves A. The ORIGINAL vertex support of this orbit is exactly q+1 vertices, irrespective of |B|.

## 2. Arbitrarily many vertices, exact density bound, q=11 without biplanarity

We can construct B with the stated property and arbitrary order by elementary Hajós joins, starting from K_(q+1). In each join take an existing edge za, delete it, take a fresh K_(q+1) with edge z'b deleted, identify z,z' and join a to b. This preserves (q+1)-criticality. Proof: any q-colouring of each side with its missing edge forces equality of the edge endpoints, contradicting ab. Deleting ab allows both equalities; deleting an old edge on one side allows its removed edge to retain distinct endpoint colours, while the other side forces equality. Relabel to match z, so ab proper. All edge-deletion colourings exist; vertex-criticality follows.

Maintain a proper q-colouring of B-z. In a new clique side its q non-apex vertices form K_q and receive all q colours, with b having a different colour y from the chosen a's colour x. This maintains properness of the new edge ab. The color multiplicities on N_B(z) change by +1 for every colour except x,y, whose multiplicities remain unchanged. Starting with all counts 1, use omission pairs {0,1},{1,2},{0,2}. Their common intersection is empty, so after these three joins every count is >=2. The operation can be repeated indefinitely without decreasing any count. Repeat the three pairs twice if every color is to have count>=3. Each chosen a exists since counts never go below one.

These graphs and J also satisfy the hereditary density inequality

    (q+1)|W| - 2 e(W) >= q+1     for every nonempty induced W.

For K_(q+1) the left side is s(q+2-s)>=q+1 for 1<=s<=q+1. Induct through the Hajós join. If W meets both lifted operands nontrivially and contains the identified vertex, the potential is the sum of their potentials minus q+1 (the double-counted vertex), plus twice the number of deleted operand edges internal to W, minus twice the indicator that the new ab is internal. If ab is internal in this case, both deleted edges were internal, so the edge correction is nonnegative; if ab is absent it is also nonnegative. If the identified vertex is absent, no vertex subtraction, and edge correction >=-2. Both cases preserve >=q+1. If one operand lift is empty, the result is immediately inherited. This proves the inductive assertion.

For the final Ore composition, lift W to W_A in the original K_(q+1), and W_B in B (identify a,b to z if present). If both a,b are present, there is one net double-counted vertex in |W_A|+|W_B|, and one removed A-edge ab, so potential is sum minus (q+1) plus 2. If exactly one port present, vertex subtraction q+1, and edge correction nonnegative because some B incidences to z can have been removed. If no port present the sum is additive. Empty operand case is inherited; if W consists only of vertices of A this also follows directly. Hence the inequality holds for J, and mad(J)<q+1.

For q=11, J is a 12-critical graph with delta=11, mad<12 and a degree11 vacancy whose complete singleton orbit support consists of exactly twelve original vertices, regardless of the number of Hajós joins. **This graph contains K11 in A, so is NOT biplanar, not clique-cap compliant, and not a lower-bound candidate.** It defeats only a proposed reachability argument using criticality and sparsity alone. No positive claim about the Earth-Moon class follows.

## 3. The biplanar obstruction at q=3, unbounded order

For q=3 take B=M(C_l), the Mycielskian of an odd cycle of length l>=7. It is 4-critical (standard Mycielski preservation of criticality; see [Freie Universität Berlin solutions, Discrete Mathematics I](https://discretemath.imp.fu-berlin.de/DMI-2016/Solutions14.pdf)). The graph has the original cycle vertices o_i, shadows s_i adjacent to o_(i-1),o_(i+1), and apex z adjacent to every shadow. Let f on B-z give original and shadow i the same proper cycle label. Choose labels with all three counts>=2: at l=7 take 0,1,0,2,0,1,2; at larger odd length extend an edge of differently coloured endpoints by two alternating vertices along that edge. This preserves propriety and never decreases any count.

Apply Section1 split and add A=K4-ab. The result J is genuinely biplanar:
- page1: original cycle, split stars from a,b to their disjoint groups of shadows, and K4-ab on a,b,C (the stars attach leaves to a planar K4-ab, and cycle is disjoint there);
- page2: all original-shadow cross edges; these form a disjoint union of cycles (in fact a single 2l-cycle for odd l). All other vertices isolated on this page.

The graph has 2l+4 vertices, 4l+5 edges and minimum degree3. It is edge- and vertex-critical by Section1. The root orbit has support exactly four original vertices, so its reachable fraction tends to zero as l grows, despite criticality and two planar layers. This is not a 12-chromatic family, nor any claim about the actual Earth–Moon bound.

Targeted independent replay of the length7 explicit graph (not an enumeration of candidate graphs): n=18, m=33, delta=3; exhaustive DSATUR on this fixed graph found no 3-colouring, found a 3-colouring after each of the 33 edge and 18 vertex deletions; the specified initial root state is proper; complete singleton-move BFS found 10 states, exactly the four K4-ab vertices as support. This merely audits the already given explicit counterexample to the proposed global bridge.

## Status and implications

This definitively rules out assuming that a singleton vacancy orbit starting at a minimum-degree vertex is large or covers the graph merely from criticality, even strengthened to hereditary density and (at lower palette size) biplanarity. It is compatible with the exact state conservation and rank root accounting: a fixed exterior palette can completely prevent traversing a boundary, even when many rank-power edges and genuine graph paths exist across it.

The theorem does NOT say every choice of initial colouring in these examples has trapped support, and does NOT cover Kempe switches or arbitrary relocation of the colouring. It therefore does not rule out proving that some favourable orbit in every actual q=11 biplanar counterexample produces a repair. A successful route must exploit the forbidden-large-clique and two-page constraints at q=11 together with actual colour constraints, or prove a stronger exchange using all deletion colourings. Do not claim progress on the upper bound from this negative example. No further exploration of the examples is needed.
