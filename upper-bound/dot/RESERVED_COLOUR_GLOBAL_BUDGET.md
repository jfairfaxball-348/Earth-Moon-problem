# Reserved-colour transversal with a global neighbour budget

29 Dec 2026, 02:59 UTC. **Derived all-order improvement of PRECOLOUR_MULTI_MEMBER_SEEDS, unreviewed.** In the hypothetical minimal counterexample G with H 4-colourable, assume all residual member pair overlaps <=5 and all low 8-critical members of maxdegree8 have order >=n0=22 (current finite classification and Theorem 16/Catlin exclusion). No bound on triple overlaps. Fix a proper four-colouring of H and a colour j; let N_j be the set of distinct low vertices adjacent to at least one high vertex coloured j, and T=|N_j|. Call a low vertex's pair with colour k H-open if it has no H-neighbour of colour k.

## 1. Budget up to 33, with preselection of the unique fully j-supported member

If T<=n0−1 (=21), no special preselection is needed. More generally suppose
    T < 2 n0 − 10  (=34)
and for this H colouring no member fully sees all four H colours at every vertex. This second condition follows, for example, from q(H)=6|H|−e(H)<51, since such a member F would send >=4|F| edges to H, giving q(H)>=12+e(F)−2|F|>=51.

A member with no j-open vertex is entirely in N_j. There is at most one such F: two would have union order >=2n0−5=39 >T by pair-overlap bound. If it exists, choose any one of its H-open pairs (necessarily colour not j), precolour its low vertex, and mark ALL members containing it hit. If it does not exist, start without any low precolouring. Now greedily precolour a vertex in two currently unhit members, mark all its members hit, avoiding colour j (three available colours minus at most two already coloured neighbours outside the union). The initial precoloured vertex is counted in exactly the same bound: it lies in no unhit member. Continue until all remaining unhit members are pairwise disjoint.

For each remaining R, its j-open vertex set is identical to its H-only j-open set because all selected low vertices avoid j. Every such set nonempty, since the sole possible entirely supported member was hit. Conflict graph between these classes is underlying G adjacency; max degree <=5. If independent transversal fails, Graf–Haxell total domination witness on m parts has at most 2(m−1) vertices; consequently their total size <=10(m−1). But those m disjoint members have at least m n0−T j-open vertices, hence
    T >= m(n0−10)+10.
Since no part empty, m>=2, so T>=2n0−10=34, contradiction. If T<=21 same reasoning works even without q condition (no empty class possible). Thus transversal exists and four independent colour sets hit every critical member. Maximize the sets successively to leave a maxdegree8 residual graph; it is 7-colourable because no member survives. Contradiction.

In particular, for H=K4, q(H)=18<51, and the singleton of any one of its colours has T=d_G(w)−3. Therefore under overlap<=5, **every high vertex must have degree at least 37**. (Previous simple reserved-colour criterion required degree>=16.) This is a necessary condition only within this overlap regime; it does not exclude H=K4 with larger overlaps, or even all-four-high degrees >=37.

## 2. General preselection framework for larger budgets

For a budget T with T>=34, let m_max=floor((T−10)/(n0−10)). Any nonempty domination witness has at most m_max parts by above count. A witness of two parts has each size <=5: both parts must contain a dominator, there are <=2 dominators total, and each contributes at most5 neighbours to the other. Thus if T<3(n0−10)+10 (=46), it suffices to pre-hit every member with <=5 j-open vertices *before* doing the greedy pair seeds. Every selected pre-hit representative must be assigned a non-j H-open colour and the preselection properly coloured. Then all remaining classes have size>=6, no witness of one or two parts, m>=3 impossible.

For example, when q(H)<=41, every member has at least 51−q(H)>=10 H-open pairs in total by density. If q(H)<=36, any member with <=5 j-open pairs has >=10 non-j pairs. If this dangerous subfamily is pairwise disjoint, Haxell selects all of them using non-j colours, since conflict degree<=5. Then the preselection method proves contradiction for T<=45 (and no pair overlap >5 globally). This includes H=K4 with d_G(w)<=48, *provided the dangerous subfamily for colour w is disjoint*. Unlike the T<=33 theorem, pairwise intersection of the dangerous subfamily is a real extra hypothesis; no proof for arbitrary overlaps among dangerous members is claimed. For larger T one can likewise aim to hit all members with small j-open sets using the explicit numerical witness bound.

This is not a universal 11-colouring proof, nor a claim of literature novelty. It extends earlier threshold by counting missing colour incidences across disjoint witness classes rather than demanding at least ten from every class.