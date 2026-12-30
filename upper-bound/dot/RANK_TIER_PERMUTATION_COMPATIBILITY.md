# Gallai-tier permutation compatibility matrices and exact acyclic repair

30 Dec 2026, 15:13 UTC. Follows RANK_TIER_COMPONENT_PERMUTATIONS. All original graph sizes, any number of tiers and any number of components. New explicit local constraint mechanism with global acyclic sufficient theorem. No claim that actual biplanar incidence is acyclic.

## 1. One free palette permutation always repairs a mixed component

The preceding component permutation theorem uses only independent relabeling; its color groups need not be connected, just disjoint unions of connected components (no edges between groups). Hence for any C whose anchors meet a free upper component K and at least one other upper component, fix arbitrary current colorings of all the others and aggregate them into one group J. The theorem says some independent permutation of K and J makes C colorable. Composing both permutations and the C coloring by the inverse of J's permutation fixes J's originally specified colors. Thus **for ANY fixed relative colorings of the other groups, some permutation of the single free K suffices**. This is stronger than existence of a joint choice of all permutations.

## 2. Exact q by q compatibility matrix for one free group

Consider a same-tier C with degree bound d_C(v)+d_U(v)<=q. If some vertex has strict slack, or C is not a Gallai tree, it always extends; ignore it. For nontrivial tight Gallai C, define M the independent-column block incidence matrix as before. If a vertex has two anchor neighbors of same label within the fixed group or within the free group before any permutation, its list is strict always, so C always extends. Otherwise each group's anchor colors are distinct at each vertex.

For each actual label a in [q] and baseline free-group label b in [q], define a binary vector l_{a,b}(v): it is 1 exactly when neither a occurs at any fixed-group neighbor of v nor b occurs at any free-group neighbor of v. Define compatibility matrix R_{a,b}=1 iff both conditions:

1. No v sees both fixed-group color a and free-group baseline color b (would duplicate after b maps to a, giving list surplus).
2. The linear equations M p=l_{a,b} have a solution p in {0,1}^{blocks}.

For singleton C take M as a zero-column matrix; compatibility requires l_{a,b}=0 as well as condition1. Block incidence independent columns guarantee uniqueness whenever the solution exists. This can be computed by peeling leaf blocks: check equal indicator on their noncut vertices, set block indicator, subtract it from cut-vertex row, recurse. This is linear in size of C for each (a,b); no search over complete graph colorings.

**Exact claim:** A particular free permutation pi leaves C uncolorable iff R_{a,pi^{-1}(a)}=1 for EVERY a.

Forward: If C uncolorable then no duplicates and tight lists, hence standard degree-list block-palette representation. Each color's indicator yields the unique binary solution of the linear equations, so corresponding pair is compatible.

Reverse: all q matched pairs compatible means no duplicate among anchors; lists equal degrees. Define P_B using chosen color indicators from the binary solutions. At each v the union of all incident P_B is disjoint (M p=l binary) and equals L(v). The block palette cardinalities are correct: summing the equations over all a gives M(|P_B|)_B=(d_C(v))_v. For a Gallai tree M(r_B)_B=degrees too, r_B=chi(B)-1, because each incident block contributes r_B to degree of v (odd-cycle r_B=2). Column independence yields |P_B|=r_B. Thus the exact bad degree assignment characterization implies C uncolorable. Singleton argument direct.

Consequences: bad permutations counted by permanent(R). For mixed C (anchors in both groups K,J), R cannot be all ones by Section1. Hence at least one entry (a,b) is zero. **Prescribing just that one map pi(b)=a guarantees repair**, regardless of all other label assignments in K. Under uniformly random pi, repair probability >=1/q, bad <=1−1/q. This holds for arbitrary |C| and graph order. If some v has anchors in both groups, with p fixed and r free distinct labels, the bad probability is at most binom(q-p,r)/binom(q,r) (all free colors must avoid fixed labels). In particular when p+r=q it is <=1/q for any p,r>0. More zeros and rows can give stronger bounds via exact matrix. Matrices depend on fixed other permutations; do not treat their zeros as precomputed global independent constraints.

## 3. Global partial elimination theorem (arbitrary incidence size)

For fixed higher prefix coloring, create variables for upper connected-component permutations, constraints for tight same-tier Gallai components needing extension. A constraint that touches just one variable either always extends or never extends (common relabeling). Remove the always-extendible ones; assume no intrinsically bad singleton constraint. Ignore always-extendible components by slack/non-Gallai structure. For every remaining mixed constraint, changing any one of its variables can repair it with the others fixed, as proved.

If the resulting hypergraph of mixed constraints admits repeated removal of a constraint having a variable not appearing in ANY other remaining constraint, then all constraints can be satisfied. Proof: peel recursively, then assign in reverse order. At reconstruction, any previously restored constraint did not contain the private variable (it was absent from all constraints still present at peel time), so use that variable to repair this constraint without breaking previously restored ones. Values of variables that occur in no restored constraints are arbitrary until needed. Finite induction, no bound on number of constraints or original graph order.

In particular if the bipartite constraint-variable incidence graph is a forest and every remaining mixed constraint has degree>=2, this peelability is automatic: a nontrivial finite forest has a degree-one node, and no constraint has degree1 because removing other constraints/private variables does not decrease the degree of any remaining constraint. Thus some variable is a private leaf (ignoring isolated variables). Repeatedly peel.

If each prefix rank incidence satisfies this theorem, and no singleton obstruction intrinsic to that chosen upper coloring occurs, descending the ranks constructs a full 11-coloring. At the top rank ordinary degree-list argument closes as noted in the previous file. This is an actual constructive all-order mechanism; the unresolved occurrence step is guaranteeing peelability or handling incidence cycles and singleton constraints in biplanar rank layers. Discrete forward-tight forest is on individual cross-level contacts, not on contracted component incidence, so cannot infer the latter without additional mathematics.

## 4. Next use

Use R for targeted tests of structural conjectures on actual rank interfaces from repo, not generic graph-order enumeration. Seek sparse cycle decomposition and compatible zero-entry choices; or derive planar-layer/density restrictions on nonpeelable incidence cores. A single fixed-color degree-list lock now translates to an exact finite-label permutation constraint on arbitrary-size components. No universal 11 theorem yet.
