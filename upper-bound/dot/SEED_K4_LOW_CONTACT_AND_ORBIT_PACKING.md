# Saturated K4 contact locks and independent vacancy orbit packing

30 Dec 2026 12:32 UTC. Extends [SATURATED_SEED_CLIQUE_ORBIT](SATURATED_SEED_CLIQUE_ORBIT.md). Arbitrary-order statements, concentrating on the new Δ13 residual obstruction; does NOT establish universal 11-colorability.

Use s=3 proper selected sets S maximizing weight, then minimizing internal e(S), high weight 1+epsilon, low weight1, 0<epsilon<1. Every residual vertex has at least one neighbor of each selected color. A high with exactly three selected neighbors is saturated and lies in all-high clique K4 with other three selected, no member adjacent to exterior selected vertices. All such exchanges retain optimum. With maxdegree13, these are exactly the residual degree10 vertices, i.e. all failures of BK9 cap.

## 1. Full clique-color flexibility and contact locks

Let B be a saturated K4 with omitted v. All permutations of the three colors on B−v are feasible without exterior selected conflicts and preserve weight and e(S). Any member can be omitted by the orbit. Fix z∉B adjacent to B. It MUST currently be residual: no member has an exterior selected neighbor. Write t=|N(z)∩B|.

If 1≤t≤3, then z sees each of the three selected colors OUTSIDE B. To prove: for arbitrary color j, arrange a nonneighbor in B to carry j (possible since z not universal). z is still residual, and has no j-neighbor within B, so maximal total weight forces external j-neighbor. Outside B coloring fixed. This is simultaneous for all three labels. Hence in original state

    d_R(z) ≤ d_G(z) − 3 − |N(z)∩(B−v)|  (partial contact).

For universal z (t=4), if z sees no outside-B selected neighbor of label j, its unique j-blocker is the selected j member of B. The universal neighbors missing exterior j form a clique: if two nonadjacent, swap out that one high blocker and insert both in j; their weight each>=1 and sum>1+epsilon. Also all non-universal neighbors of B have every exterior label, so cannot occur in this class. Each such clique among universal neighbors has size<=4 (no K9 with B). All universal neighbors having at most ONE total exterior selected contact are pairwise adjacent, since each lacks at least two of three outside labels and any two such missing-label sets intersect.

In Δ13, if a hypothetical residual 9-critical witness F contains d_F(v)=10, it contains EVERY exterior neighbor of v (all ten outside B), each with residual degree>=8. For partial-contact low neighbors:
- original degree11 must have t=1 (as adjacent v, if t>=2 then residual<=7);
- original degree12 must have t<=2 (t=3 implies residual<=7);
- for original degree11,t=1 or degree12,t=2, their residual degree is exactly8, and all their residual neighbors lie in F; they are in the degree8 Gallai forest of F.
Universal low neighbors of v must have at most one exterior selected contact (zero for original degree11) to remain degree>=8. By above they form a clique of size<=4. Therefore every such witness v has at least six outside neighbors that are partial-contact lows or original highs. This narrows actual support at arbitrary order.

Moreover distinct saturated-high K4 selected triples are either equal or disjoint: sharing selected vertex implies that vertex's entire selected neighborhood (exact other two) fixes triple. For any given selected triple, all associated saturated vacancies form a clique, by common singleton blocker weight exchange. Thus bad-high clusters are actual cliques size4..8 with disjoint selected triples; each cluster can choose any three of its members as selected, independently of outside selected if considered singly. This is not automatic simultaneous selection across different clusters: their unselected members may have edges.

## 2. Packing orbits of independent saturated vertices (all s and weights)

Return general s, positive weights, global optimum max selected weight then min e(S). As in SATURATED_SEED_CLIQUE_ORBIT, every equal-weight singleton swap from a saturated v preserves optimum and moves vacancy to another saturated vertex.

**Two-vacancy lemma.** If v,w are nonadjacent saturated residual vertices in an optimum, and v swaps with its same-weight unique blocker u in color j, then u is NONadjacent w. Otherwise w loses its unique j-neighbor and gains no j-neighbor (v nonadjacent w), so w could be inserted, contradicting global weight maximum. Hence w remains saturated and nonadjacent the new vacancy u. This works for different weights of v,w, and any s.

