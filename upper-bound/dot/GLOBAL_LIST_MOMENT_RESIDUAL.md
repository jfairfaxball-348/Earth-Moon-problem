# Global list-moment residual and the high-sector counting barrier

31 December 2026, ~21:38 UK. Direct all-order follow-up to GLOBAL_FACE_PROJECTION_HIGH_WRAP_TRANSFER.md. **Universal upper bound still 12.** Work from arbitrary minimum-order edge-maximal biplanar non-11-colourable G, no size or degree bound. Sections 1–4 unconditional; Section 5's face-seed orientation extension only needs H (or H-root) to contain an edge, as ensured for a low root by the repo's BK premise.

## 1. Actual all-order obligation

The earlier root-by-root ordinary colour-gradient transfers end only at original high vertices after face-band projection. Can one annihilate every high current using actual lists after fixing the high colouring, while retaining a nonzero root derivative, rather than adding capacities across unrelated orientation pairs? The present argument obtains an exact necessary low-degree polynomial residual at every suitable original root, and proves matching/colour-budget restrictions on that residual. It also falsifies a tempting generic high-sector counting step. It does not establish the universal simultaneous capacity contradiction.

## 2. List-moment projection makes high currents vanish IDENTICALLY

Let U be all original degree11/12 vertices, L the degree11 vertices, H the original degree>=13 vertices. Let u be a degree11 root with at least one neighbor in U, so it has at most ten high neighbors. Fix ANY proper G-u colouring f. Set high variables to f(H) and for every original low v let A_v be its allowed palette after excluding colors of its high neighbors. Every A_v is nonempty (by the assumption on u, and f at other low vertices).

Use the exact ordinary ring colour-gradient identity from GLOBAL_COLOUR_GRADIENT_CURRENTS:
    D_v=(1/11)R(x_v partial_v P_G),
    D_v=div(J)_v,
    sum_v D_v=0.
Here J_e is supported only on assignments where e is the unique conflict. Now restrict every low variable to its list A_v (including u). All high-high and high-low conflicts are absent by construction, so J_e=0 for every high-incident edge on this entire list product, and D_h=0 IDENTICALLY for h in H. This does not require choosing a compatible vacancy move or conditioning on a random colouring. Thus sum_{v in U} D_v=0 on this grid.

For each v in U put delta_v=d_G(v)-11 (0 or 1). D_v is a polynomial of self-variable degree <=delta_v in the ordinary grid, since the omitted star on a proper deletion colouring is (x_v^11-1) times the extra-occurrences polynomial of degree delta_v. At degree11 u, D_u=+/- F_u=+/- canonical P_(G-u) is independent of x_u and nonzero on f.

On the list A_v, use the unique univariate interpolant of degree <|A_v|, and let pi_v discard coefficients of self-degree <=delta_v. Equivalently use the quotient of functions on A_v by polynomials of degree <=delta_v; identify with the remaining high-band interpolant coefficients. If |A_v|<=delta_v+1 this projection is zero. Each such map is a tensor-coordinate linear map, not multiplication or a ring homomorphism.

Fix any x_u in A_u (D_u independent of this choice) and apply the product of these projections over ALL v in U-u to sum D_v=0. Every D_v with v!=u is killed by its own projection. Hence the exact high-current elimination obligation is

    (product_{v in U-u} pi_v) F_u restricted to f(H) and lists = 0.   (A)

In contrast F_u itself is nonzero on the list grid by f. A nonzero image would prove an actual contradiction to uncolourability. We have not proved such nonzero image. This is stronger than using the ordinary face-band projection without restriction, which leaves the high currents intact. No count of hypothetical independent vacancy states is used.

## 3. Exact unavoidable residual, in one polynomial and one actual deletion colouring

Choose ANY inclusion-maximal set S subset U-u with nonzero projected F_u using the list maps of Section2. Such an S exists (empty set works). Equation (A) guarantees T=(U-u)-S is nonempty. By maximality, projection at each remaining v in T kills the residual. Take a nonzero coefficient slice on the projected coordinates S. It gives a SINGLE nonzero polynomial B_T on the actual list grid A_T whose interpolant satisfies

    deg_{x_v} B_T <= min(delta_v, |A_v|-1) for every v in T.

