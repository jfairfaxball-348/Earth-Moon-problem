# Arbitrary-order clique-fan Hall reduction: the zero-cost K5 partial rim is impossible

19:25 UK, 2 January 2027. Universal upper bound still 12. This corrects and strengthens Sections 8–10 of GLOBAL_CLIQUE_RIM_CARRIER_CHARGE.md. The uniform exterior palette condition derived there is **already a contradiction to vertex criticality**, not a remaining synchronization problem. No bounded-order enumeration and no assumption on the size or colouring of the exterior.

## General extension lemma

Let Q be a clique of size K=k+r, partitioned into D (k>=3) and W (r>=2). Add one vertex u joined exactly to all D within the induced patch. Let L be arbitrary finite colour lists, with |L(d)|>=K-1 for d in D, |L(w)|>=K-2 for w in W, and |L(u)|>=3. **If Q alone has a proper list-colouring, then the whole patch has one.**

Proof. For each b in L(u), forbid b in the lists of D only. If Hall's condition holds on Q, assign distinct colours to Q and b to u. Every modified list has size at least K-2. Therefore a failed b has a Hall-deficient subset of size K-1 or K.

Type I: a deficient subset of size K-1 must have every modified list equal to one (K-2)-set T_b. It contains at least k-1 D vertices and at least r-1 W vertices. Each original D list in that subset equals S_b=T_b union {b} of size K-1; each original W list in it equals T_b. For two different failed colours of Type I their D subsets intersect because k>=3, hence S_b=S_c=S. Their W subsets must be disjoint because S-{b} differs from S-{c}. Since each contains at least r-1 W, this requires r=2 and both W subsets to be distinct singletons. Then both deficient subsets contained ALL D, so every D list is S and the two W lists are S-{b} and S-{c}. The original Q could not have been list-coloured, contradiction. Thus at most one distinct b is Type I.

Type II: the full Q has modified union of size at most K-1. Since Q originally has an SDR, its original union P has size >=K. Deleting one label can do this only if |P|=K and b belongs to P but not to any W list. There are at most two such b because union of W lists has size >=K-2. If there are two such labels (even only considering b in L(u)), union of W lists must have exactly K-2 elements, so every W list equals that union. Every Type I witness contains some W vertex and consequently excludes its b from that common W list. Since a Type I b was originally in the D lists, b is then also a Type II label. Thus Type I contributes no extra bad label when there are two Type II labels. If there is at most one Type II, at most one Type I means at most two bad labels anyway.

Hence at most two labels in L(u) fail Hall, proving the lemma. No assumption about common original lists, or the total number of labels, is used.

## Consequence in arbitrary vertex-critical graphs

Let G be (q+1)-vertex-critical with any order; let an induced D clique and W clique be mutually complete, with u complete to D and anticomplete to W. Write K=k+r. If d_G(d)<=q+1 for all d in D, d_G(w)<=q+1 for all w in W, and d_G(u)<=q+k-3, then this patch is impossible for k>=3,r>=2.

Indeed fix ANY proper q-colouring of G-u, which exists by vertex criticality. Restrict to exterior G-(Q+u). D has K internal neighbours in the whole patch, hence exterior degree <=q+1-K and available list size >=K-1. W has K-1 internal neighbours, so available size >=K-2. Finally u has k internal neighbours, hence available size >=3. The original G-u colouring already colours Q from these exact lists. Apply lemma, contradiction. This is independent of biplanarity, BK, no-low-K8, degree restrictions on exterior, and of the number of exterior vertices.

In particular at q=11, ALL original low (degree 11/12) induced K_k join (K_r disjoint union K_1), k>=4,r>=2, are excluded; k=3 works when u has degree11. The condition k+r may be large, but the proof does not rely on clique-number bounds.

## Apply to the far partial rim

