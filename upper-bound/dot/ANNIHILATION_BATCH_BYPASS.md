# Avoid first singleton annihilation by alternate AT batches

30 Dec 2026, 07:31 UTC. **Direct arbitrary-length bypass of the first-affine-annihilation obstruction**. Instead of only classifying frozen closed neighborhoods, choose an alternative degree-AT batch retaining NONZERO total (or directly paying) when the natural greedy singleton would erase the actual boundary vector. Unconditional. Uses exact moment transfer and actual criticality; not graph-order enumeration.

## Setting

Let A partial-payment region, H=G−A. Suppose some actual boundary profile with nonzero w is annihilated by legal greedy singleton u. By FIRST_AFFINE_ANNIHILATION, d_H(u)=10 and for this profile

    w_z=s [z in N_H[u]],  s=sum_A p !=0.

Every proper 11-coloring of H−u has N_H(u) (ten vertices) rainbow. Normalize w/s=indicator of X=N_H[u]. Call a vertex eligible for degree batch if current d_H<=11. All original low neighbors of u are eligible (nonzero w implies A contact). A batch B entirely eligible has degree lists; at u if included it has an extra list color. We compare exact AT transfer T in DEGREE_AT_AFFINE_BATCH_MOMENTS; new profile total is s−sum_B T. If nonzero, boundary cannot vanish in proper remaining exterior. May grow further.

## 1. Induced P3 among eligible u-neighbors: diamond bypass

If three eligible u-neighbors a,b,c induce path a−b−c, take B={u,a,b,c}, induced diamond. Here w=s on all four. Use polynomial P=(U−A)(U−B)(U−C)(A−B)(B−C). Allowed alpha=(1,1,2,1) on (u,a,b,c): degree-list caps at least (3,1,2,1) since u strict. Direct expansion gives c_alpha=1 and coefficients of (U+A+B+C)P at alpha+e_i exactly (0,1,0,1). Thus T=(0,s,0,s), new internal weights at endpoints a,c are −s, at u,b zero, **new total s−2s=−s nonzero**. This bypasses annihilation without absorbing u first. The usual u-first then others would have total0; difference gives additional profile on batch.

In particular at a genuinely nonzero-total-preserving stall, the graph of eligible u-neighbors MUST be a disjoint union of cliques (no induced P3). This is stronger dynamically than one-spare rainbow classification, which permits two joined/shared cliques statically.

## 2. Induced even cycle containing u, arbitrary length

Let B induced even cycle length l>=4, all vertices eligible, containing u. Only u and its two cycle neighbors lie in X, so w=s at exactly these three. Central all1 AT exponent allowed. Even-cycle transfer T_i=(w_i+sigma_i sum_z sigma_z w_z)/2, sigma alternating. Since sum sigma=0, sum T=(sum w)/2=3s/2. **New total = −s/2 !=0.** Works at ANY length, no need full payment at all new positions, uses partial-payment propagation.

## 3. Even cycle avoiding u with contacts to X

Let B induced even cycle, eligible, excluding u. Let k be number of its vertices adjacent to u (in X), k_+,k_- in two parity classes, D=k_+−k_-. Old w=s on these k, zero elsewhere. Then sum T=ks/2, and aggregate at u after absorbing B becomes

    w'_u = s − sum_(z in B∩N(u)) T_z
         = s (1−(k+D²)/2).

If k>=1, u is now slack (current <=9) and any nonzero w'_u pays. Thus directly pays if k>=3 or k=2 same parity. If k=1, w'_u=0 but new total s/2 nonzero, bypass even if subsequently absorb u with zero coefficient. If k=0, profile unchanged. Only k=2 opposite parity exceptional: new total0.

In that opposite-contact case T equals s/2 at the two marked vertices a,b, zero elsewhere. For all actual new boundary weights to vanish, EACH exterior vertex of X−B (9 positions incl u) must adjacent BOTH a,b, and no other outside vertex adjacent either. Since a,b each have 2 B-neighbors and current<=11, their remaining neighborhoods exactly these 9 vertices. If a,b nonadjacent, any other two eligible u-neighbors induce C4 or diamond with them, contradicting one-spare classification. Thus if at least FOUR eligible u-neighbors, k=2 opposite nonadjacent case retains nonzero boundary (although not total). If a,b adjacent then both universal to remaining eligible u-neighbors, whose graph by the same classification must be clique (two universal vertices preclude nonclique two-block). In particular u original low with at most3 original high neighbors has >=7 original low eligible neighbors, hence all-low K8 with u forbidden by Theorem16. Thus in this subcase also cannot annihilate entire boundary. These strengthenings rely on N_H(u) forced rainbow and one-spare degree+1 lists; do not assume nonzero total in k=2 opposite case.

