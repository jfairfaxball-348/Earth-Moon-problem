# One-defect critical deletion board: forced degree8 and movable full candidates

30 Dec 2026. H=K4 original full high graph (or any situation admitting q=1 fixed-high 7+1+1+1+1 partition), lex q then Phi, nonsink q concentrated as in LEXICOGRAPHIC_ONE_DEFECT_REACHABILITY. No-low-K8 needed for a component of maxdegree7 to color by Brooks. This is actual one-defect mobility at arbitrary order, not finite search.

At optimum q=1, S high-free proper7colorable maxdegree8, all four singleton sides except one isolated defect proper. Let v a low endpoint of sole flaw in singleton c. All v's S neighbors are NONOVERLOADED (d_S<=7). Set K=G[S+v]; it is non-7colorable, otherwise full G colors, and Delta(K)<=8. Define J={x in V(K): K−x 7colorable}, nonempty (v in J). Equivalently J is intersection of vertex sets of ALL inclusion-minimal induced non-7colorable subgraphs F of K (8-vertex-critical); no assumption there is only one witness.

## 1. Degree7 deletion-closed intersection forces a degree8 candidate

For x in J with d_K(x)<=7, every critical witness F contains x and hence ALL seven K neighbors of x (minimum degree7 in F; implies d_K(x)=7). Thus N_K(x) subset J. If ALL J vertices degree7, J is a union of connected K components and each is 7-regular, 7colorable by Brooks/no-low-K8. Every F includes all of J and has to lie in one such component because connected and meets J, contradiction. Hence J always contains a degree8 vertex. This is an actual intersection (common deletion candidate), not choosing an arbitrary member of one critical witness.

## 2. Defect v MUST have d_S(v)=8 (not7)

Since deletion-critical singleton v saturated and all other excess>=0, d_S(v)=7 or8. Suppose7. Any saturated S neighbor u (d_S7) sees each singleton at least once: if one had no neighbor, moving u there costs Phi−1, leaves S good and adds no singleton defect (q nonincrease), impossible. Since total d_G(u)<=12, it has at most 2 neighbors of c. Swap v into S, u into c. Phi change = 0 + (d_c(u)−1) −2<=−1. S−u+v colors greedily since v has only6 S-neighbors left; singleton defect at v removed, adding u creates at most1 deletion. Thus q remains <=1, lower Phi contradict. Hence no saturated S-neighbor of v. All degree8 vertices of K are therefore EXISTING S overloads (v degree7, neighbors before<=6). By §1 some overload u lies in J, so K−u proper7colorable. u nonadjacent v by overload shield; exchanging u out to c and v into S costs −1+0=−1 in Phi, q stays<=1 (singleton old defect gone, u adds at most1). Contradiction.

Thus v original d12, d_S=8 and sees all four singleton labels exactly once (including sole conflicting one).

## 3. Every degree8 member of J is a possible defect board position

Take any x in J with d_K(x)=8, x!=v. If nonadjacent v, it is original overload in S, all singleton degrees exactly1, so swap v into S and x into c changes Phi by +1−1=0; S'=K−x colors, singleton c only can gain one defect. Necessarily exactly one (G counterexample). If adjacent v, x has d_S7. As above every singleton degree>=1, d_c(x)<=2. If d_c(x)=1, simultaneous swap would change Phi by +1+0−2=−1, and singleton c after removing v would have no conflict with x at all; impossible. Therefore d_c(x)=2, swap costs +1+1−2=0. After removing v there is exactly one same-label neighbor of x; new sole defect incident x. Again S'=K−x 7colorable by x in J. Fixed highs and all other original R=G−K labels unchanged.

Thus at same lex optimum, ANY degree8 candidate x in common deletion set J can become the singleton defect, with **fixed board K and fixed exterior R**. x is necessarily original d12: if root11 and adjacent v, d_S7 leaves only4 singleton neighbors and all >=1, cannot d_c2; if overload nonadjacent already d12. Its exterior degree exactly4, with exactly one R neighbor in each of the four singleton labels. For EVERY proper4coloring of R (global permutation allowed to align original K4 high colors), these four exterior neighbors of x MUST be rainbow, else choose a missing color for x with K−x proper7coloring on disjoint palette. This is actual universal boundary-color constraint for all degree8 candidates, not just selected original v.

In a proper4coloring of R, any low exterior neighbor y of a degree8 candidate x must see all three OTHER colors in R (else recolor y to duplicate another x-neighbor color); and each pair of the four x-neighbors in respective two-color Kempe subgraph must lie in one component, else swap one component to merge their labels. No claim such links yield a contradiction automatically.

## 4. If no existing overload is common, a necessary nonclique boundary

Suppose J contains NO original S overload. Its degree8 vertices then all lie in {v} union saturated S-neighbors of v. Every vertex in J of degree7 has all K neighbors in J; therefore all K edges from J to outside meet J only in Z=degree8(J). Since J itself cannot be non-7colorable unless it equals one critical witness (then all witnesses equal J), consider two alternatives:
- J non-7colorable: it contains one critical witness and is contained in all, hence equals that witness. All degree8 vertices in it are new v+sat neighbors. Without a clique bound on saturated neighbors this is not yet excluded by KY.
- J 7colorable: any critical F has vertices outside J. If the interface Z is a clique, its separation of J interior and F outside makes a clique separator in F (provided J−Z nonempty). Both proper induced sides 7colorable, clique separator colors align, impossible. More generally by 3connectivity of F, if J−Z nonempty then boundary size >=3. If J−Z empty, J may be a small all-degree8 cluster, not excluded by this argument.

Thus a common-overload-free board cannot be dismissed by simply counting q; need establish a saturated-neighborhood clique property at lex optimum or exploit simultaneous rainbow constraints at many candidates. The pure global-Phi clique proof does not automatically transfer, because low swaps may increase total deletion cost. Our exact shared board orbit opens alternative geometric/high exterior arguments. Universal bound remains12.
