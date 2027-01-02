# Global matching slack: control unfrozen vertices and internal demand by one common energy budget

2 January 2027, 15:25 UK cycle. **Universal bound remains 12.** Direct arbitrary-order obligation: the exterior rank can vanish when the leaf support is all G, and its forced internal first-move triangles may be carried by non-tight vertices. To use the minimum-energy assumption more strongly than the page Euler average, account for every possible pairing of labels and every independently flippable component, and connect slack to genuine missing labels and structural imbalances of the required pair-edge components. The following are common-state necessary inequalities for arbitrary G,H, not a finite test and not an all-order contradiction.

## 1. Exact matching slack and component-switch imbalances

Choose actual proper G-x colouring f with x original degree11 minimizing same-group edge count E0 over all original L roots/proper 11-colourings, for specified five pairs plus singleton. Since labels may be renamed arbitrarily, this is also the global minimum over ALL matchings of five disjoint pairs among eleven labels, with one unmatched label. Let T=e(G-x), and define
    **sigma=T-11E0>=0.**
Indeed a uniformly random such matching contains any unordered pair of distinct labels with probability 1/11. E0<=T/11; and T<=6n-23 by actual Euler and original root degree. Write group pairs K_i=(a_i,b_i), singleton c, e_i=e_{a_i b_i} their internal edge counts; E0=sum_i e_i. Let C_{ij} be number of actual edges between distinct pair groups i,j, and C_{i0} number between pair i and singleton c.

For every pair i, changing matching to (a_i,c) or (b_i,c) and leaving the other label unmatched gives alternative costs >=E0, so e_{a_i c},e_{b_i c}>=e_i. Define gamma_{i0}=C_{i0}-2e_i>=0. For every two pairs i,j, switch their four labels to either cross matching; each cross matching cost >=e_i+e_j. Define gamma_{ij}=C_{ij}-2(e_i+e_j)>=0. Summation gives the EXACT budget
    **sigma = sum_i gamma_{i0} + sum_{i<j} gamma_{ij}.**          (1)
There are no unknown inter-group correction terms. This is a refinement of averaged Euler energy, not a separate bound.

All actual two-colour connected components of every paired group can be flipped independently, producing another proper G-x colouring with identical group membership, same E0, same e_i,C_{ij},gamma. It follows for each i and every actual component P of its initial pair graph, let two side vertex sets P^+,P^-. Then
    **gamma_{i0} >= sum_{P∈i} |e(P^+,c)-e(P^-,c)|.**            (2)
Here e(P^+,c) counts actual edges to singleton class, since maximization of imbalance over independent component sign flips is sum of absolute coefficients.

For i≠j write matrix M_{PQ} (P actual component of i, Q actual component of j):
    M_{PQ}=e(P^+,Q^+)+e(P^-,Q^-)-e(P^+,Q^-)-e(P^-,Q^+).
The difference between the two alternative cross matching costs in any flipped state is u^T M v for independent sign choices on components u,v. Thus
    **gamma_{ij} >= max_{u,v∈{−1,+1}} |u^T M v|
                    >= sum_P max_Q |M_{PQ}|,**
and likewise with rows/columns reversed. For the second inequality, take v random independent signs; the expectation of |sum_Q M_{PQ}v_Q| is at least max |M_{PQ}|, by conditioning on other signs and averaging the largest term; u chosen per row to realize total absolute value. This is not assuming all row optima simultaneously attainable, merely expectation.

In particular call an initial paired component UNBALANCED if its own singleton coefficient in (2) nonzero or its row/column in ANY other group matrix nonzero. Summing across pair groups, with each pair-pair gamma paying the counts of at most gamma nonzero rows and at most gamma nonzero columns,
    **number of unbalanced initial components <= 2 sigma.**   (3)
For paired edge component pq which is balanced, at every other actual pair component Q we have identical signed contact differences for p and q:
    e(p,Q^+)-e(p,Q^-)=e(q,Q^+)-e(q,Q^-),
and equal counts to singleton. If Q itself an edge, its 2x2 cross-incidence matrix has balanced diagonal difference: either no edges, four edges, or exactly two sharing an endpoint. In particular every balanced nonempty cross incidence between TWO paired-edge components contains an original triangle (one of the pair edges plus the common neighbour). This is a definite graph restriction, not a hypothesis that all edge endpoints are twins. A two-edge star may have the same signed difference without identical full neighbourhoods.

## 2. Global missing-colour capacity from averaging genuine independent recolours