## 4. Same-parity chord bypass with three marked neighbor positions, arbitrary path lengths

Let B be an even cycle with exactly one chord u−t, endpoints same parity, no other edges. All vertices eligible. Both cycle paths u-to-t have even length. X meets B in u,t and the two cyclic neighbors a,b of u (4 vertices). Orient cycle 0=u, t at even index j, chord factor X_0−X_j. Let alpha equal all1 on cyclic vertices except t exponent2 (u exponent1). This meets degree-list caps (chord endpoints caps>=2), and c_alpha=−1 (same-parity chord formula). Old w=s on u,t,1,l−1, others0.

T_t=0: numerator is coefficient of (sum w_i X_i)P_B at alpha+e_t. For i=t summand is s*c_alpha=−s. For i≠t, target has exponent3 at t, so only −X_t chord term can contribute (cycle polynomial max2 at t). Thus coefficients for i=0,1,l−1 are negatives of cycle coefficients at 1+e_t−e_i, namely −1,+1,+1 by alternating parity. Their sum with −1 gives0. Translation invariance identity sum_i(alpha_i+1)T_i=sum_i w_i=4s, all alpha_i+1=2 except t=3, T_t=0, hence sum T=2s. **New total −s nonzero.** No cap on either path length, exact one AT choice suffices.

## 5. Three distinct neighbor clusters cannot all meet the same eligible exterior component in a maximal preservation stall

Assume eligible u-neighbors induce disjoint clique clusters (else §1 bypass). Let K be connected component of degree-batch-eligible vertices OUTSIDE X. If K touches three different neighbor clusters, choose independent a,b,c∈N(u), one from each contacted cluster, having neighbors in K. Take inclusion-minimal connected induced S inside K∪{a,b,c} containing these three terminals. Thus S∩X={a,b,c}.

**Elementary minimal-connector classification.** Every nonterminal of S is a cutvertex, else delete it. For each block Q of S, every vertex of Q either is a terminal or has attached component outside Q containing a terminal (else branch could be deleted), with distinct witnesses for distinct block vertices by block-cut tree. Thus |Q|<=3, each block edge or triangle. If triangle exists, its three distinct attachment/terminal directions use all three terminals; no second triangle block possible (one direction would require two terminals), no branches beyond one path to each terminal. Thus S is triangle with three internally disjoint arms to terminals, arms length0 allowed. If no triangle, S tree, all leaves terminals; either three leaves or a path with one terminal internal and two terminal endpoints.

* Three-leaf tree or triangle-with-arms: deleting any pair of terminals leaves connected graph containing third. Fix any proper H−u coloring outside S. Nonterminals have degree lists (current<=11), terminals degree+1 lists since lose u. Every LIST label at a terminal can actually be prescribed: after fixing one terminal, remaining connected S retains surplus at another terminal (terminals independent) and greedily degree-colors. Since N_H(u) rainbow, three terminal lists lie in palette of at most FOUR colors (other 7 u-neighbors fixed). Each terminal list >=2, so two share a label. Give both same label (nonadjacent), then color remaining connected graph with third surplus terminal. Contradiction to rainbow. Handles connector directly, no AT needed.
* S path with middle terminal t and leaf terminals a,b. If either t-to-a or t-to-b segment has even length, it with u gives induced EVEN cycle through u (no other X vertices on segment); use §2 bypass. Otherwise both segment lengths odd (at least3 since independent terminals), S+u is even cycle with same-parity chord u-t; old w=s exactly on four specified vertices. Apply §4 bypass.

