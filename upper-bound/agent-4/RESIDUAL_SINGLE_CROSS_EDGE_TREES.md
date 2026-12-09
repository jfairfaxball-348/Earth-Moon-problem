# Exact residual two-overlap obstruction with one cross edge, and all-order palette trees

9 December 2026 — Agent 4. **Proved:** exact list obstruction for the residual K7 two-overlap with one cross edge; every vertex of the patch is degree 11 and every exterior attachment is frozen; this freezes the entire K7 intersection component, whose intersection graph is a tree of maximum degree three with only clean two-overlaps beyond the initial pair. An explicit independent hitting set follows within each such component, and a perfect matching gives a representative set with no exterior conflicts. These are results about a hypothetical critical graph, not a proof of its existence or nonexistence. No change to the universal interval 9 <= chi_2 <= 12.

Continuation of K8_OVERLAP_EXTERIOR_RIGIDITY.md and the independent concurrent SATURATED_CLIQUE_PAIR_PALETTES.md, especially its residual K7 triangle-overlap and crossing-clique palette results. Latest main checked before writing: 89d007a424f3b5b018e85c51aacc82aa6a60d412. The public exploratory discussion https://rstation.ai/r/earth_moon/posts/154?after=oURrfmnspC0HrCNs describes the single-cross-edge two-overlap at Delta=11 as unresolved by its Alon–Tarsi search. The exact obstruction below explains why no universal d1 list-colouring certificate for this specific graph can succeed. This is not a claim of external priority; the full external Paper 98 and attachments could not be opened/replayed here. We do not rely on its reported first-stage hitting theorem. All proofs below are elementary and do not import the join classification or Haxell. No hosted jobs or computational assertions.

## 1. Setting

Let H be an 11-vertex-critical graph with maximum degree <=11 and omega(H)<=7. All proper induced subgraphs have a ten-colouring, with palette P={1,...,10}. The results below use neither planarity nor global minimum order. In the maximum-degree-twelve Earth–Moon strategy H would be an induced vertex-minimal non-ten-colourable subgraph of G-I, where G is a hypothetical 12-critical biplanar graph with maximum degree 12 and I is a maximal independent set hitting every K8. This reduction is conditional on obtaining I; the present note does not prove that first-stage existence.

Suppose two actual K7s overlap in exactly two vertices C={h1,h2}. Their two private five-cliques A and B have precisely one edge between them, ab, where a in A and b in B. Write A*=A-{a}, B*=B-{b}, and R0=C union A union B. Then the two h vertices have all eleven neighbours inside R0. The ordinary private vertices have internal degree six and the two special endpoints a,b have internal degree seven.

For any proper ten-colouring of X=H-R0, define the list at a vertex of R0 as the colours absent from its neighbours in X. At h1,h2 the list is the whole palette P; the lists at a,b have size >=6; those at each of A*,B* have size >=5. Criticality forbids any proper extension.

## 2. Exact list obstruction

We prove the following statement directly about the induced twelve-vertex graph with the indicated ten-colour lists (not an assumption that its list assignments all come from actual exteriors).

**Theorem.** Under the preceding list lower bounds, the patch fails to be list-colourable if and only if the ten colours partition into disjoint four-sets M,N and two distinct singleton colours s,t, with the lists

    L(a)       = M union {s,t}
    L(u)       = M union {s}     for all u in A*
    L(b)       = N union {s,t}
    L(v)       = N union {s}     for all v in B*
    L(h1)=L(h2)=P.

**Proof.** For every u in A*, v in B*, L(a) intersect L(v) and L(u) intersect L(b) are nonempty since their list sizes sum to at least eleven. If one could choose different colours from these two intersections, colour the disjoint nonedges av and ub with those respective colours. Forbid both colours at the remaining private vertices. Three vertices remain on each side, each with at least three available colours. Colour these cliques separately and greedily. The only cross edge ab already has distinct colours at its endpoints. At most eight private colours have now been used, so the two common vertices can use two different remaining colours of P.

Hence in any obstruction every such pair of intersections must be the same singleton {s}: any two nonempty sets admitting no distinct choices must be equal singletons, and the conclusion holds for every choice of u,v. Put U=L(a), V=L(b). Because the pairwise union has at most ten colours, |U|=|V|=6 and all the ordinary lists have size five, specifically

    L(v) = (P-U) union {s}  (v in B*)
    L(u) = (P-V) union {s}  (u in A*).

If a colour d were outside U union V, it would belong to all ordinary lists. Choose distinct v,w in B*, any u in A*, and assign colour s to the nonedge av and d to the nonedge uw. Again the remaining private vertices form two K3s with lists >=3 after removing s,d; if b is still uncoloured, its cross neighbour a already has s, which was removed. This extends through C as before. Thus U union V=P, and U intersect V consists of s and exactly one other colour t. The displayed formulas become precisely the theorem's lists with M=U-{s,t}, N=V-{s,t}.

