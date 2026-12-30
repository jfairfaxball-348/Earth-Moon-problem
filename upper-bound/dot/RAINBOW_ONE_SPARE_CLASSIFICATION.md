# Rainbow degree-plus-one lists with one spare palette color

30 Dec 2026, 07:05 UTC. **Unconditional arbitrary-order exact structural classification** and first-profile-annihilation consequence. Uses freeable-label reasoning of RAINBOW_BIPARTITE_PALETTE_COST but no triangle-free hypothesis, no B degree bound and no BK.

## 1. The theorem

Let B be ANY finite simple graph with lists |L(v)|>=d_B(v)+1, admitting a proper coloring, and assume EVERY proper list-coloring is injective. Let n=|B|, q=|union L|<=n+1. Then B is disjoint union of clique components, except possibly ONE nonclique component. That component is formed by:
* two disjoint cliques joined by exactly one edge (bridge); OR
* two cliques sharing exactly one vertex, no other edges between their private vertices.

This holds at all orders. In particular no induced even cycle of length>=4, no induced diamond, no induced P5, and no two separate nonclique components (e.g. induced 2P3). The classification also applies to ANY induced subset for which a degree+1 rainbow list lock with <=one extra palette color can be obtained.

Proof. Fix proper injective f baseline. As previous rainbow theorem:
* every list label f(u) at v with u!=v implies uv adjacent (otherwise recolor v to f(u));
* a label is freeable if it can reach an unused label by directed arcs f(v)→c for c∈L(v), so it can be made absent by an SDR shift. Its list support forms a clique (if two nonadjacent vertices can take it, recolor both after making absent).
* For T vertices whose baseline labels are nonfreeable, all their lists belong to f(T). Let d_T(v) internal degree. Then d_B(v)+1≤|L(v)|≤d_T(v)+1 (closed-neighborhood label support). Hence d_B(v)=d_T(v), no T–F edges, and lists exactly closed-neighborhood baseline labels in T. Each connected T component must be clique: an induced P3 can recolor ends to center's label and center to one end's old label, proper noninjective. Equivalently all incident arcs mutual, incoming-neighbor pair must adjacent.

If q=n no spare label, T=B, done. Otherwise q=n+1 unique spare label c*. Let R be vertices whose lists contain c*. R clique by freeability. Every F component must touch R (each freeable baseline label reaches c*), so because R clique there is exactly one F component. It suffices classify this connected F=B' (no T edges nor palette overlap causing problems; all vertices in B' freeable).

Vertices v∈B'−R lack spare label. Their lists are therefore EXACTLY f(N_{B'}[v]) of size d_B'(v)+1. All such edges have mutual allowed arcs. Their in-neighbors' assigned label supports imply B'−R is disjoint union of clique clusters: if u,v,w induced P3 there, middle's label occurs at nonadjacent ends. Also each r∈R has neighbors in B'−R forming clique (all use label f(r), which is freeable), hence touches at most one cluster. Each cluster must touch R to be connected.

Each r∈R can omit at most ONE neighbor's baseline label, since available possibilities own+neighbors+spare, list size>=degree+1. If r touches cluster C and includes label f(u) of ANY touched u∈C, then its list support also includes all of C (their lists closed-neighborhood). Freeable-label clique support forces r complete to C. Otherwise all its arcs to touched C missing, so r touches exactly one vertex of C. Thus attachments per r are full, single, or none.

### At least two clusters

For each cluster C let R_C be its nonempty group of R-vertices touching C, disjoint across clusters. If r∈R_C, and t in R touches a different cluster or no cluster, then t must omit f(r), since f(r) occurs at a C-vertex nonadjacent to t. Therefore no three clusters (any t in one would omit labels of two others). With two clusters, each group has size1 (each vertex in other group can omit at most1), and no noncontact R vertex (would omit both). Thus R consists of r1,r2 with common spare label. Each ri spends sole possible missing neighbor label on r_other, so full attachment to its cluster. Graph is two cliques (C_i+r_i) joined by bridge r1-r2.

### Exactly one cluster C

If some r∈R has a partial attachment, it touches exactly one v∈C and omits v's label, so includes ALL other R-neighbor labels. For any r'∈R with contact w∈C, f(r') occurs at w, so r includes it and freeable-label support forces r adjacent w. Hence ALL R-to-C contacts go to the same v. If every r contacts v, graph is two cliques R+v and C sharing v. If there is any noncontact t∈R, it must omit f(r') for every contact r' (since f(r') occurs at v nonadjacent t), so only one contact r; graph is two cliques R,C joined by bridge rv.