Thus whenever K touches >=3 neighbor clusters, either contradiction or actual free batch retaining nonzero s. No bound on K or path lengths. In a maximal stall where greedy u would annihilate and no such alternate nonzero-total batch available, each eligible outside component must touch AT MOST TWO eligible neighbor clusters. Any induced path through outside X between independent eligible neighbors must have odd length (else §2). This is a global connectedness restriction on arbitrarily large eligible frontier components, not a local order scan.

## 6. Scope / next target

Seek to prove actual biplanar critical graph cannot have a prospective annihilation gate with eligible neighbors clique-clustered and every eligible exterior comp attaching at most two clusters via odd paths, unless quotient repair or high removal available. Two planar link cycles and prior root-subsidy/twin-stall budget natural constraints. This file avoids having to prove a particular greedy trajectory noncanceling: ANY first annihilation exhibiting these configurations can be replaced by explicit batch with nonzero actual total. Boundary preservation remaining configurations not proved. Universal bound remains12.

## 7. Stronger and simpler terminal-component obstruction (no bypass needed)

Section 5 can in fact be sharpened: take the WHOLE connected eligible outside component K and its selected terminals, rather than minimize the connector. Every selected terminal has a K-neighbor; deleting ANY subset of terminals leaves K plus remaining terminals connected. Thus the rainbow list argument directly handles all attachments, even if a minimal connector would be a path with middle terminal. This yields stronger actual necessary constraints, while §§1–4 still supply explicit alternate growth batches.

Let eligible u-neighbor graph be disjoint clique clusters. K a component of current-degree<=11 graph outside X. For any selected terminal subset J⊆N_H(u) with each terminal eligible and adjacent K, fix a proper H−u coloring outside S=K∪J. Nonterminals K degree-list or larger; at terminals extra>=1. Every terminal list label individually usable: precolor that terminal, remainder connected containing another surplus terminal, greedily color (for |J|>=2). Hence union terminal lists contained in at most |J|+1 labels (the 10−|J| other u-neighbors fixed rainbow).

If J contains three independent terminals, each list ≥2, union ≤4, some pair shares label. Give two same label, they nonadjacent; remaining connected with third surplus, colors. Contradiction. **No K touches three different clusters at all** in an actual annihilation configuration (not just a preserving-stall possibility).

If K touches two clusters and has >=3 terminal contacts, choose two a1,a2 from one cluster and b from other. Lists at a1,a2 have size>=3 (neighbor in K and adjacent other terminal), b list>=2, palette<=4; there is common color between b and either a1 or a2 (3+2>4). This pair nonadjacent, precolor equal, K plus third surplus terminal connected, color. Contradiction. Thus **if K contacts two distinct eligible neighbor clusters, it touches EXACTLY ONE vertex of each** (two terminal vertices total). It may touch arbitrarily many vertices of a SINGLE cluster.

For such two terminals a,b nonadjacent, take S=K+a+b. Their lists each >=1+#K-neighbors, both at least2, both contained in a common at-most-3 palette by same reasoning. Hence each has at most2 K-neighbors, and lists intersect. Precolor a,b any common color c. K must be uncolorable (otherwise duplicate u neighbor). If some K vertex adjacent both terminals, their equal colors remove only ONE label for two incident edges, giving degree-list surplus, so K colors by connected greedy. Consequently no common K-neighbor. Also K connected degree-list noncolorable implies K is Gallai tree, with all residual lists tight and canonical palettes. In particular every K vertex touching a terminal had augmented list size exactly d_K+1, containing each shared terminal color c; other K vertices exact degree-size.

So a two-cluster outside component is a Gallai tree with two nonadjacent ports, each touching at most2 distinct K vertices, port contact sets disjoint. This is an all-order structural restriction on arbitrarily large eligible components that surround an annihilation gate. It strengthens §5's alternative-batch theorem, rather than using a graph-order test. For a preservation-maximal stall, even a one-cluster K must be Gallai: all its aggregate weights are zero (outside X), so any non-Gallai degree-list K can be freely absorbed by zero extension without changing nonzero s/w on X (partial-payment propagation).

The remaining multi-component geometry is that of cliques joined through Gallai trees with at most two terminal contacts between distinct clusters. Subsequent note PARTIAL_PORT_GALLAI_BAD_PALETTE refines the tree/channel patterns further. Need still force nonzero s to a terminal contradiction in G; no all-order proof yet.