This polynomial vanishes on every improper assignment of G[T]: an improper retained edge makes F_u identically zero for ALL assignments of the projected variables, so linear projection preserves that zero. There is additional genuine criticality support: N(u) is rainbow in EVERY proper G-u colouring because u has degree11. Hence B_T vanishes whenever two retained vertices of N(u) have equal colours, or a retained neighbor of u has the label of an adjacent high vertex of u in the fixed f(H). Choose any f_T where B_T!=0. Since the residual was obtained by linear projections/slices of actual F_u, nonzero at f_T implies at least one actual proper G-u colouring extending these retained labels and f(H). Thus the residual is genuine, not a hypothetical isolated list assignment or incompatible root states.

Let C_u be the label set used by N(u) intersect H under f(H); these labels are all distinct. Define the simple graph J on T as the union of (i) all original G[T] edges and (ii) virtual edges between ANY two T-members of N(u), where the rainbow property demands inequality. Call a J-edge vw strong when

    |A_v intersect A_w| >= delta_v+delta_w+1.

**Theorem.** The nonzero residual has the simultaneous factorization constraint

    product_{strong vw}(x_v-x_w)
      * product_{v in T intersect N(u)} product_{c in A_v intersect C_u}(x_v-c)
           divides B_T in C[x_v : v in T].

Consequently at EVERY residual vertex,

    d_strong(v) + 1_{v adjacent u} |A_v intersect C_u| <= delta_v.   (B)

Proof: on the diagonal x_v=x_w=t the polynomial degree in t is at most delta_v+delta_w. It is zero for all t in the common list (either actual or virtual adjacency), at every assignment of other list variables. Strong-edge size and univariate root count show the diagonal polynomial is identically zero at every exterior assignment. Its coefficients in the other variables have individual degree < their list cardinalities, so they vanish identically as polynomials (product interpolation). Hence x_v-x_w divides. The unary factors follow from the same interpolation argument at each forbidden high-neighbor-of-u label. These distinct linear factors are irreducible and pairwise nonassociate; in the polynomial UFD their product divides. Degree at each vertex gives (B). Applies even to tiny lists by use of unique interpolants.

In particular all strong edges among T form a matching of degree12 vertices; every residual original degree11 vertex is isolated in the strong graph. At a degree12 residual vertex a strong edge consumes its only degree budget and forbids any unary rainbow factor. This conclusion is simultaneous for original and virtual constraints at arbitrarily many sites, not a collection of independent local sufficient repairs.

## 4. Global high-contact costs and unavoidable scope

Write k_v=|N(v) intersect H| (not the number of distinct colors). A_v has >=11-k_v labels. Thus every weak J-edge vw must satisfy

    k_v+k_w >= 11-delta_v-delta_w >=9.

Every weak edge therefore meets a vertex with at least FIVE high neighbors. Among residual vertices with <=4 high contacts, the original-edge plus virtual-edge graph is a matching of original degree12 vertices and isolated degree11 vertices. Moreover by (B), for a residual neighbor v of u, since C_u has exactly k_u distinct labels,

    k_v >= k_u-delta_v

(and if v is incident to a strong edge the right-hand side increases by one). So any high-color-rich root forces large high contact at each surviving low neighbor of its residual, even when those high labels are supplied by different physical vertices. If all retained neighbors of u have large overlap lists, at most TWO may be retained (one strong pair of degree12), and if one is degree11 there can be only one. This last restriction is conditional on their overlap and does not assert T must contain a neighbor of u.

There is a genuine arbitrary-order structural count: let Z be original degree11 vertices with all eleven neighbors high. Bipartite biplanar edge counting on Z union H gives 11|Z|<=4(|Z|+|H|)-8 (when the union has >=3 vertices), hence |Z|<=(4/7)|H| <= (4/7)Q. Euler L-Q>=24 implies at least L-(4/7)Q >=24+(3/7)Q original roots have a low neighbor and satisfy the list-moment residual theorem for EVERY proper deletion colouring f. Likewise define B0 as low vertices whose list could be too small for any moment projection: degree11 requires >=10 high contacts, and degree12 >=9. The same count gives 6|B0 intersect L|+5|B0-degree12|<=4|H|-8, provided B0 nonempty. This bounds sites at which the local quotient vanishes from insufficient list size, without assuming high contacts are disjoint.

**Limitation:** T may consist of one vertex, even a distant original degree12 vertex with no high contacts. A matching/isolated residual need not be absent. The counting cost controls weak edges and too-small lists, not a nonempty residual with no edges. In particular do NOT count one separate T per root as distinct paid regions, or claim (B) proves universal reducibility. A new all-order step must exclude that singleton/edgeless residual or link all root residuals to one common high degree budget. This is the actual remaining bridge.

