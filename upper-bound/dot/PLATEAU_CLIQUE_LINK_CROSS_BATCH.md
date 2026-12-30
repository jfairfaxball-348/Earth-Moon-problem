# Two clique links at a plateau root: only Gallai joins avoid an affine batch

30 Dec 2026. Complements PLATEAU_ROOT_INDEPENDENT_FACE_SEED's only clean edge-disjoint long-link exception 5+6 with both links cliques. Uses actual root invariant and degree-AT batches, not graph-order enumeration. Let x original degree11, all neighbors original degree12 (interior exact plateau root with no other roots adjacent in the intended application), and N(x) partitioned into cliques A size5, B size6 corresponding to disjoint page links. Then after deleting x, H=G−x, all N(x) current11, actual invariant w=indicator N(x), s=1 because N(x) rainbow in every H coloring.

## 1. NonGallai cross join gives immediate NONZERO-total affine continuation

If any cross vertex a has >=2 neighbors and >=1 nonneighbor in the other clique, it and two neighbors plus one nonneighbor in other clique induce diamond (K4 minus one edge). If all cross degrees<=1 and >=2 cross edges, two matched pairs plus two clique edges induce C4. Both configurations yield exact AT batch with degree-list caps:
- even C4 with uniform old w=1, all alpha1, moments T_i=1/2, sumT=2, new total−1.
- diamond label positions 0,1 the common edge, 2,3 independent tips; choose alpha=(2,1,1,1), signed coefficient1 under edge orientation 01,02,03,12,13. Numerator coefficient transfers (0,0,1,1), sum2, new total−1. All caps valid at current11. Symmetric alpha also works. This is direct polynomial expansion (independent V8 expansion confirmed both choices).

If neither pattern occurs, cross edges are either single edge/none, OR some vertex is complete to opposite clique (since any vertex with >=2 cross contacts must be complete). Complete a∈A to B gives x+a+B all-low K8, impossible. Thus possible universal cross hub b∈B complete to A. Every a then already has b neighbor, no other cross neighbor unless it becomes degree>=2 but not complete, diamond. No second such universal b (same reason or lowK8). Hence EXACTLY pure universal b-to-A star. These exhaust the no-batch possibilities. Therefore any cross arrangement except three explicit Gallai forms (none, single bridge, full star from one hub b) permits arbitrary-size partial affine continuation through this 4-vertex batch and nonzero total, subject to later unavoidability. This is a useful bridge for remaining 5+6 seed exception.

The necessity can also be checked via rainbow nonedge budget: a cross nonedge ab has d_B(a)+d_A(b) common neighbors, <=2. No need that stronger restriction for batch proof.

## 2. Full star gives immediate quotient activation of whole two-clique interface

For pure star b∈B complete to A, x,b common neighbors all TEN other N(x)=A∪(B−b), two anticomplete K5s. Choose ANY a∈A,c∈B−b (independent) and merge. Force-delete x (one duplicate), b (lost x and one duplicate), then all eight other common neighbors (each lost x and b, original d12). This is a GUARANTEED valid quotient deletion of ten originals even before further peeling, with both hubs high-free in exact plateau case. It does not require restore arbitrary original D beyond standard quotient rule. Earlier min-defect repair only demanded one common independent pair; here ten-common interface forces strong initial region and many choices.

Sufficient TWO-PAGE link case (edge-disjoint spokes):
- Suppose b has at least one A-contact on EACH page; choose a with b-a edge in B's page, a'≠a with b-a' edge in A's page.
- Suppose b has a B−b contact c in A's page.
Then in B's page ports a,c link through b,x (x-b in B page, c-x there); A's page a-x-a'-b-c links ports, with interiors deleted. Hence biplanar quotient smaller and pays immediately (restore deleted); no high assumptions beyond initial lows. If contact distribution degenerate, do NOT assert path exists. For example all b-A contacts in A page can form planar bipyramid over A link, with A's complement-five-cycle on B page disconnected from B within initial deleted region. However every internal A edge on B page with both endpoints deleted has a face apex outside that local subgraph; if neighbor plateau degree12, such apex original low, so can activate whenever two endpoints lost. Need extend through these new plateau components or high barriers.

## 3. Remaining zero/bridge cases

If N(x)=A+B or A,B joined by one bridge, the initial eligible neighborhood is exactly a Gallai forest, so degree-list alone cannot absorb it. Root x invariant still exists and any nonadjacent pair a,c in distinct large clique clusters may be identified, but these two cliques have no common low hub as in full star, so ordinary threshold may not start beyond x. Broader actual invariant propagation, pair quotient with degree-list outside contacts, and geometric next-shell activation remain needed. Do not present this last tiny list of structural cases as proof of occurrence of a reducing quotient. The point is that arbitrary cross graphs within the exceptional two clique links collapse to concrete all-order alternatives (affine start, strong ten-original initial quotient, or genuinely Gallai lock). Universal upper bound stays12.