Let w be any coloured vertex of G-x, current label a(w). Put d'=d_{G-x}(w), m(w)=number of labels other than a missing from its actual neighbour labels; write n_b for multiplicities of all ten other labels. Let I be ANY independent set of actual vertices of G-x. For a uniformly random label matching P (not necessarily the original min matching), the proper colouring f has cost E_P(f)>=E0. For each w∈I choose any missing label c and recolour w to c if this lowers E_P. As I independent, ALL such improving local recolours simultaneously preserve properness and their cost changes add EXACTLY (no edges between changed vertices), so the total improvement is at most E_P(f)-E0. Average over P, where expectation of available cost slack is sigma/11.

For a fixed missing c, the possible improvement is
    [n_{partner(a)} - n_{partner(c)}]_+,
with unmatched partner count interpreted as zero. If a and c matched together both terms zero (n_a=n_c=0 at w). The pair of events "c singleton and a matched b" for each other b has probability 1/(11*9)=1/99; on it gain n_b. Taking ANY missing c when it is singleton counts disjoint events across missing c, giving expected achievable improvement at least m(w)*d'/99, irrespective of any other pair choices. Thus
    **for EVERY independent I: sum_{w∈I} m(w) d'(w) <= 9 sigma.** (4)
In particular sum over the eleven actual colour classes in f (each independent):
    **sum_{w∈G-x} m(w)d'(w) <= 99 sigma.**                      (5)
This controls the extra missing-label repeat resources from ALL pairs in one proper global minimizer, not per-root repeated budgets. It does not require vertices to be near actual vacancy paths or in the leaf support.