## 5. Extend the orientation transfer to every original low vertex, and to arbitrarily high target degrees when an exterior high anchor exists

There is a simpler coefficient proof of the previous face-projection orientation theorem not requiring first derivatives. Take ANY original vertex v such that H minus {v} has an edge. Fix a proper G-v coloring; use the completed-page face propagation from that high edge to project F_v retaining exponents >=2 on every other original degree11/12 vertex. The result is nonzero by the previous projection lemma. Write d(v)=11b+r (0<=r<=10), and set the residue at v equal to r. The coefficient of x_v^d(v) in the original unrestricted P_G is exactly +/- P_(G-v) (every incident edge chosen toward v). Thus for a suitable residue monomial on other vertices, the sum of the coefficients of terms with z_v^b evaluated at all other z=1 is nonzero. Since C_a(1)=0 there is another signed nonzero group with smaller z_v exponent. Choose an actual orientation from each group. One has ALL edges entering v; the other has indegree at least eleven smaller. No other original low vertex changes its wrap (a>=2,d<=12). Their disagreement flow thus has 11 or more edge-disjoint paths from high endpoints toward v. In particular applies to EVERY original degree12 vertex as well as degree11 (with one preserved incident edge at degree12). For high v the degree is arbitrary; as long as an H-v edge anchors propagation, this gives purely high wrap changes with v a sink. Applying to all low roots uses the assumed H-edge, conditional on BK as before. This enlarges actual all-order transfer constraints, but does not synchronize different target vertices.

### Why one high vertex cannot be charged once per nonzero root-sector projection

The tempting missing lemma is that a high D_h with q_h=d(h)-12 could supply imbalance in at most q_h different singly-deficient low residue sectors. It is FALSE even for the completely vertex-critical 12-chromatic abstract join K9 + C5, which is explicitly NOT biplanar (not a lower-bound search). All five cycle vertices have degree11 and every clique vertex has degree13, q=1. For any cycle root u, fix the nine distinct clique colors in a proper deletion colouring; every other low vertex has those fixed nine neighbors, so the ordinary face-projection lemma (no face geometry needed here) makes F_u nonzero at a residue with a_u=0 and other low exponents>=2. In that single sector all other low D_v vanish and sum D_v=0 forces some high D_h to have nonzero projection. But the graph automorphism group is transitive on the nine highs while fixing the cycle, and transitive on cycle vertices while fixing the highs. Relabeling variables takes each normalized polynomial to the corresponding polynomial up to a common sign. Therefore EVERY high D_h has nonzero projections in ALL FIVE of the distinct deficient-root sectors although q_h=1. This exact argument is no finite enumeration and disproves generic counting of algebraic sectors. Here Q=9>L=5 as the Euler budget would forbid, so it does not rule out a geometry-specific joint capacity argument.

## 6. Negative audit of a simultaneous-rainbow antisymmetrization shortcut

In the worst isolated-root case, suppose R is independent with mutually disjoint 11-vertex neighbor blocks, all original nonhigh. One might try to force all R simultaneously rainbow by antisymmetrizing P_(G-R) in each disjoint block (star factors symmetric in those blocks). This preserves multi-degree caps and keeps high variables untouched, but fails the reason the face-band theorem worked: a nonzero canonical ALTERNATING polynomial in eleven variables of individual degree<=10 is exactly a Vandermonde times an exterior coefficient. In each monomial it has all eleven distinct exponents 0,...,10. Hence high-band >=2 on ALL other original low vertices annihilates it, automatically. More generally even in a small rainbow seed of <=11 vertices, Vandermonde is supported on proper assignments of any underlying graph and evaluated nonzero at rainbow assignments, while every monomial has at least one exponent zero. Thus support-only arbitrary evaluation recovery from an all-positive simultaneous projection on a rainbow seed is false. This identifies a genuine algebraic barrier to seeding projection without an exterior anchor, not evidence against the actual critical graph. Do not keep polishing independent local seed rules without accounting for the global residual.

**Next all-order target:** exploit the EXACT common list-residual divisibility (B) and twin constraints for all original roots to eliminate or globally charge the edgeless/matching residual alternative; or find a compatible multi-root orientation transfer with one high wrap budget, using more than sector counts/blanket antisymmetrization. If the bridge stalls, pivot. No universal colouring proof yet.
