# Exact arbitrary-branch peeling and cheap high-core port selection

30 Dec 2026. Conditional BK9 for final payoff; geometric peeling statement unconditional. Extends FULL_GALLAI_ANNIHILATION_BARRIER to a direct finite-in-terminal-count, arbitrary-order stopping test which does not require whole quotient collapse or page connectivity.

Let H=G−D, u annihilation gate with forced rainbow N_H(u) in every H−u coloring. Eligible graph component E containing u, S=N_H(u)∩E. Let branches be components of E−u. For a terminal v∈S define Z_v to consist of v plus all connected components K of E−N_H[u] whose ONLY terminal neighbor is v. These private stranded patches are pairwise disjoint; they may each have arbitrary order. Any K with >=2 terminal neighbors is not counted in Z_v. Let J=H−E as before.

## 1. Pair across branches peels ALL eligible E except the two stranded patches

Choose a,b∈S in DIFFERENT branches, so nonadjacent. In (H−u)/(a=b) pin merged port p. Every other terminal loses u, so current degree<=10 and can greedily peel. Every connected K component of E−N_H[u] having a nonport terminal neighbor can then peel by propagation (every vertex originally current<=11, and an adjacent peeled vertex gives slack). Each K in E−N_H[u] had at least one terminal neighbor by connectedness. If its full terminal set is contained in {a,b}, it cannot contact both (would connect different branches in E−u), so it is precisely one of the private stranded K. Thus the following set is GUARANTEED deleted, even before continuing bootstrap:

    E − (Z_a ∪ Z_b)         [u already removed].

No high-neighbor requirements for this assertion, and no original graph restoration needed: coloring the quotient of H−u and restoring greedy removals contradicts its forced rainbow. Additional deletions from Z patches may occur by duplicate savings or other activation; not assumed. In particular every complete unchosen branch, all cross-matched connector interiors with at most one port, and every unary component attached to any other terminal is swallowed. This is stronger than simply peeling unchosen branches.

## 2. Exact upper bound for surviving high degree

For every original high h∈J define d0(h)=d_J(h), c_v(h)=|N_H(h)∩Z_v|. After above peeling,

    degree_Q(h) <= d0(h)+c_a(h)+c_b(h)−1_{h adjacent BOTH a,b}.

The last is duplicate saving in merging ports. All nonmerged vertices remaining of E are ordinary-current≤11 (even original highs lowered), and other original lows of J remain degree≤12. Hence the only possible high+port core consists of merged p and original highs of J satisfying upper bound≥13. This is directly computable from actual stall regardless of total order. Retained high adjacency to p is simply adjacency to a or b. If core induced graph on these high candidates plus p is 3-colorable, the terminal quotient is 11-colorable by QUOTIENT_HIGH_CORE_BK. In fact can delete high candidates known degree<=12 before testing; allowing extra candidates conservative. This gives exact all-order sufficient criterion on at most ten terminal choices, NOT a scan of original graph orders, and no need wait for later avalanche.

K4 example: if pair upper bound lowers TWO distinct original highs to <=12 (unless already in D/E), the core at most2 high+p automatically 3-colorable. If it lowers one, and a,b BOTH miss some remaining high j, share p with j in high triangle; again works. If J already has <=3 highs, analogous same core test. This also works for arbitrary H using its actual 3-colorable residual candidate graph.

## 3. Weighted selection bounds

Stranded sets disjoint, so for each h and ANY nonnegative weights lambda_h on surviving original highs, sum over terminals of C_v=sum_h lambda_h c_v(h) <=sum_h lambda_h d_E(h). For any two branches with m_i,m_j terminals, take minimum weighted-cost terminal in each; total cost <= (sum costs in branch i)/m_i + (sum costs in branch j)/m_j. For compatibility with a particular seed high j0, restrict to terminals missing j0 within each branch; same bound on restricted terminal set (each selected port misses j0). If t branches all contain compatible terminals, unweighted choose each branch's minimum h-cost then choose two cheapest distinct branches; their cost sum <=2/t times sum of all branch minima. Thus if many cheap compatible terminals relative to E-high contact budget, at least one high lowering is unavoidable for some pair. Concrete simple condition: if d0(h)<=12 and there are two compatible terminals in distinct branches whose private patches have ZERO h-contact, h lowered, and in K4 remaining-3 case port misses j0. Number of positive-cost terminals <=d_E(h) because private patches disjoint, so if compatible terminal count minus d_E(h) exceeds largest branch's terminal count, such pair guaranteed. More generally compare two branch minima to 12−d0(h) and actual duplicate savings.

This is intended to combine with K_sep/root subsidy and next-shell block activation, not assume good selection exists in every arbitrary high graph.

## 4. Connection to deficit and block-source charge

After selected guaranteed deletions, ordinary J apex of any swallowed all-low block not containing u with two deleted endpoints peels by GALLAI_BLOCK_NEXT_SHELL_ACTIVATION; high such apex receives further savings. Can keep greedy/degree-list avalanche until terminal, then apply BOOTSTRAP_DEFICIT_BARRIER on ALL deleted originals including D exactly as before. Only H−u restoration required. In particular if D already contains many degree11 roots, the original deficit threshold l<=2 for a two-page connected terminal region can now be reached without needing retain a nonzero affine profile through the gate, by a cheap pair selected on branch costs. This bridges actual annihilation and quotient rather than treating them as separate approaches.

Remaining all-order question: force existence of a qualifying pair/high seed core OR global page linking/deficit contradiction. Universal upper bound remains12.
