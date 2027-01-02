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