Use the definitions and explicitly repository-dependent no-low-K8 step of GLOBAL_CLIQUE_RIM_CARRIER_CHARGE.md Sections 8–9: let J be any family of expanded vacancy-orbit IDs, B union of its vacancy supports, A=V-B. For u in A at original distance>2 from H with some B neighbour, exactly one page is crossed, that full rim consists of original d12 vertices in a single actual orbit from J, its clique size k is 3,4,5, and the other page is wholly A. The only zero contribution to e(A,B)+L(A)-6J_* was original degree11 u, k=5. Section9 rigorously produced TWO adjacent low universal carriers w,z, each complete to D and nonadjacent to u, where D is that K5 rim, using the repository no-low-K8 bound. Thus these eight vertices are exactly the induced patch of the general lemma (k=5,r=2,q=11). Contradiction. We need not try to charge the exterior palette rows at all: G-u's proper colouring supplies the needed SDR. Equivalently the previous note's uniform-list conclusion would make Q=K7 itself uncolourable in the restriction of a proper G-u colouring, an immediate contradiction.

Therefore **every far partial vertex in A pays at least one unit of cut deficit**. In fact the old cut inequality strengthens to
    |F_p| + 10P_* + 12C_* + 2b_A
      <= |F_i intersect L| + sum_{u in A intersect K2}
           [d_B(u)+1_L(u)-q_+(u)-6j_A(u)].
Here F_p,F_i, P_*,C_*,b_A,j_A and K2 have the exact meanings of Section8 of the preceding note. The bound holds simultaneously for any J and arbitrary n, with no summing over different exterior colourings. The high-free zero-cost K5 L patch is now eliminated, not merely a residual palette invariant. The elimination of that particular partial rim uses the prior carrier geometry and repository no-low-K8, unlike the general Hall lemma which is unconditional.

This does not yet rule out large far interior L regions, nor an expanded orbit spanning V; no universal 11-colouring proof. The next bridge must pay interior L or use a different global invariant, rather than reanalyse the eliminated K5 patch.

## Strengthening: EVERY far full clique rim of size at least FOUR is impossible, including original degree12 centres

The previous K5 argument relied on adjacency of all universal carriers, including the duplicated-colour companion. We can remove that problematic adjacency requirement and improve the result to k=4 and k=5 for BOTH original degree11 and degree12 centres.

Use Sections 1–3 of GLOBAL_CLIQUE_RIM_CARRIER_CHARGE.md: actual expanded orbit X, low u absent, full page rim D=K_k exactly a common-neighbour block of reached original d12 vertices, k>=4, and every original neighbour of D low. The page connectedness argument of its Section5 forces some non-a universal carrier w (otherwise all outside tips are a-companions and the page has at most k+1+floor(k/3) vertices, impossible for k<=7). All non-a universal low carriers form an actual clique complete to D, all nonadjacent u. The general Hall lemma above forbids ANY TWO such carriers because q=11, k>=4 and all vertices low. Thus there is exactly ONE non-a universal carrier in every rooted state having such a carrier.

Make u recolourable by the actual ordinary palette exchange of Section3 (|P|=k-1>=3 suffices to choose a label unique at both w and frozen u). Recompute palettes in this attained state. Since u recolourable, all outside face tips on page D edges other than u are universal: either non-a or the sole universal a-companion. There are at most two universal carriers total, by the Hall lemma and the fact that companions partition D. There must be TWO actual outside face tips w,z: if only one, all exterior sectors other than u's single sector have equal endpoints and hence contain only that carrier, making a one-vertex separator in the completed page (or page order <=k+2). This is impossible. Thus w,z are respectively the sole non-a universal and universal a-companion, each complete to D and anticomplete to u. They CANNOT be adjacent by the same Hall lemma, without any need to prove companion adjacency by a palette exchange. Consequently the induced patch is now
    U = K_k join I_3,  I_3={u,w,z},
with all vertices original low; all D vertices original degree12.

### Three-terminal list lemma

For any k>=4, let H=K_k join I_3, D its clique and I its independent terminals. If each D list has size >=k+1 and each terminal list size >=k-1, then non-list-colourability implies that ALL D lists equal the same set S of size k+1, and ALL three terminal lists are subsets of S (whose triple intersection is empty).

