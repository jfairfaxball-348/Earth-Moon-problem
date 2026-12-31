# Global vacancy-state conservation: exact charging over ALL deletion colourings

31 Dec 2026 ~02:15 UK. This is a pivot from the pair-essential-cover bridge, not additional local repair tests. **No universal proof of 11 this cycle.** The explicit goal was to make the repeated "where exchanges get stuck" argument into a globally accountable charge rather than multiply counts from different colourings.

## Quantified proof obligation

Suppose G is arbitrary globally minimum-order edge-maximal biplanar non-11-colourable, arbitrary high H. Choose a spanning edge-minimal 12-critical F of G (still vertex-critical, same order). Euler gives at least24 vertices of degree11 in F, and their incident edges are all retained by any spanning critical subgraph when originally degree11. Prove that the total low-vertex deficit cannot be accommodated by globally reachable high-vacancy stopping sites. A tempting bridge is to form a finite graph of all vacancy states, prove a conservation inequality there, and use Euler on the ORIGINAL vertices. The exact conservation below is valid; the tempting transfer of state counting to uniform original vertex counting is NOT automatic and is false for critical graphs in general. No assumptions on the order or high-induced graph in the valid deductions.

## 1. State counts and exact edge bijections

Let N_v be the number of proper colourings F-v with labelled palette [11] (incl all label permutations). Let N_e be the number of proper colourings F-e. All counts positive by criticality. Every F-e colouring gives the two endpoints the same colour, else it colours F. Removing endpoint v gives a bijection with colourings F-v in which e's opposite endpoint has a singleton colour among N_F(v): all 11 colours occur there, and conversely moving that singleton colour onto v creates the defect e.

Thus for e=uv,
    N_e <= min(N_u,N_v);
    sum_{e incident v} N_e = sum_{proper f on F-v} s_v(f),
where s_v(f) counts singleton-colour neighbours. If d(v)=11 every incident N_e=N_v. If d=12 exactly ten singleton colours in every state, so sum N_e=10 N_v. In general with q=d(v)-11,
    max(0,11-q) N_v <= sum N_e <= 11 N_v,
and for q>0 the upper bound is 10 N_v. Equivalently the directed missing-transition charge
    sum_{e incident v} (N_v-N_e) <= 2q N_v.
This identity accounts simultaneously for the valid vacancy transitions in ALL proper deletion colourings, not just a fixed defect. Degree11 components have exactly equal N_v.

## 2. Literal global accounting within colour-group vacancy fibres

Fix a subset T of r=3 or4 labels. A state is (v,f), f proper F-v. Define B to be v plus all vertices with labels in T, and keep the colouring on F-B fixed. This defines a finite fibre of states. B is NOT r-colourable, or we could colour F from disjoint palettes. Every state root v satisfies B-v r-colourable and d_B(v)>=r (every one of the r labels must be seen there). Thus every (r+1)-critical subgraph of B contains all possible state roots. Such a subgraph exists, as B-v r-colourable implies chi(B)<=r+1.

Call v exact if d_B(v)=r; otherwise surplus. From an exact-root state a singleton-colour move is available to every B-neighbour, giving another state in the SAME fibre. Reverse move gives a bijection on states along any exact-to-exact edge, and any exact-to-surplus edge also has a reverse move on the specified subset of surplus states.

For each component C of the exact-root induced graph having states in this fibre, all its vertices have the same number M_C of states. Indeed every edge of C lifts by a bijective singleton vacancy move. Every vertex and incident edge of C belongs to any critical subgraph of B (reachable root, degree r), so C is a Gallai tree. If it contains K_{r+1}, then that clique exhausts the r neighbours of every vertex of it; B's root component is exactly that clique. Otherwise C has max block clique at most r and max degree r. The following elementary sharp bound is useful:
    r |C| - 2e(C) >= (1 - 2/r)|C| + 2   (r=3,4, nonclique-root case).

Proof r=3: K3 blocks are disjoint and their outgoing edges are bridges (two more edges at a triangle vertex would violate degree3). Delete t such triangles, leaving b components on n-3t vertices with block edge/(vertex-1) ratio<=5/4 (bridges and odd cycles length>=5). Contract the triangles and the remainder components; the between-edges form a tree with t+b-1 edges. Hence e(C)<=3t+5/4(n-3t-b)+t+b-1<=4n/3-1. For t=0 the same block ratio gives the bound directly. r=4: likewise K4 blocks disjoint with only outgoing bridges, remaining block ratios<=3/2 (triangles, odd cycles, bridges), so e(C)<=6t+3/2(n-4t-b)+t+b-1<=7n/4-1. Singleton cases also satisfy the displayed bound. This is a count of actual exact-root components of a fixed fibre and is not an original-graph-order enumeration.

Every boundary edge of C leads to a surplus root and supplies M_C transitions. At a surplus root in any state at most r-1 singleton colours exist, hence at most r-1 reverse transitions to all exact states of the fibre. Summing over C with nonclique root component gives
    (1 - 2/r) E_T <= (r-1) H_T,