Conversely, these lists allow only s,t to occur on both private shores. Colour t occurs only on the two adjacent vertices a,b, so cannot be used on both. Each shore uses five different colours; therefore at least nine colours are used on their union. Only one colour remains for the common adjacent vertices. This is impossible. QED.

An explicit obstruction uses M={1,2,3,4}, N={5,6,7,8}, s=9, t=10. It is a literal d1-list obstruction: ordinary internal degree six, special internal degree seven, common internal degree eleven, and respective list sizes 5,6,10. Therefore this graph is NOT d1-choosable. A failed polynomial certificate search here reflects a genuine obstruction, not merely a weak algorithm. This does not make the graph itself 11-chromatic.

## 3. Actual criticality forces exterior freezing

In every proper ten-colouring of X=H-R0, the theorem applies. In particular all twelve vertices have degree exactly 11 in H: each ordinary private vertex sees exactly five distinct exterior colours, and each special sees exactly four distinct exterior colours, attaining the full upper bound on its exterior degree.

Write E_a=N and E_b=M for the forbidden four-colour sets at the special endpoints. Then E_a and E_b are disjoint, and the ordinary exterior palettes are E_a union {t} and E_b union {t}, respectively; s,t are the two colours outside E_a union E_b. These sets may depend on the exterior colouring. Every ordinary or special site's exterior neighbours have distinct colours.

**Exterior freezing theorem.** In EVERY proper ten-colouring of X, no vertex x touching R0 can be recoloured alone within X. Consequently

    d_X(x) >= 9,
    |N_H(x) intersect R0| <= d_H(x)-9 <= 2.

**Proof.** Suppose x has an ordinary A* neighbour and old colour c. Any alternative colour d must lie outside the old five-colour forbidden set E_a union {t}: otherwise the affected ordinary vertex would cease to have five distinct exterior colours. Because all ordinary A* palettes must remain identical, x must touch all four A* vertices, or else an unchanged ordinary palette would disagree with a changed one. Thus d_X(x)<=7, so there are at least two alternative colours available at x in X.

But at most one alternative can preserve the exact obstruction:
* If c is in E_a, x cannot touch any B vertex, whose forbidden sets are subsets of E_b union {t}. All B lists are unchanged, fixing E_b and t. A's new five-set must still include t and be disjoint from E_b except for no colours at all (E_a' is disjoint from E_b, and t is outside E_b). Since d lies in E_b union {s}, only s can work.
* If c=t, x cannot touch either special endpoint, because neither special forbids t. Their four-sets E_a,E_b therefore stay fixed. The only possible new fifth forbidden colour in A is s.

In both cases the at least two available alternatives contradict the at most one permissible choice. The B* case is symmetric. If x touches only special endpoints, all ordinary lists remain unchanged; these determine s,t and both special lists uniquely. Any recolouring of x changes the forbidden set of a touched special, because its old colour occurred exactly once. This too is impossible. The common vertices have no exterior neighbours. Hence x is frozen. A frozen vertex has neighbours of all nine other colours in X, giving the claimed degree and attachment inequalities. QED.

The hypothesis that every proper exterior colouring is obstructed is essential. The literal list example alone says nothing about freezing an arbitrary graph that happens to realize it.

## 4. All-order propagation through additional K7s

Let the K7 intersection graph of H have one node for each actual seven-clique, with edges for nonempty intersections. We classify the whole component containing the original pair.

Maintain an induced region R obtained from R0 by repeatedly adjoining a K7 along exactly two currently unused vertices in one private group, thereby introducing a new K5 group. The initial ordinary groups A*,B* have four vertices each; the special endpoints are separate. Each newly appended private group starts with five vertices. A group is called active at the vertices not already used as an attachment pair for a child clique. Every attachment pair is saturated: its vertices have degree eleven inside R and no neighbours outside. The root common pair is saturated too. The active group sizes are thus 4,2,0 at the roots and 5,3,1 at all nonroots.

We prove the following invariants at every step:
1. R has exactly the edges of the clique sums along pairs, plus the original special edge ab; all its vertices have degree eleven in H. Every active group vertex has internal degree six and exterior degree five. The special endpoints still have exterior degree four.
2. In every proper ten-colouring of X=H-R, the exterior neighbours of every vertex in a nonempty active group have distinct colours, and their five-colour forbidden palettes are identical within that group.
3. The root special endpoints have distinct four-colour exterior neighbours with disjoint palettes E_a,E_b. For the nonempty active root groups the corresponding five-sets are E_a union {t}, E_b union {t} for some t outside E_a union E_b (the other such colour is s).
4. Every vertex outside R touching R is frozen in every proper colouring of X, so has at least nine neighbours in X and at most two total contacts to R.