Proof: Let P be the union of D lists. Pick one colour for each terminal (they need not be distinct) and forbid these at D; seek an SDR on D. The modified lists are >=k-2, so Hall can fail only on k-1 or k vertices. If |P|>=k+3, full k failure impossible. Any k-1 failure requires all k-1 original lists equal to a (k+1)-set S and the three selected colours distinct in S. There can be at most one such S among all (k-1)-subsets because any two subsets intersect. Choose a terminal colour outside S if one exists. Otherwise all terminal lists in S have size >=k-1; some two intersect (indeed 3(k-1)>k+1), so use same label at that pair. Either choice avoids failure. If |P|=k+2, full failure requires three distinct selected colours all in P, also necessary for any k-1 failure. Choose a label outside P if available; otherwise some pair of the three large lists intersect (3(k-1)>k+2), so again avoid failure. Finally |P|=k+1 forces all D lists identical S=P. If any terminal has a label outside S, assign such a label to every terminal that can take one. There are at most two remaining terminals constrained to S, whose lists intersect if two since 2(k-1)>k+1. Give them a common label, and D can use k remaining colours. If all terminals are constrained to S but share a label, same conclusion. This proves the necessary condition. No claim that each such list assignment occurs; the next paragraph eliminates it using minimal order.

For EVERY proper 11-colouring of G-U, D vertices have k+2 internal neighbours, exterior degree <=12-(k+2), so their lists are >=k+1. Terminals have k internal neighbours, exterior degree <=12-k, lists >=k-1. Since G not 11-colourable, the three-terminal lemma forces identical D lists S of size k+1 and all terminal lists contained in S, in EVERY actual exterior colouring.

### Smaller biplanar quotient closes the residual universal palette condition

In the wheel page, every rim vertex has a w or z exterior face tip on a rim edge. If no D vertex had BOTH w and z as page neighbours, the connected rim cycle would force every vertex to have the same one carrier (each rim edge has one common outside tip). Then the other carrier could not appear as ANY outside face tip on a D-page edge. This contradicts the two-carrier necessity above. Therefore some v in D has BOTH w,z as page neighbours, as well as u (the full wheel centre). The three terminals are pairwise nonadjacent in G. Delete v from BOTH pages; in the wheel page, u,w,z are cofacial on its deleted vertex link. Add the three missing terminal edges as a triangle in that face: three chords joining three boundary vertices can be drawn without crossings. Keep the other page unchanged after v's deletion. The resulting graph J is simple, biplanar, has |G|-1 vertices, and contains all original edges of G-v. By GLOBAL minimum order J has a proper 11-colouring.

Restrict that colouring to G-U. By the actual all-colourings list invariant of the preceding paragraph, every remaining D vertex and all three terminals must use colours from the SAME set S of size k+1. But in J these (k-1)+3=k+2 vertices are a CLIQUE (the original D-v, all original cross edges, and three newly added terminal edges). Impossible. This is the needed arbitrary-order contradiction, not a condition on an exterior colouring. The argument did not use no-low-K8 or BK except if needed upstream to ensure the rim equals its common-neighbour block; it applies directly whenever D is the full high-free clique rim block k>=4 (n>=12 and k<=7 by noK9).

### Consequences for an arbitrary orbit-family cut

For ANY family J of expanded vacancy orbits, a far partial outside vertex u has all its B-neighbours in one page full clique rim D, and they all belong to one chosen actual orbit. Its other page wholly A, so its rim equals the entire reached common-neighbour block. The old possibilities k=3,4,5 now reduce to **k=3 ONLY**, for both original L and original degree12 centres. (The previous full-rim high-only theorem covers size>=6; alternatively the present argument works for all full D=K_k blocks up to 7.) In particular EACH far partial original L pays TWO deficit units, each far partial original d12 pays THREE:
    **2|F_p intersect L|+3|F_p minus L|+10P_*+12C_*+2b_A**
      <= |F_i intersect L|+sum_{u in A intersect K2}
             [d_B(u)+1_L(u)-q_+(u)-6j_A(u)].
This holds for arbitrary-order G and arbitrary family J of actual orbits, even with arbitrarily many high vertices. The global cut still may have interior L charge; a full expanded orbit still possible. The k=3 case requires separate proof because a two-label clique palette cannot necessarily avoid the duplicate labels at two low carriers; the k>=4 Hall-and-triangle argument does not claim otherwise.