Let initial independent set A of saturated residual vertices. For each a∈A define O_a its complete one-vacancy orbit, moving only its own vacancy by equal-weight singleton swaps. Every O_a is connected and Gallai list-critical as in prior file. For a≠b, O_a and O_b are DISJOINT AND ANTICOMPLETE. Proof:
- keeping b vacant and moving a along arbitrary valid sequence, two-vacancy lemma gives all O_a vertices nonadjacent b; O_a cannot contain b (initially unselected other vacancy).
- take any valid one-vacancy path b=b0,b1,...,bt in O_b, with its swaps and labels. Inductively assume O_a anticomplete all b_i through i=j−1. Then b_j is outside O_a, being adjacent b_(j−1). First realize any a'∈O_a by its path. Since all earlier b_i are anticomplete to O_a, their selected-neighbor labels are unaffected, so same b path is legal through step j; b_j is selected with unchanged label before it is swapped (outside O_a). Applying two-vacancy lemma at step j proves b_j nonadjacent a'. This is for any a' and any b path. Thus mutual anticompleteness; disjointness follows as above along path. (Singleton orbit disjoint directly.)
- Consequently ALL orbit-specific vacancy paths commute across different O_a: no cross edges or vertex overlap. One can choose arbitrary vacancy representative x_a∈O_a in every orbit SIMULTANEOUSLY, all resulting states global optima.

No size bound on A or orbits. This exactly separates otherwise overlapping exchange processes for independent starting saturated vertices. It applies equally to high orbit K4s for independent bad highs, and to low Gallai orbits with high anchors. It does not assert arbitrary adjacent starting vacancies separate.

## 3. Actual high-repair hyperconstraints from low vacancy choices

Specialize to s=3, high weight>low, maxdegree13. Choose independent A of saturated LOW residual vertices, then pack their anticomplete low orbits O_a by §2. Fix the selected high classes and all exterior low memberships/colors; each orbit has exactly one vacancy and every other member selected, movable without exterior conflict. High vertices stay selected/unselected throughout. All states continue to dominate every residual vertex in each seed color.

For an unselected high h, saturation iff it has exactly THREE selected HIGH neighbors (one per label) and ZERO selected low neighbors (all singleton blockers must have weight at least high). Thus:
- if h has a fixed selected low neighbor, cannot saturate;
- if h contacts two distinct vertices of a movable orbit, cannot saturate (at least one selected);
- if it has fewer or more than three selected high neighbors, cannot saturate (fewer case follows from singleton weight rule);
- otherwise, if it contacts each of a nonempty family of orbits in exactly one vertex p_a(h), and no other fixed selected low vertex, h saturates exactly for the product event x_a=p_a(h) for all those orbits.
- If it contacts no movable orbit and has exactly three high seed neighbors, no fixed low selected neighbor, it is an unavoidable saturation for this product family only.

Therefore avoiding every variable bad high is a **finite-domain constraint system of arbitrary order**, each constraint forbids exactly ONE tuple on its participating orbits. It arises from actual proper seed exchanges, not just incidence relaxation. Independent uniformly random choices have event probability product 1/|O_a|. Sufficient simultaneous repair criteria: union bound <1; or assign each constraint to one of its incident orbits such that no orbit assigned more than |O_a|−1 constraints (then choose vacancy avoiding all its assigned terminal positions). Assignment exists by capacitated Hall: every subfamily T of constraints has |T|≤sum_{a touching T}(|O_a|−1). Count distinct forbidden positions may improve the matching sufficient bound. Can also use standard variable LLL where appropriate. These are global all-order sufficient criteria, not yet guaranteed for arbitrary G.

Choose optimum in addition to MINIMIZE number of saturated highs. For any product family, current # variable saturated highs cannot exceed the sum of those event probabilities (otherwise random averaging contradicts tertiary optimum). For just one orbit O, if at initial vacancy a there are r>0 saturated high neighbors, all have exclusive contact to a within O. At EVERY vacancy x in O there must be at least r high vertices with exclusive contact x, exactly three high seed neighbors and no fixed selected low neighbor. Distinct x require distinct high vertices. Thus |O|*r such potential saturation terminals forced. In particular if a degree11 root adjacent a critical d_F=10 high v then a has residual degree8, hence saturated and eligible for this orbit mechanism. This translates arbitrary length root relocation into a precise terminal supply inequality. Potential saturation terminals all belong to saturated high K4 clusters in the state where they saturate.

## Open

Need force root orbits touching all saturated bad high clusters (or peel them away from residual 8-core) and prove Hall/LLL/event bound or supply contradiction globally. Some K4s may have no such degree11 neighbors; singleton low orbits with three distinct high anchors have no vacancy choice. No claim of occurrence or full Δ13 proof. But disjointness theorem and actual product constraints hold for arbitrarily many starts and arbitrarily large orbits. Universal Earth–Moon bound remains12.
