# Two K7s impossible in the order-20, 76-edge profile

29 December 2026, 01:46 UTC. **Derived hand lemma, unreviewed externally.** It uses [DISJOINT_K7_SMALL_F.md](DISJOINT_K7_SMALL_F.md) and [K7_AT_MOST_ONE_LOW.md](K7_AT_MOST_ONE_LOW.md), hence the finite order≤19 classification. No BK9 and no biplanarity needed. It sharpens the only remaining small-carrier profile and strengthens hereditary pruning.

Suppose F is vertex-8-critical on 20 vertices, max degree≤8, e=76 (there are exactly twelve degree-eight and eight degree-seven vertices). If it contains two K7s P,Q, they are disjoint by the first lemma. Each contains at least six degree-eight vertices by the second. Thus they each contain exactly six degree-eight and one degree-seven vertex, and all six vertices of R=F−(P∪Q) have degree seven.

Let r=e(P,Q). Each clique has exactly 13 exterior edges, so e(P,R)=e(Q,R)=13−r. The degree sum on R is 42; equivalently the whole graph edge count shows

    e(R)=8+r,        0≤r≤7.

For every x∈R, e(R−x)≤10 (there are five remaining vertices), so

    r≤2+d_R(x).

Furthermore d_P(x),d_Q(x)≤5 for all x∈R, since six neighbours in either K7 would create another K7 overlapping it in six vertices, forbidden.

## Colouring extension

Give the six R vertices distinct colours, leaving one unused colour among seven. We will colour P with all seven distinct and then Q with all seven distinct.

For any p∈P put b(p)=d_Q(p)≤2, hence d_R(p)≤2−b(p). Forbid the colours of actual R-neighbours of p. Additionally forbid the colour of x∈R whenever

    b(p)+d_Q(x)≥6.

This ensures that after P is coloured, every colour appears on vertices adjacent to at most five vertices of Q: if colour c occurs on both p in P and x in R then their combined Q-neighbour count is≤5 by the extra rule; if c occurs only on P it sees≤2 Q vertices.

We show Hall for P's lists.

* Each p with b=0 has at most two forbidden colours; each p with b=1 has at most one original forbidden plus at most floor((13−r)/5)≤2 additional colours, since an additional forbid needs d_Q(x)≥5 and ∑_{x∈R}d_Q(x)=13−r. Each p with b=2 has no original forbid and at most floor((13−r)/4)≤3 additional colours. Thus all lists have length≥4.
* At most three P vertices have lists of length four. Indeed if r≤3, only vertices with b>0 could have length four, and there are at most r. If r≥4, then (13−r)/5<2, so b=1 vertices have at most two forbidden colours; only b=2 vertices could have length four, and there are at most floor(r/2)≤3.
* Every colour is forbidden on at most five P vertices. The unused R colour is forbidden nowhere. For a colour of x∈R:
  - if d_Q(x)≤3, there are no extra forbids, so the number is≤d_P(x)≤5.
  - if d_Q(x)=4, only b=2 vertices qualify as extra forbids, so the number is≤d_P(x)+floor(r/2)=3−d_R(x)+floor(r/2)≤3−d_R(x)+(d_R(x)+2)/2≤4.
  - if d_Q(x)=5, extra forbids are vertices with b≥1, so the number is≤d_P(x)+r=2−d_R(x)+r≤4.

Consequently any subset of at most four vertices of P has at least as many colours in its union of lists (each list≥4); any subset of five has at least one list≥5; any subset of six or seven has ALL seven colours in its union (no colour forbidden by ≥6 P vertices). Hall gives a proper P colouring obeying the extra forbids.

Now each Q vertex forbids at most two colours (degree≤8 and six internal clique neighbours), so each of its lists has size≥5. By construction each colour is forbidden by at most five Q vertices. Thus subsets of at most five vertices satisfy Hall by individual list length, and all subsets of size six or seven have all seven colours in their union. Hall gives a proper Q colouring, completing a 7-colouring of F! Contradiction.

## Conclusion

In the sole order-20, 76-edge critical profile of carrier order eleven, there must be a K7 by ORDER20_76_NO_K7, and there is **exactly one K7** by this lemma. It has six or seven degree-eight vertices. For K7 generation with Q=complement(F−C), this means an independent set of size seven in Q is forbidden, not just an independent set of size eight. This permits stronger hereditary pruning (reject partial graphs satisfying vertex cover≤r−7). It may also simplify Tutte matching obstruction analysis. The K7 case remains to be fully excluded; no universal bound claimed.
