# Counting the missing slots of a rainbow support

**Result.** In a smallest 12-critical biplanar counterexample, a proper heavy C5 endblock requires at least **six units of excess degree** on its nine common high neighbours. A whole heavy C5 requires at least **fifteen units**, and each of its nine high neighbours has degree at least 13. These conclusions do not assume an upper bound on degrees. Any selected family with p proper and w whole heavy pentagons consequently satisfies **Q ≥ 2p+5w**, even with arbitrary overlap of the high supports. These are necessary restrictions, not a proof of the universal bound 11.

## Occupied colours are not free interchangeable slots

Let T be a low clique of order r with its common outside set B, or the noncut path/whole cycle of a heavy C5. In the latter cases r=4,5 respectively and B is the nine actual common high neighbours, not the proper block's cut vertex. Every member of B has r neighbours in T. Put m=|B|, q_v=d_G(v)−12 (allowing −1 on a low cut vertex), and k=11−m. A repeat on B suffices to extend T: for a clique take its remaining distinct colours, and for a heavy pentagon use the three colours thereby not used on B. Only the two endpoints of a proper path have the extra cut neighbour; each can lose at most one colour there. Hence every proper eleven-colouring of G−T paints B in m distinct colours. Fix one such colouring φ.

Let S={v∈B:q_v≤r−2}. Keep the colouring of G−(T∪S) fixed and consider the usual available lists L(v) for v∈S. The list at v has size at least r−1+d_S(v)−q_v, which exceeds d_S(v). Three restrictions hold:

1. Every v has its original colour φ(v) available.
2. Any colour in a list can be preassigned at that site, or at two nonadjacent sites sharing it, and the rest painted greedily. Thus each colour's set of available sites in S must be a clique. Moreover **every colour φ(w) of a frozen w∈B−S is unavailable in every S list**: if v is adjacent to w this is automatic, and otherwise assigning that hue at v and greedily finishing S would create a repeat on B.
3. For each u∈S, its original colour can be available only in the closed neighbourhood N_S[u], since it is available at u. The available sites of this colour number at most ω(G[N_S[u]]). Each of the k spare colours not used by φ on B is available at at most ω(G[S]) sites.

Define `κ(S) = Σ_{u∈S}(d_S(u)+1−ω(G[N_S[u]]))`, and use clique number zero on the empty graph. Summing the demands by vertices and the capacities by colours yields

    Σ_{v∈S} q_v ≥ (r−2)|S| + κ(S) − k·ω(G[S]).

There is also a per-site restriction: at most d_S(v)+1+k colours can be available, so every safe v has q_v≥r−2−k. The colour-capacity step refines the earlier [exterior list argument](../2026-12-09-four-twin-support-profiles/) by reserving the frozen colours and charging each occupied hue only against the clique number of its owner's closed neighbourhood. It does not assume colours available for different vertices can be chosen independently.

With b=|B−S|, each non-safe site has q_v≥r−1. Therefore the stronger truncated form also holds:

    Σ_{v∈B} min(q_v,r−1) ≥ (r−2)m + b + κ(S) − k·ω(G[S]).

## Pentagons and four-twin regions

For a heavy pentagon, m=9, k=2, and ω(B)≤6 because T has an edge fully joined to B and K9 is not biplanar. A proper pentagon (r=4) has Σ min(q_v,3)≥6+b+κ(S). A whole pentagon (r=5) has Σ min(q_v,4)≥15+b+κ(S); its safe sites all have q_v≥1 by the per-site bound, and so do its non-safe sites. The latter excludes a whole heavy C5 even when all nine support degrees are allowed to reach **13**. No graph atlas is needed for these bounds.

For four low true twins, r=4, m=8 and k=3. If the common outside graph B is triangle-free, the signed excess obeys Σ_B q_v≥10+b+κ(S), without a maximum degree assumption. The sum of positive excesses is larger by the number of low sites in B. Even without triangle-freeness, ω(B)≤4 gives Σ_B q_v≥4+b+κ(S).

For a family of pentagons, the noncut paths and whole low cycles counted are disjoint. At a high vertex of excess q, let a,b denote the number of proper and whole supports containing it. Then 4a+5b≤12+q. Its total truncated charge is a·min(q,3)+b·min(q,4), at most 3q:
- q≤3: a+b≤3.
- q=4: the cost 4a+5b≤16 gives a·3+b·4≤12 (check b=0,1,2,3).
- q≥5: the charge is at most (4/5)(12+q)≤3q.