If no partial attachments, all R-to-C attachments are full or absent. If everyone full, graph clique. Else any noncontact t must omit f(r') for every full r', so there is exactly one full vertex r. Graph consists of R and C+r cliques sharing r. (C singleton fits full/absent case.) If no C at all, graph R clique. This exhausts all cases. QED.

The statement only claims necessity, not that every such graph realizes a lock for every list assignment. Both nonclique forms can realize appropriate rainbow locks; proof does not require such realization.

## 2. First affine annihilation at an ordinary greedy gate

In FIRST_AFFINE_ANNIHILATION, an actual boundary invariant w with nonzero s disappears on adding greedy singleton u ONLY if d_H(u)=10 and in EVERY proper 11-coloring of H−u its ten neighbors N_H(u) are rainbow. Here H=exterior before adding u, A nonempty partial-payment region.

Take ANY induced B subset of N_H(u) whose vertices have current d_H(v)<=11. Fix any proper coloring of H−u outside B (exists by original criticality). Each B list has size>=11−d_(H−u)(v)+d_B(v)>=d_B(v)+1. Every proper B recoloring must keep N_H(u) rainbow. Therefore all its palette labels avoid the distinct colors already present on N_H(u)−B (every listed label can be used: if globally unused within B, recolor one vertex to it; proper). The original palette has 11 colors, 10−|B| fixed neighbors, so union B palette size <=|B|+1. Apply §1.

**At first annihilation, induced B must be a clique forest with at most one nonclique two-clique component.** In particular ANY induced P5, C4, diamond, 2P3 (or any graph not satisfying that classification) on current<=11 neighbors of u RULES OUT boundary annihilation at that singleton. This is an actual arbitrary-order route to retaining nonzero boundary profile throughout greedy growth until a high-subset obstruction, not just checking coefficient cancellation.

In particular all ORIGINAL LOW neighbors of u belong to the eligible B: old invariant w=s indicator(N_H[u]), so every such neighbor has nonzero boundary aggregate and hence at least one contact to A, making d_H<=11. Thus the induced ordinary remainder of the neighborhood of a potential annihilation gate has the exact clique/two-clique structure, even with arbitrary many faraway high vertices. This complements the earlier 'frozen closed N' characterization; no need high graph 3-colorable or small surplus. If original higher neighbors also lowered to<=11 they can be included.

More generally whenever a proper induced exterior J with actual coloring constraint forces some S of size k to be rainbow in EVERY coloring and candidate B⊆S has current degree_J<=k, the same proof with palette k+1 and lists≥degree+1 applies. For the present application k=10 and palette11.

## 3. Geometry occurrence target

At an ordinary degree12 annihilation gate u, exactly two previous A contacts (d_H=10), and if all ten other neighbors low, the two layer link cycles with these few deleted positions must be represented by at most six-cliques (under original no-low-K8 at u) and one two-clique component. Any remaining long induced link path or nonclique cycle prevents annihilation. If a high is about to be swallowed, previous FIRST_AFFINE_ANNIHILATION already excludes under small surplus using seed colors; new criterion is most valuable for earlier ordinary gates. Need prove a free closure from some root cannot annihilate via only these restricted configurations, or extract a biplanar quotient/cut when it does. Not claimed yet.

Analytical structural proof above is unconditional elementary, local list audits will follow. Universal bound remains 12.

## 4. Surplus vertices constrain ordinary annihilation even more

In §1, if a vertex has |L(v)|>=d_B(v)+2 it must contain the unique spare label c* AND all its closed-neighborhood baseline labels. Hence every such position belongs to the spare-support clique R. Inspect nonclique cases:
* Two-cluster bridge: each R vertex spends missing neighbor label on other R vertex, no surplus.
* One-cluster partial attachments: every touching R vertex omits its sole outside neighbor label; noncontact R vertices (if any) each omit the one contact's label. No surplus.
* One full-contact vertex r with noncontact R vertices: r (shared cutvertex of the two cliques) is the ONLY possible surplus vertex, others omit its label.
Therefore if B has a nonclique component, it has at most ONE surplus>=2 vertex (if present, at the common cutvertex), and no surplus in any other component (only this component can have spare labels). If all components cliques, all surplus vertices lie in the one spare-support clique, so they are pairwise adjacent.

Apply to annihilation setting §2. Any ordinary neighbor v of the gate u with d_H(v)<=10 has lists on B size>=d_B(v)+2 after u deleted. Such neighbors include all original degree11 root neighbors touching A, and original low12 with >=2 A contacts. Thus **annihilation impossible if two of these are nonadjacent, or if the eligible-neighborhood B is nonclique and at least two such surplus positions occur**, or sole surplus not common cutvertex. Works for arbitrary A growth and high graph.

## 5. Maximal nonzero-boundary preserving greedy closure

Suppose A admits actual nonzero boundary profile space and every currently legal greedy singleton would annihilate ALL boundary profiles. By FIRST_AFFINE_ANNIHILATION each such singleton u has d_H(u)=10 and prior nonzero boundary space is exactly one-dimensional with generator indicator(N_H[u]) (kernel of singleton map). Therefore if there is more than one eligible vertex, they have identical closed neighborhoods N_H[u], hence form a clique of true twins in H. No zero-aggregate eligible vertices exist at this stopping state (they would preserve old boundary), and no active slack. In particular if any two eligible vertices have different closed neighborhoods, there IS a greedy choice preserving some nonzero boundary. This follows immediately from the existing kernel formula but is a useful strategy statement for the unbounded process. Singleton closure does not alone force occurrence of a true-twin stall, because free non-Gallai degree-list batches can also be used; zero-aggregate batches outside support can enlarge A harmlessly. The one-spare classification above constrains the neighborhood of this stalled twin clique. 

## Independent local audit

[verify_rainbow_one_spare.js](verify_rainbow_one_spare.js) and [rainbow_one_spare_audit.json](rainbow_one_spare_audit.json) directly enumerate proper list-colorings of 61,957 degree+1 or degree+2 assignments preserving one baseline, on 15 fixed graph types. Independently classify each graph by checking clique components, bridge splits and shared-cutvertex splits. All 659 actual rainbow locks satisfy classification and surplus-vertex assertions. P5, claw, 2P3, C4/C5, diamond, prism, K2,3 all have zero locks in exhaustive local tests. Actual locks found in both allowed nonclique forms. No graph-order search or universal occurrence inference.