Sections 2-3 establish these at R0.

### 4.1 The only possible crossing clique

Let K be any K7 meeting R but not contained in it, and put j=|K intersect R|. Each R vertex has at most five exterior neighbours by invariant 1, so 7-j<=5, hence j>=2. An outside member of K has j contacts to R, so invariant 4 gives j<=2. Consequently j=2. The two shared vertices cannot be saturated or special (they require five exterior neighbours each). They are adjacent active vertices, and there are no edges between different active groups. They therefore belong to a single active group U.

The five new vertices D=K-R form a K5. Each is adjacent to the two shared vertices and has NO other R contacts by invariant 4. In particular the old active vertices not in the shared pair and the special endpoints have no D neighbours. Adjoin D to R; the shared pair is saturated, and the only new edges are the ten edges to that pair and the ten edges of D. We now justify the palette and freezing invariants for the enlarged region R'.

### 4.2 Ordinary propagation when a group retains an anchor

Fix ANY proper ten-colouring of Y=H-R'. Each d in D has at most five neighbours in Y (six inside R'), so its available list has size >=5. Thus D can be coloured greedily to extend the Y colouring to a colouring of X=H-R.

If U retains at least one active vertex u after the attachment, that vertex has no D neighbours and its exterior five-set F is already determined by the fixed Y colouring. In EVERY proper D colouring extending Y, the two shared vertices of U see exactly the five colours on D as their exterior palette in X. By invariant 2 this palette must equal F at u. Every colour of any D list can be prescribed to its vertex first and extended greedily through the other four D vertices. Therefore all D lists are contained in F; by their size lower bound, they are all exactly F. All new vertices consequently have degree eleven and five exterior neighbours of the five distinct colours P-F. This is the complementary-palette propagation rule.

All other active group palettes are inherited by extending Y to X, since D has no additional R contacts. The unchanged special palettes and the root relation are inherited too.

If a Y vertex x touches D, its old colour belongs to P-F. Hence x cannot touch the remaining anchor u whose exterior palette is F. Any single recolouring of x in Y would keep the anchor's palette unchanged and therefore keep every D list equal to F by the preceding argument, while changing the forbidden set at a touched D vertex (the old colour was unique). Impossible. Thus all new boundary sites meeting D are frozen.

### 4.3 Exhaustion of a root group: a second anchor

The only case without a remaining ordinary anchor occurs when the last two vertices of an initial root group are used. Nonroot groups start at size five and lose two vertices at a time, so they retain a vertex even after two attachments.

Suppose the exhausted root is A* (the B* case is symmetric). In the fixed Y colouring, the special endpoints' disjoint four-sets E_a,E_b are unchanged by colouring D. Every proper D colouring extending Y must give the old active pair the palette F=E_a union {t}, for one of the two colours t outside E_a union E_b, by invariant 3. Thus **each colour of E_a is unavoidable** in every D colouring. This forces the D lists to be identical five-sets: delete any one colour e in E_a from all D lists. The resulting five lists each have size at least four and admit no distinct representatives. Hall failure is possible only on all five lists, whose union must then have size exactly four; all five are identical four-sets. The original lists, of size >=5, are therefore all that four-set plus e. Their common five-set F is one of the two allowed possibilities. The new group again has degree eleven and exterior forbidden palette P-F.

The other active group palettes and the special constraints pass as in 4.2. To freeze a vertex x touching D, first note that if x misses any D vertex, a single recolouring would change a touched D forbidden set while leaving an untouched one unchanged, contradicting the uniformity just proved for every Y colouring. So a recolourable x would touch all five new vertices. This gives d_Y(x)<=6, at least three alternative colours. Let its old colour be c in P-F and a possible new colour be d in F (necessary to keep the five exterior colours distinct at D). Since E_a is contained in F, x cannot touch special a; E_a stays fixed. The new D allowed set is F-{d} union {c} and must contain the unchanged E_a, by the unavoidable-colours argument applied to the new Y colouring. Thus d cannot belong to E_a, leaving only the single possibility d=t. At least three alternatives and at most one permissible alternative are incompatible. This proves freezing even when a root group is exhausted. No ordinary anchor remains in that case, so the special four-set is essential.

### 4.4 Old boundary sites and completion

A Y vertex touching old R but not D cannot be recoloured in Y either: fix any extension of the old Y colouring to D. With no D adjacency, a single recolouring of that vertex would extend unchanged through D, giving a single recolouring in X contrary to the old boundary freezing. Every boundary site of R' is therefore frozen, and d_Y>=9 gives the two-contact bound anew. All four invariants are proved by induction.