Summing gives the stated **Q≥2p+5w**. This avoids charging a high site as though its excess were independently available each time it appears.

## A proper pentagon with all nine support degrees at most 13

In this case every site of A=B is safe (q∈{0,1}). A site's permitted slots are its own hue, the original hues of its A-neighbours, and the two spare hues not used on A. Its list lacks at most q of these slots. Therefore every site offers at least one spare hue. Partition the sites into X₁ (offers only spare hue one), X₂ (only two), and X₀ (both). Each of X₁,X₂ is a clique, X₀ is adjacent to every site, and any nonedge is across X₁ and X₂.

For a nonedge uv across X₁ and X₂, both sites omit exactly one spare hue; both must offer all their original neighbour hues. They cannot have a common neighbour w in A, or both could take φ(w). Since ω(A)≤6, a nonedge exists, so X₀ is empty. If uv is one nonedge, v cannot meet any other vertex of u's clique (it would be a common neighbour of u and v). Every other member of v's clique is then nonadjacent to every member of u's clique by the same argument. Thus **A is a disjoint union of two cliques, of orders 3+6 or 4+5, and all nine support sites have degree exactly 13**. This is an actual neighbourhood restriction, not just a two-colour palette for a fixed drawing.

The split gives a further exterior restriction. Remove T and A. If the two cliques of A have orders p and q with p+q=9, each site of the p-clique has exactly q+1 remaining neighbours, and each site of the q-clique has p+1. In every proper eleven-colouring of this smaller exterior their list unions are disjoint (otherwise a repeat extends), and the two unions have sizes exactly p+1 and q+1, summing to eleven. Thus their outside neighbour sets are disjoint and each sees the entire opposite palette. Each outside site adjacent to A sees **all ten alternate colours** in the remaining exterior: an individual recolouring across the palettes would violate disjointness, and a recolouring within its palette would repeat a hue at one of its actual A-neighbours and change that neighbour's required full spectrum. In particular the low cut vertex z cannot meet A at all: it already loses its two T-neighbours on deletion and would have at most eight neighbours in the remaining exterior if it also met A, too few to see ten colours. This is a separate rigid surviving case to investigate, not a conclusion of nonbiplanarity.

## A general two-spare-colour corollary

