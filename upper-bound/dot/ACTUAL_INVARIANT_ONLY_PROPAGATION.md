# Propagation of actual exterior color invariants WITHOUT a universal region profile

30 Dec 2026. **New general all-order bridge**. Earlier PARTIAL_PAYMENT_AFFINE_BOOTSTRAP maintained universal list-region profiles. For many criticality-specific constraints (rainbow channel equality, local actual coloring arguments), only actual affine invariant on the proper induced exterior is known. That is ALREADY enough for arbitrary further degree-AT deletion and preservation. No claim of blanket list-reducibility of the original region.

## 1. Actual-invariant-only theorem

Let G be hypothetical minimum non-11-colorable graph of our class (or simply assume proper induced exteriors under consideration 11-colorable). Let H be a proper induced subgraph and w vector on H with actual invariant: for some s, in EVERY proper 11-coloring of H, each color class has w-weight s. w rational or real; work with actual color indicator vectors. Let B⊆H have an AT monomial alpha whose exponents satisfy alpha_i<=f_B(i)−1, f_B(i)=11−d_H(i)+d_B(i). Put J=H−B. Using P_B graph polynomial and c_alpha!=0, define

    T_i = sum_(u∈B) w_u [X^(alpha+e_i−e_u)] P_B / c_alpha.

Then the NEW vector

    w'_z = w_z − sum_(i∈B,z~i) T_i,  z∈J,
    s'=s−sum_(i∈B)T_i

is an actual invariant of J. No condition that w originally comes from ANY full/partial list-payment region, no condition of nonzero rows, signs, rank, high degrees, or size. Multiple alpha's give multiple actual descendants.

Proof. Fix ANY proper 11-coloring of J, lists on B of sizes>=f_B. Every proper B list-coloring extends J to H, so weighted color indicator vector over B is fixed at s*1_palette − sum_(z∈J) w_z indicator(color(z)). Apply the exact AT moment identity of DEGREE_AT_AFFINE_BATCH_MOMENTS to any exact-size list restrictions on B (this identity only needs fixed weighted color vector over all proper B colorings). It gives that constant as sum_i T_i indicator(restricted L(i)). If T_i nonzero and its actual list has an extra color, changing exact subset changes RHS, contradiction. Thus every nonzero T_i row has TIGHT actual list; equivalently exterior colors at its J neighbors all distinct, since f_B=11−d_J(i). Replace each nonzero T_i list indicator by 1_palette−sum_Jneighbor e_color. Rearrange, obtain new invariant formula. All weights with T_i=0 contribute nothing irrespective of slack. Works for all proper J colorings. This reproduces partial-profile exterior propagation, but **no invariant on list assignments of previously deleted vertices required**.

Consequences: can add ANY actual invariants of an exterior derived by criticality-specific list equality, quotient structure, etc., combine them linearly, and propagate through arbitrarily many subsequent singleton/non-Gallai AT steps. A new profile supported only on pairs of deleted internal vertices can inject an exterior neighbor-difference row without having to establish full-payment for that entire patch. Exact class/BK constraints or high-root subsidy that rely only on actual invariant on H also apply. To invoke a theorem requiring universal region payment or actual active-vertex duplicate sensitivity, verify that requirement separately (actual invariant transfer alone not that theorem).

In particular if w has nonzero total, exterior cannot be 10-colorable (unused label weight0), and if J empty s' must zero. If any profile row forces tight list at some B position and actual slack exists in some proper J coloring, contradiction. This gives direct criticality-based payment independent of old universal region proof. As always annihilation (all new weights0) possible, not a universal coloring theorem.

## 2. New exterior difference profiles from actual common-list rigidity

Suppose in EVERY proper 11-coloring of J (J proper induced) two deleted vertices a,b have remaining color lists exactly equal, and their numbers of J-neighbors equal the size of the forbidden label set (no duplicates). Then in every such coloring, for each label c, count of c among N_J(a) equals count among N_J(b). Thus

    w_z = [z adjacent a] − [z adjacent b], s=0