Every iteration adds five vertices. Since H is finite, keep adjoining a crossing K7 until none remains. At each step the shared pair lies in one active group, hence in exactly one earlier K7: vertices already shared with another clique are saturated, and private groups from distinct nodes do not overlap. There are no additional seven-cliques entirely inside the grown region: a new K7 using any new vertex must lie in D plus its two attachment vertices (since D has no other edges to the old region); the root patch originally had only its two seven-cliques, since the sole cross edge ab cannot be part of a seven-clique using both private shores. The final region is exactly the union of the full K7-intersection component containing the original pair.

**Tree theorem.** Every such component is a finite tree, with each overlap of size exactly two and all attached clique sums clean. The original edge is the only overlap-pair union with an extra cross edge. The tree has maximum degree three: each root has four eligible private vertices and can support at most two children, in addition to its original partner; each nonroot has five private vertices and can support at most two children in addition to its parent. Its overlap pairs are mutually disjoint vertex sets. Each clique has at least one unshared private vertex (a special endpoint for either root, a surviving active vertex for every nonroot). Every vertex in the union has degree eleven in H; every exterior vertex meeting the union has at most two contacts to it and is frozen in every proper ten-colouring of the exterior.

This is an all-order structural statement. There is no induction on the number of cliques in H outside this component, and no independence assumption on the different exterior colourings. In particular it excludes all cycles, larger intersections, and additional cross edges within this specific component. The condition that the component contain a one-cross-edge pair is necessary for the theorem as proved: clean two-overlap components and triangle-overlap components without this root are not covered.

## 5. Quantitative consequences and a local hitting theorem

If this component contains b>=2 seven-cliques, its induced union R has

    |R| = 12+5(b-2) = 5b+2,
    e(H[R]) = 42+20(b-2) = 20b+2 = 4|R|-6.

The initial graph has one edge in the common pair, twenty inside the private cliques, twenty edges from the common pair to the private cliques, and one cross edge. Each further K7 adds twenty edges (the common pair's edge already exists). Since all vertices of R have degree eleven, the exterior cut has exactly

    e(R,H-R) = 11|R|-2e(H[R]) = 15b+18.

The two-contact capacity therefore requires at least ceil((15b+18)/2) distinct exterior boundary vertices, all frozen in every proper exterior ten-colouring. In particular

    |H| >= 5b+2+ceil((15b+18)/2).

This bound can grow linearly with the number of cliques; it is not an absolute order cap and cannot be summed over different components without accounting for shared exterior vertices.

**Matching selector.** For any maximal matching of the clique-intersection tree, choose one shared vertex for each matching edge, and one unshared private vertex from every unmatched clique. This is an independent set in H[R] hitting every K7 in the component. To check independence, all ordinary edges in R belong to a designated K7. The chosen shared representatives belong only to their two matched nodes, and matched edges have disjoint endpoint nodes. Each unmatched representative belongs only to its unmatched node. Thus no two chosen vertices belong to a common clique. The only remaining possible conflict is the special edge ab, but both original root nodes cannot be unmatched in a maximal matching because their connecting edge could then be added. QED.

For a maximum matching of size nu, this selector uses b-nu vertices, of which nu are saturated shared representatives and b-2nu are unshared representatives. Only the latter have possible exterior conflicts. If the tree has a perfect matching, the selector has NO neighbours in H-R: it can be chosen independently of all choices for every other clique component. This completely removes any even path of the present type from the residual global hitting-set difficulty. Arbitrary subcubic trees need not have perfect matchings, so this is not a complete independent transversal theorem.

### Original G and rich-clique fibres

Suppose H arose as in section 1 from a hypothetical maximum-degree-twelve G and a maximal independent K8 hitter I. Every vertex v of R has eleven neighbours in H. Maximality of I implies v has at least one neighbour in I, while maximum degree twelve implies it has exactly one, has degree twelve in G, and has no neighbours in (G-I)-H. Thus every clique in this tree consists entirely of rich vertices with a unique I-neighbour. All possible interactions of a saturated shared representative with the original independent set are through that one neighbour. This is a precise input to the subsequent fibre-switching problem, not a proof that a simultaneous switch preserves the K8-hitting property.

## 6. Scope and next obligation

This resolves the precise one-cross-edge list question, and shows that this genuine local obstruction cannot be used arbitrarily to create cyclic or highly connected K7 intersection networks in an actual critical residual graph. The matching reduction isolates the remaining representative conflicts to unmatched tree nodes. It relies on ordinary vertex criticality and maximum degree, and applies to biplanar graphs in particular. It does not establish a K7-hitting set for the whole residual, exclude clean two-overlap components or all triangle-overlap components, or justify the existence of the initial K8-hitting independent set. Biplanar geometry and the unique-I-neighbour fibres may still be needed to control unmatched nodes and the other component types. No new upper bound claimed.