Sharper per-vertex version using one missing c fixed (if m>0). Other nine labels have counts n_b summing d'. The events "a paired b, c paired d" for ordered distinct b,d among these nine each have probability 1/99 (after conditioning on a-b, uniform matching on remaining 9 labels with one unmatched). The improving gain on that event is (n_b-n_d)_+. Together with c singleton events, disjoint cases:
    expected improvement >= [d' + sum_{b<d}|n_b-n_d|]/99.
Therefore in (4)-(5) replace m*d' by
    F(w)=max(m*d', d'+sum_{b<d}|n_b-n_d|)
for unfrozen w, zero otherwise. For the second term the multiset of nine counts does not depend on WHICH missing colour c removed (all missing counts zero). For original d11 w not adjacent the vacancy, d'=11; if unfrozen, minimum of nine-count spread is 14 (two 2s, seven 1s; equalization by moving a unit from larger to smaller reduces spread), so F>=25. For original d12 w not adjacent vacancy, d'=12 gives spread>=18 (three 2s, six 1s), so F>=30. Any actual neighbour of the initial d11 vacancy is frozen (unique colour, missing other label would recolour and fill vacancy), so no issue with d'=10/11 there. Thus
    **25|{unfrozen original d11}| + 30|{unfrozen original d12}| <=99 sigma** (6)
even without including highs. At any stored-state proper L vacancy with E0, T same (delete degree11), hence sigma identical, and (4)-(6) apply to that actual state. They do not automatically apply to a stored high or d12 vacancy (E0 may not be its global minimum).

## 3. Strengthened first-move demand and the exact low-slack regime

Let n,a,s,M as in internal first-move cactus note: singleton size a, s initial paired exterior count, M moving size-two components. Its verified E0 lower bound E0>=3(n-1-a)/4−M/2−3s/4 combined with E0=(T-sigma)/11 and T<=6n-23 gives
    **22M+33s >= 9n+59-33a+4 sigma.**                         (7)
Together with previous 18M+27s>=3n+17a+61, take the maximum. Thus higher global matching slack itself FORCES additional genuine, edge-disjoint first-move triangle demand. Low sigma makes many moving single-edge components balanced by (3); high sigma requires more triangles by (7). In the zero-exterior X=V regime M are all actual paired-edge components; both inequalities apply and every such first triangle lies in X.

At sigma=0 there is a particularly exact conclusion. All matchings have cost E0 in the selected f (their mean equals min); by comparing a matching containing a-b and singleton c with the one containing a-c and singleton b, infer e_ab=e_ac for every triple of distinct labels. Thus all 55 colour-pair edge counts equal E0/5, and (2)-(3) say all component interactions balanced. Also (4)-(5) force every vertex frozen (all ten other labels on its neighbours). In FACT at sigma=0 every proper colouring of G-x (for that L root) has all matchings cost exactly E0 and all vertices frozen: T remains the same, all matching costs>=the global E0, so their average T/11=E0 forces equality. This is not a claim that all such colourings are unique. The following extra structure is general for this regime: if w has a unique a-neighbour u and a unique b-neighbour v, then they must be in the same a,b component (provided w has neither label), else a component flip makes w lose one label and violates the universal frozen property. Thus any two singleton-label contacts at an exterior vertex are Kempe-linked, not only the contacts of a vacancy. No use of protected graph data or finite graph order in this deduction.

## 4. Remaining global objective

These matching-slack inequalities identify a genuinely global low-energy constraint on actual missing-colour subsidies and structure of the moving edge modules. Every unbalanced component or independent unfrozen set is paid by SAME sigma, and increased sigma strengthens mandatory internal triangle demand, not independent expenditures across alternative matchings. Need exploit actual two-page geometry or original Gallai block structure to exclude the balanced moving edge module regime or bound sigma by a smaller degree-excess resource; no proof that either side forces a contradiction yet. A triangle cactus by itself is planar, and balanced cross-edge stars or full K2,2 can occur in planar graphs, so it would be wrong to declare a contradiction from (1)-(7) without surrounding critical graph constraints. Upper bound remains12.

## 5. Average over actual independent component flips: robust exterior contacts or paid defect

The preceding global missing-colour capacity holds for EVERY state obtained by independent flips of all actual paired components at this minimum L vacancy (group memberships and E0 unchanged). This gives a useful structural refinement for the moving initial edge modules.

For each coloured w and PAIR group j not containing w's own label, consider its neighbours of that pair:
- if some actual pair component of group j contains neighbours of w of BOTH labels, then all component flips preserve both labels at w; expected missing-label count in this group is 0;
- if no such component and w has contacts in t>=1 actual components, each component's contacts at w have one common label. Under independent fair flips the neighbour labels at w in the t components are independent fair labels; probability they are ALL one label is 2^(1-t). This is exactly the expected missing-label count of that group (either zero or one);
- if no contact, the expected missing count is 2.
Write p_j(w) for this exact expected count. For w belonging to a pair, its own partner is missing in every orientation iff w's actual own-group degree is zero; if it has a group neighbour, that opposite label remains. For w outside singleton group, absence of a singleton neighbour is unchanged. Let I_own(w), I_s(w) be these indicators (zero where not applicable). Sum these disjoint missing contributions, then average (5) over all simultaneous component flips:
    **sum_w d'(w) [I_own(w)+I_s(w)+sum_{j≠own paired} p_j(w)] <=99 sigma.**  (8)
This is an inequality on the ORIGINAL component incidence structure of this one minimum colouring. In particular all outside pair incidences with no both-labelled contacted component and at most two nonempty contacted components have p_j>=1/2, and the total number of such incidences on original low vertices is at most 99 sigma/5 (d'>=10 there).

Call a vertex robust if all other pair groups have a component with BOTH labels on its neighbours, its own pair (if any) has a neighbour and singleton (if outside it) has a neighbour. At sigma=0 EVERY vertex is robust by (8). Robustness is invariant under flips, and ensures every orientation is frozen at that vertex.

For a robust vertex w, consider its edges to actual paired-edge components of OTHER groups where it contacts only ONE endpoint of that edge. Each is an asymmetric triangle contact (could not share a base-edge triangle with both endpoints). In each outside pair group w already has two neighbours of opposite colours in one actual component. Any singly-contacted edge component necessarily lies OUTSIDE that both-contacted component, hence consumes an additional neighbour beyond the two reserved there. Reserve also one own-pair neighbour and one singleton neighbour if applicable (or ten contacts across five pairs if w singleton). Exactly ten distinct actual neighbours are reserved; so
    **the number of these asymmetric contacts at a robust w is <=d'(w)-10.**  (9)
In particular robust original d11 gives at most1 (zero if adjacent vacancy), robust original d12 at most2. This is a real shared contact budget across ALL paired-edge components, not a separate condition for each. At sigma=0 all vertices robust so (9) holds simultaneously everywhere. Thus if two initial paired-edge components have asymmetric mutual adjacency, it must consume these actual units at one or both endpoints. In the completely balanced/robust case almost all contacts of low paired-edge vertices to other such modules must be full K2,2 rather than a single edge; common-neighbour triangles are actually forced. One must still use the surrounding two-page incidence to obtain an over-capacity contradiction: planar books of triangles and balanced K2,2 module joins themselves are not contradictory. The estimate counts only truly asymmetric contacts at robust vertices, not edges to larger components, and does NOT say the original graph is a clique blow-up.

This refines the low-slack dichotomy of (7): rather than simply counting many first-move triangles, their paired-edge modules have a common-state bound on deviation from balanced two-endpoint contacts, with the genuinely non-robust group incidences charged in (8). No all-order contradiction yet.

## 6. Original Gallai structure forces outgoing module contacts in the low-slack regime

Use the same initial minimum energy state. Let P_L be all initial single-edge paired components BOTH of whose original endpoints are degree11, and m_L=|P_L|. Here "L-edge module" means exactly such a size-two actual pair component, not every original L-L edge. Let b_L count their 2m_L endpoints that are NOT robust in the sense of Section5. For these endpoints d'∈{10,11}, own-pair degree1. If missing singleton or some other pair has at most one contact, their expected missing count under component flips >=1. Otherwise each four outside pair groups has at least two neighbours and singleton at least one, leaving at most one extra edge; every other group then has <=3 contacts. Any non-robust such pair consequently has p_j>=1/4. Thus
    **b_L <= (198/5) sigma**
by (8), since every such endpoint contributes at least 10/4 to its left-hand side. No use of pair-module orientation compatibility across states.

For each robust original L-edge endpoint p, choose ONE actual contacted component having both labels on neighbours, in EACH of the four other pair groups. There are exactly 4(2m_L-b_L) choices (one witness per group). Distinguish choices whose chosen component is another original L-edge module Q versus all others. A choice of the former means p is adjacent to BOTH endpoints of Q. If p's own partner q is also adjacent to both these endpoints, the two L-edge modules have a complete K2,2 join, hence their four original vertices induce a clique and lie in ONE original Gallai clique block. Moreover for a fixed original L-edge P, all L-edge modules joined to it by K2,2 lie in the SAME original block (they share the base edge P, which belongs to only one block of G[L]). Since modules vertex-disjoint, a clique block of order k gives at most floor((k-2)/2) such other modules for P.

Using standard K9 non-biplanarity k<=8, so at most three mutual complete L-edge joins per module. If using the repository no-low-K8 theorem, explicitly dependent, k<=7, so at most TWO. In the latter case, at most 4m_L of the chosen endpoint-group witnesses can be realized by these full mutual L-edge joins (two choices per joined target per source module). This uses all original Gallai geometry of a shared base edge; cannot count the same module as supported by different clique blocks.

For every remaining choice p→Q of an L-edge target not joined completely to P, choose an endpoint u of Q adjacent to p but NOT q (exists since p adjacent to both). Then the target endpoint u has an asymmetric contact to source edge module P. Distinct choices give distinct charged directed contacts (u,p): source endpoint fixes its original module P and chosen target fixes Q; there is only one choice of target in that pair group. If target u robust, Section5's (9) allows at most d'(u)-10<=1 asymmetric contact. If u not robust, its own paired edge accounts for one incident edge, so at most d'(u)-1<=10 possible contacts to other modules in total. Thus all non-mutual L→L choices count at most (2m_L-b_L)+10b_L=2m_L+9b_L.

Let D_other be the count of the actual chosen endpoint-group witnesses whose target component is NOT an original L-edge module (it may be larger, or an edge with a non-tight endpoint). Conditional only on no-low-K8,
    **D_other >= 4(2m_L-b_L) - 4m_L - (2m_L+9b_L)
                 = 2m_L-13b_L >= 2m_L-(2574/5)sigma.**    (10)
Equivalently if sigma small and many low edge modules, many original witness choices MUST use components other than original low paired edges. This is a quantitative all-order consequence of original Gallai geometry and common matching slack, not a local rule requiring such contacts be present as an assumption. Without the no-low-K8 theorem the same proof gives mutual bound 6m_L, not4m_L, and (10) is trivial; the only missing clique-size case in that counting is K8 low, exactly the repository exclusion.

Each D_other choice uses two DISTINCT original edges from its source endpoint to the selected actual larger/non-tight component. Choices for the same source have disjoint label groups, and choices for different sources have different original source vertices. Thus if U is the set of all vertices lying outside original L-edge modules in G-x (including singleton class, although it is never selected as a paired witness), 
    **2D_other <= e_G(L-edge endpoints, U) <= sum_{w∈U} d_G(w).**
This supplies a shared degree constraint on the recipient set rather than treating component witnesses as free. It is not yet tight enough because U can contain many larger paired components or original d12 vertices and sigma can be large. In the idealized all-edge-module low-slack regime some non-L-edge resources are forced by (10); the argument does not prove that regime unavoidable or eliminate those resources. Need either sharpen their joint edge payment using actual layer geometry, or combine with exterior rank and the exact internal orbit identity; no all-order contradiction yet.
