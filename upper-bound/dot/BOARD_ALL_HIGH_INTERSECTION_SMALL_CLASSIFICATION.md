# Common deletion set all-new-high: eliminate size9, reduce size8 to K8−e and force exterior overloads

30 Dec 2026. K one-defect board (maxdegree8, chi8, no K8). J intersection of all vertex8-critical induced subgraphs, v∈J original defect with d_K8; min degree in J>=6. Assume J consists ENTIRELY of degree8 vertices, NONE existing S overloads. Thus J⊆{v} union N_S(v) saturated S neighbors, v universal in J, 7<=|J|<=9. This is a precise structural branch of arbitrary-order board problem; no restriction on K−J. See BOARD_OMITTABLE_NEIGHBOR_GALLAI and BOARD_K7_COMMON_DELETION_PALETTE.

In any proper7coloring of W=K−J, list size at each J vertex at least d_J−1. Such coloring exists (K−v colorable). If J can be list-colored, K colors, impossible. In particular group of a nonadjacent pair has common list >=3 (each >=5); independent triple common list >=1; universal inside J has list size |J|−2 (or actually no forbidden colors if |J|=9).

## 1. |J|=9 impossible by elementary pairing

Complement Q of K[J] has max degree<=2; vertex v isolated. If Q has matching of size>=3, group any three nonedges as pairs. These three pair lists size>=3, assign distinct colors greedily. Two of the remaining three singleton groups have list>=5, can choose colors greedily in positions4,5; put universal v last (list ALL7, degree8 within J). Uses6 labels, contradiction. (v cannot be in matched pair.)

If matching number<=2, since J contains no K8, Q edges cannot all meet one vertex (otherwise remove that vertex to get K8). Q is disjoint union of paths/cycles/isolates. For matching1 the only admissible component is a triangle; group its three vertices in J into an independent triple with common list>=1, other6 universals have all7 colors, extend. For matching2:
- if a triangle component exists, group its triple plus any edge from the other nontrivial component (possibly another triangle). Triple list>=1, pair>=3, at most one further nonuniversal singleton (since remaining matching1 component has at most3 vertices); color these greedily then universal vertices with any unused labels. Total at most6 groups.
- if no triangle, use two disjoint Q edges as pairs. Q with matching2 and maxdegree2 has at most6 nonisolated vertices (P4/P5/C4/C5, or two K2/P3). Thus at most two leftover nonuniversal singleton groups. Assign pairs distinct (lists>=3) then remaining nonuniversal singletons (lists>=5), then all universal vertices (list ALL7). Total7 groups.

All possible Q (including arbitrary isolates) handled, no graph-order enumeration. Therefore |J|=9 impossible.

## 2. |J|=8 necessarily K8−e

Complement Q maxdegree1, a nonempty matching (no K8). If k>=2 missing pairs, group ALL k pairs (k<=3 since v universal). Pair lists>=3, assign distinct labels. Other 8−2k vertices universal in J have list>=6, and total groups 8−k<=6. Extend greedily. Thus k=1 only: K8−pq, six universal vertices C (including v maybe) and two nonadjacent tips p,q. Each universal sees exactly one outside neighbor; each tip two outside neighbors.

## 3. Exact outside palette for J=K8−pq

For any proper7coloring W, p,q common list>=3; give them common available color t. C is K6, original lists size>=6, after excluding t size>=5. Hall can fail only if every universal has same outside forbidden color c!=t (so six lists identical five-set). Since K uncolorable, all universal-neighbor colors equal c, and c is NOT available to both tips. If c forbidden to both tips, choose common t!=c; omit any universal x. Then p,q share t, five remaining universal vertices use all other five non-c labels (clique5, all forbid only c and t). This colors K−x with the six non-c labels on J−x, so at omitted x its outside neighbor has UNIQUE c. Transfer c to x, giving outside deletion candidate, contrary J exact. Therefore in every proper W coloring, **exactly ONE of p,q forbids c, other allows c**. Also all six universal outside positions forced equal.

## 4. Universal outside set forces at least eleven old overloads

Let Z distinct outside neighbors of six universals. If Z single z, it sees six C vertices so d_W(z)<=2. It misses both tips p,q (else z+C+tip is K8). In any W coloring at most6 labels excluded by W-neighbors of z (<=2) and exterior neighbors p,q (<=4 combined); recolor z with missing label. Then both tips allow new color c, contrary §3.

Thus |Z|>=2, all forced same color in every W coloring. Any z∈Z cannot change its color alone (would violate equality with another), so sees all6 other labels in W, d_W>=6. It has at most2 contacts in J (Delta(K)<=8), and at least3 distinct positions required to supply six universal contacts. All Z pairwise nonadjacent in W.

For every pair a,b∈Z, W+ab non7, Delta<=8. Suppose all such augmentations contain K8. Each K8 uses added edge, gives common K6 P_ab in W. Fix a; all P_ab six-subsets of N_W(a) size<=7. If two differ, some common vertex adjacent to other6 vertices of their union and a,b,b' (distinct from union, all Z monochrome) -> degree>=9, impossible. So one common K6 P sees ALL Z. Its vertices degree<=8 imply |Z|<=3. Thus |Z|=3. Each z∈Z has exactly two universal J contacts (six in total), and six P contacts, no other edges; every P vertex degree8 in W (5+3). Hence P∪Z is isolated component of W, and neither tip has any Z neighbor. Proper W coloring may independently permute this component's colors; choose common c of Z avoiding all exterior contacts of p,q (<=4), contradict §3. Therefore some pair W+ab has no K8.

If that augmentation contains Catlin as critical witness, since 8regular and only one added edge, every other vertex saturated in W, endpoints have d_W7 and no outside-W-component adjacency. Thus Catlin−ab component isolated in W, and has only boundary Z vertices a,b (other Z have d_W<=7). Permute isolated component to break common color with third z∈Z, contradiction. So Catlin cannot be exception.

Prior independently checked classification through order22 now forces an unknown ordinary degree8 critical witness of >=23 vertices, >=13 degree8 by non-Ore density, in augmented W. At most2 degree8 vertices introduced by ab; all others preexisting degree8 in W (no J neighbors) and hence old S overloads. Thus in this all-new-high |J|8 regime **at least11 old overloads**, no generic graph-order enumeration.

## 5. Summary

All-new-high J possibilities reduce to:
- high K7 (previous exact pair palette; odd boundary graph forces >=11 old overloads, other subcases partially open);
- high K8 minus one edge (proved here, >=11 old overloads).
No |J|9 or K8 minus multiple matching edges. Remaining case J contains degree7 vertices or original overload vertices, and even above high-only cases with many old overloads are not contradictions. Universal upper bound remains12.