The split proof just used has a second application independent of the pentagon. Whenever all sites of B are safe, there are exactly two spare colours and each site can omit at most one of its permitted slots, the two spare eligibility sets cover B. If B is not complete, the nonedge argument above forces B to be the disjoint union of two nonempty cliques, and **no site can omit zero slots** (such a site would offer both spare colours and be universal, forbidden by any nonedge's common-neighbour test). Here “zero slots” can be guaranteed by a site's **upper bound** on omissions.

For a three-site low twin clique T, B has order nine, and the permitted-slot surplus bound at a site is 1+q_v. If all high sites of B have degree 12, that bound is one on the high sites and zero on any degree-11 site. Since omega(B)≤5, B is not complete. It follows that all its sites are high and B=K4 disjoint union K5. In particular a proper heavy K4 endblock (whose B includes a low cut vertex) cannot have zero excess on its high support. A whole heavy K3 component has exactly the two-clique boundary proved by the earlier [finite verification](../2026-12-09-three-twin-zero-excess/). This is a short analytic derivation of that case and an independent check of the catalogue. For a clique core r≥4 at zero support excess the same idea is even simpler: there are r−1 spare colours and every site offers all but at most one, so any two sites share some spare colour and B would be complete.

## The two-clique degree-13 control and its exterior cost

The [14/57 control](proper-degree13-control.json) retains the whole low pentagon, joins its four noncut vertices to K5 disjoint union K4, and has a literal split with 30+27 edges. The [checker](verify-control.py) also verifies that no nonedge between its two support cliques routes through even the whole local five-site rim on both pages. This graph has chromatic number seven and does **not** have the prescribed high-site degrees or a critical exterior. It rules out an attempt to discard the 5+4 support *solely* on the inherited local geometry and the two-page route condition. No analogous verdict is claimed here for the 6+3 support.

In the actual critical configuration let the two support sizes be p≥q, with p+q=9 and p∈{5,6}. Their disjoint exterior sets U_p,U_q have respective palettes of q+1 and p+1 colours. For each pair of opposite colours, the corresponding marked sites are in one bichromatic component of the exterior (a separating swap would give a shared colour). Let Y be the union of these components, and let ℓ be the number of its unmarked vertices. Then

    e(Y) ≥ (p+1)|U_p|+(q+1)|U_q|+ℓ−(p+1)(q+1).

This counts tree edges in colour-pair components, whose edge sets are disjoint. For a bipartite upper count put each support clique opposite its outside-neighbour palette and keep the p(q+1)+q(p+1) actual exterior contacts. Add the four low path sites. If p=6, put them all opposite that six-clique, keeping 24 joins. If p=5, alternate their sides, keeping 18 joins plus the three path edges. Bipartite Euler on the two pages gives e(Y)≤4|V(Y)|−c, with c=25 in the 6+3 case and c=26 in the 5+4 case. The same upper bound with V(Y) replaced by U_p∪U_q bounds the direct cross edges there.

For example, if the marked exterior sites also have degree at most 13, each can meet at most three support sites because it sees all ten alternate colours outside. In case 6+3, the two marked sets have at least 8 and 7 sites; in case 5+4 they have at least 10 and 12 (each colour there must serve at least four or five support sites). The combined Euler and component bounds then require at least 7 helpers in case 6+3, and at least 10 in case 5+4. This is a necessary exterior cost, not an exclusion of the two-clique case.


## Equality in the pentagon excess bound

If a proper pentagon has total support excess exactly six, or a whole pentagon has exactly fifteen, the truncated bound forces no non-safe site, support clique number exactly six, and κ(A)=0. The last equality says that each closed neighbourhood in A is a clique; equivalently A is a disjoint union of cliques, since an induced two-edge path would violate that condition at its centre. Thus there is a K6 and the three residual sites are anticomplete to it.

The two spare colours must each be offered on exactly six sites; their eligibility cliques therefore both equal that K6 (two such components cannot fit in nine sites). Each residual site omits both spare slots. The per-site surplus bound then requires q_v≥2 on the residual sites in the proper case and q_v≥3 in the whole case; in the whole case even the K6 sites require q_v≥1. The exact sum forces: **proper = six degree-12 sites and three degree-14 sites**; **whole = six degree-13 sites and three degree-15 sites**, in that support partition. A support with no K6 already pays at least eight units for a proper pentagon or seventeen for a whole one. Thus the equality search is a fixed six-clique with three outside sites, not all support graphs or all allocations of degree excess.



## The cut vertex charges against missing actual support edges

Let T=K_r be the r noncut twins of a proper heavy clique endblock, with low cut vertex z and common high-neighbour set A. Use B=A∪{z}, so there are r−1 spare colours. The cut vertex z is safe and its omission allowance is 1+q_z=0. It therefore offers **every** spare colour.

Any a∈A not adjacent to z cannot offer a spare colour (otherwise it shares one with z). If a is safe, that costs r−1 omissions, hence q_a≥r−2. If it is not safe, q_a≥r−1 already. Moreover the number of such nonneighbours in A is exactly `d_G(z, V(G)−(T∪A∪{z}))`: z has degree eleven, sees all r sites of T and A has size 11−r. This exterior degree counts at least one low neighbour in a different block. In particular a proper heavy K4 has an actual support site of degree at least 13, and a proper heavy K5 has one of degree at least 14. No colouring of the cut itself was selected to force this.

This can be summed for one size of proper block without overcharging overlaps. For all selected proper K4 endblocks, count one unit for each nonadjacent high site to its cut. A vertex of positive excess q belongs to at most floor((12+q)/3) such noncut cores' supports, which is at most 4q. Hence the sum of the cut exterior degrees in the display above is at most 4Q. For proper K5 endblocks instead count two units and use charge min(q,2) per membership. With four low contacts per membership this costs at most `floor((12+q)/4)·min(q,2)≤3q`. Thus twice the corresponding sum of cut exterior degrees is at most 3Q. A cut used by several blocks is counted once per selected block, with the exterior degree defined separately for each block. This uses actual missing support contacts, not just a bound on the independence number of the support.