is actual invariant on J. This is immediate and does not require proving e_a−e_b universal list-profile for whole deleted region. By §1 we can propagate this actual invariant through further AT free closure. If J exterior degrees of these deleted vertices lie δ..Δ and a large group of r vertices has identical lists with tight cut degrees, then all their row differences are actual invariants, and GEOMETRIC_BOUNDARY_RANK_FROM_DIFFERENCES proof (basis support + bipartite biplanar cut) applies unchanged.

## 3. Application to repeated annihilation channels

Use ANNIHILATION_BATCH_BYPASS setting: D old partial region, H=G−D, u current10 candidate singleton whose annihilation old w=s indicator(N_H[u]), N_H(u) rainbow in every proper coloring H−u. All degree-batch-eligible vertices current<=11, and in a boundary-preservation-maximal greedy stall, eligible OUTSIDE X all current EXACTLY11 (if <=10 could absorb zero aggregate without erasing w). Consider three eligible u-neighbors a,b,c, with a nonadjacent to both b,c and b,c adjacent (same clique cluster). Suppose two distinct eligible exterior connected components yield induced odd-length paths P_ab and P_ac with all interiors outside X, anticomplete to one another, and no extra edges into the other marked terminals (guaranteed if each component touches exactly one of each relevant neighbor cluster). Each path length>=3. Let S consist of these paths plus b-c edge. Let J=H−(S∪{u}). Fix ANY proper coloring of J.

In S lists (u uncolored), a,b,c lists size>=3: degree in S is2, and they lose u from H current<=11. The path interiors list size>=2. All proper S colorings must give a,b,c DISTINCT labels, since they'd extend J to H−u whose ten u-neighbors forced rainbow. Every terminal list label usable by precolor terminal and greedy from the remaining degree+1 terminals (S−terminal is connected cycle-path and other terminals retain surplus). Hence terminals share palette of at most4 labels (other7 u-neighbors fixed outside S). In particular a,b lists share ≥2 labels.

Fix d in their common list. If a,b can BOTH be colored d with their odd path properly colored, choose c label ≠d such that a-to-c path extends. Given fixed a, an induced path of 2-lists interiors forbids at most ONE endpoint color at c: if first vertex has two choices, greedy path can meet any last label; else follow forced chain, and failure occurs only if entire chain forced and final forced color equals chosen c. Lists ≥2 (may larger, which only helps). Thus c loses at most one path-forbidden color and color d (adjacent b), and has at least3 choices; so S could color with duplicate a,b, contradiction.

Therefore BOTH distinct common labels d,e at a,b are bad equal-endpoint colors for P_ab. The two forced chains from d and e must propagate through EVERY interior vertex, and remain distinct at every step (each list contains both incoming possibilities and no extra, alternatives swap). Consequently EVERY internal list on P_ab is exactly the SAME pair {d,e}. Parity requires odd path length, as assumed. Symmetrically all internal lists on P_ac identical pair. This argument works independently for every exterior coloring J, and labels may vary: equality and exact 2-list sizes are universal. Since each interior originally current11 and has exactly two neighbors within S∪u, each has 9 exterior J neighbors and they are rainbow (list size2 tight).

Thus in J obtain ALL actual exterior difference rows from pairs of interior vertices on EACH path, by §2. If path has length>=7 (>=6 interiors), geometric bipartite cut rank bound ensures at least one difference is nonzero (K6,9 impossible biplanar). More generally any two interiors having different exterior neighborhoods furnish a nonzero actual zero-total invariant. Two paths may each have arbitrarily many vertices; rank can grow linearly with their lengths. This avoids the apparent cancellation of original sum s when absorbing the odd rim+three-spokes batch. The new invariants can be propagated via §1 regardless whether universal affine transfer from that batch had already found them.

Even on shorter paths, if all exterior differences vanish, all those 9-element neighbor sets identical, a severe true-twin-outside structural constraint. Pair paths with same endpoints instead of same single terminal have at most two bad colors per path; see PARTIAL_PORT_GALLAI_BAD_PALETTE and new theta transfer note. Do not assume the above terminal-specific argument applies to two paths both ending at b.

This progress addresses nonzero boundary preservation in a genuinely arbitrary-length family where immediate greedy annihilation is possible, but does not establish unavoidability of such a repeated channel, nor that any retained invariant contradicts arbitrary high graph. Universal bound remains12.