where E_T counts all exact-root states whose root component in B is NOT K_{r+1} and H_T counts all surplus-root states. This holds after summing all fibres, since outside palette positions and colours are invariant along these transitions. For r=3 or4 the factor is exactly6:
    E_T <= 6 H_T.

## 3. Every low root contributes globally, without choosing finitely many configurations

For any d_F(v)=11 state, its neighbour colours are pairwise distinct. Hereditary biplanar Euler applied to {v} union N_F(v) (12 vertices, at most60 edges, eleven spokes) yields e(F[N(v)])<=49, hence at least six missing pairs. For r=3, any T containing the colours of one missing pair makes the root's B component nonclique (its r neighbours are not a clique). Choosing just six missing pairs, each in nine triples, pairwise intersections have size at most1, so at least54-15=39 distinct label triples have this property. For r=4, each missing pair in36 quadruples, two-pair intersection size at most8; at least216-120=96 quadruples nonclique. The use of inclusion-exclusion is a lower bound, not a disjointness assumption.

For any nonlow root v, in each state at most min(11,q) colours are repeated, q=d_F(v)-11. The group T has surplus exactly when it contains a repeated colour. Number of such T is at most
    h_r(q)=binom(11,r) - binom(11-min(11,q),r)
(with binom(n,r)=0 for n<r).

Thus summing the exact fibre accounting over ALL label subsets yields the genuine global state-count inequalities
    39 sum_{d_F(v)=11} N_v <= 6 sum_{d_F(v)>11} h_3(d_F(v)-11) N_v,
    96 sum_{d_F(v)=11} N_v <= 6 sum_{d_F(v)>11} h_4(d_F(v)-11) N_v.
They use all proper deletion colourings and all roots, not a selected optimum or disjointness of structural witnesses. No BK assumption. These are NOT the desired Euler contradiction, because they charge degree12 as well as higher vertices and use state multiplicities, not unweighted vertex degrees.

## 4. Precisely why the naive transfer to Euler fails

A tempting next step is to make the vacancy-transition measure invariant under every reversible move, while giving each original vertex equal root marginal. Such a measure is constant on each connected component of the full vacancy-state graph, but **there need not be any mixture of these components with uniform root marginals, even for vertex- and edge-critical graphs.**

Explicit conventional Hajós graph H_q: two cliques A,B of order q-1, two vertices a,b adjacent to each other, and a common vertex z. Each of a,z is complete to A and nonadjacent to each other; each of b,z is complete to B and nonadjacent to each other; no further edges. It is the Hajós join of two K_{q+1}. Explicit criticality: a q-colouring would force a=z and b=z by the overlapping K_q cliques, contradicting ab. Use q+1 labels by giving b a new colour, so chi=q+1. On deleting ab, take a=b=z and give each of A,B the other q-1 labels. On deleting an edge of A, its endpoints can share one label, leaving two distinct labels for a,z; choose b=z and B the other q-1 labels. On deleting an edge from a (or z) to A, give its A-endpoint a's (or z's) label, A the other distinct labels, and the other of a,z the label missing on A. Again b=z and B uses its other labels. The B-side cases are symmetric. Thus every edge deletion is q-colourable, and every vertex deletion is too by removing an endpoint of an incident edge. All vertices other than z have degree q and induce a connected graph; z has degree2(q-1). In any full q-colouring with z omitted, A+a and B+b are K_q and a,b have distinct colours. Among z's neighbours, exactly the two colours of a,b are singletons (one each, in opposite cliques); all remaining q-2 colours occur twice. Hence precisely TWO outgoing vacancy moves from each z-state. In any connected vacancy orbit, the low vertices all have the same nonzero number M of states because low-low moves are bijections and the low-induced graph is connected. Each of the 2(q-1) low neighbours of z sends M moves to z. Reversibility gives exactly (q-1)M states centred at z in that orbit. All orbits contain low states, since z-states have two moves. Any invariant mixture has z marginal q-1 times each low marginal. Uniformity is impossible for q>=3.

For q=3 the Hajós graph is even planar. For q=11 this is only a general critical-graph example, not a biplanar candidate (it has K11). It falsifies the proposed uniform-state bridge based only on criticality. No search for a lower-bound graph, controls or finite-order exclusions.

## Status and next direct obligation

The goal was to charge globally all low vacancy roots using actual criticality, rather than add casewise repair criteria. The fibre inequality is rigorously global and fixes the double-counting defect of summing separate reachability claims, but it has not forced a contradiction for arbitrary G/H. Need a charge which (i) handles original degree12 vertices WITHOUT pricing them as high, likely the actual Cranston–Rabern cross-group exchange mechanism or known BK input, and (ii) genuinely bounds ORIGINAL vertex excess rather than arbitrary multiplicity of colourings. The explicit invariant-measure obstruction warns not to assume the latter. If this global state route cannot satisfy both, pivot instead of polishing restrictions. Universal upper bound remains12.