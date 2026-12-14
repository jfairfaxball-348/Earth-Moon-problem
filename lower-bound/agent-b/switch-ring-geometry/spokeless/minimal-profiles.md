# One old factor-critical core suffices for the minimum-switch search

This reduces **minimum-order drawable spokeless switches**, not the number of labelled combinatorial switches. It uses the Gallai–Edmonds structure theorem, the usual matching-colour relation for independence number two, and the existing degree/edge constraints. It neither assumes nor asserts that any remaining profile has a split.

## Deletion

Use H for the complement off x. If a nonanchor old vertex is covered by every maximum matching of H, deleting it drops the matching number by exactly one: it cannot remain the same by hypothesis, and removing the matched edge decreases it by at most one. The deletion preserves triangle-free complement, the two adjacent anchors, the star off them, and the absence of certified spokes or K9 (all are hereditary on the remaining marked graph). It also preserves biplanarity if present. Thus in a minimum-order **biplanar** spokeless switch, every old nonanchor is exposed by some maximum matching of H.

Let D be the exposed vertices, A their neighbours outside D, and C everything else. Gallai–Edmonds gives that all components of H[D] are factor-critical, H[C] has a perfect matching, and A is a Tutte–Berge barrier. Both A and C are subsets of the two anchors. Hence C is empty: if it is a singleton it cannot have a perfect matching, and if it is the pair, their H-edge is absent. Therefore H−A consists exclusively of odd factor-critical components. A nontrivial, connected, triangle-free factor-critical component has at least five vertices and is nonbipartite (a bipartite component with two nonempty parts cannot have perfect matchings after deletions in both different parts). With s=|A|, the count of these odd components, **including singleton components**, equals s+19−n.

## Exact profile filter

Every component order m gives the ordinary lower bound on its independence number from R(3,2)=3, R(3,3)=6, R(3,4)=9 and R(3,5)=14. Since the components are anticomplete in H−A, their lower bounds sum. The cap is eight if s=0 and seven if s>0, because an independent eight-set must include both anchors and a positive-size barrier omits one of them. In a given component, the independent neighbourhood of a vertex plus the lower bounds for the other components bounds its degree. Separately a nonbipartite triangle-free component with a shortest odd cycle of length l has at most l+(m−l)(l−1)/2+floor((m−l)^2/4) edges, because the odd cycle is induced, each exterior vertex has independent neighbours on it, and Mantel applies to the exterior. Take the maximum over admissible l for that bound. Finally at most 7s edges meet A, as both anchors have H-degree at most seven.

The standard-library checker enumerates precisely the finitely many possible component-order profiles and applies these necessary estimates. Only the following **one-component-plus-isolates** profiles survive. Here the minimum old complement size comes from the biplanar edge count.

| n | Nontrivial core in H | Old isolates | H-edge interval from these bounds |
|---:|---:|---:|---:|
| 12 | 5 | 6 | 4–5 |
| 13 | 7 | 5 | 10 |
| 14 | 9 | 4 | 17 |
| 15 | 11 | 3 | 25–26 |
| 16 | 13 | 2 | 34–37 |
| 17 | 15 | 1 | 44–48 |
| 18 | 17 | 0 | 55–63 |
| 19 | none | | |

For the last two positive rows, at least one anchor lies in the core. Put k=n−10. A degree-k core vertex has k independent neighbours; together with all the isolated vertices they form an independent eight-set, so they include that core anchor. The anchor itself has degree at most k−1, since its own neighbourhood omits it. Thus at most k−1 core vertices can have degree k, and the edge count is at most ((2k+1)(k−1)+(k−1))/2=k²−1. This sharpens the n=17 and n=18 counts included in the table.

This replaces a full marked census over arbitrary barriers with a census of one connected factor-critical triangle-free core, when looking for the **smallest drawable** spokeless switch. The full higher-order census would still contain many reducible cases and is not claimed. Given the independent exclusions through order 13, the first exact geometry tests remain the two order-14 saturated types, then the eight restricted order-15 types. No ten-colour witness.
