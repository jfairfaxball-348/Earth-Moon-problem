# Every ordinary Gallai block can activate another shell

30 Dec 2026. Unconditional all-order geometric bridge from full Gallai frontier to quotient avalanche. Handles arbitrary-length odd blocks as well as dense clique blocks, which were missing from GALLAI_FRONTIER_SOURCE_CHARGE.

Use H=G−D and eligible Gallai forest F at a maximal nonzero-vector stall with singleton gate u. Let E be eligible component containing u, J=H−E. Every original ordinary exterior vertex other than u has at most ONE neighbor in D. Assume J nonempty (if empty then simpler actual color contradiction or direct quotient can be considered separately). Let B be ANY block of E consisting entirely of original ordinary vertices, not containing u. Let C be a component of T[B] of size>=2 in either completed page T.

## 1. Every such page component has a mixed face with apex in J (NOT D or E)

Any facial triangle in T with two vertices of C and third outside C has third in D or J. Indeed a third in E outside B would form a triangle with a B-edge, forcing it into the same biconnected block B in the union F; a third in B−C cannot be adjacent in T by component definition. This also applies to bridge blocks (no triangle in F). 

Suppose every mixed face apex of C belongs to D. Each v∈C has C-neighbor in T. If it has a neighbor outside C∪D in T, its cyclic link contains both kinds of positions, C and outside C∪D, and between them in each direction must be distinct D positions: otherwise a facial mixed C-edge face has apex outside D. But v has at most ONE D-neighbor, impossible. Thus N_T(C)⊆D.

Now let d∈D be any T-neighbor of C. If its cyclic link contains both C-neighbors and any neighbor outside C, some consecutive pair c∈C,x∉C occurs. The face d,c,x gives T-edge cx. Since all outside neighbors of C belong to D, x∈D. But c already adjacent d, so c has TWO distinct D-neighbors, impossible. Hence every d touching C has its ENTIRE page link inside C. Therefore C∪N_T(C) has no page edges to its complement, contradicting connectedness of the completed triangulation and existence of any vertex of J. This proves the claim.

No connectedness of D, bound on branch lengths, or bound on high degrees needed. Only low vertices of selected block and no greedy gate u in it, and F block property. The same argument works for any induced B whose outside E vertices cannot be a common neighbor of an edge of B.

## 2. Every block has a genuine next-shell activation when peeled, or pays high contact

Every nontrivial Gallai block B has at least one actual edge, so at least one page component covered above. Thus if all vertices of such a block are swallowed in the pair quotient from FULL_GALLAI_ANNIHILATION_BARRIER §5, choose a mixed face J-apex x adjacent to two of its vertices. If x is original ordinary, it was NOT eligible in H (otherwise edge to E would put it in E), so it is original degree12 with zero D-neighbors and current H degree12. After deletion of the TWO B vertices its quotient degree<=10, and greedy MUST swallow x (ports selected in E, not J). If x original high, it receives at least two actual deleted contacts, either lowering or spending its terminal capacity. This is the desired all-order connection: even an arbitrary tree of dense clean clique blocks, or clean odd wheel rims, cannot be sterile after a branch is activated.

For selected pair terminals in different branches, every other branch peels in full, so every low block not containing u therein produces this charge. Blocks may be arbitrarily numerous and long; no need enumerate individual configurations. At most the initial exceptional branch/port blocks may not all peel.

## 3. Quantitative incidence charge over all swallowed low blocks

For each such completely swallowed ordinary block, count every nontrivial component of its induced graph in each page. Let L be total number (at least number of blocks). Choose one mixed face from §1 per counted component. Faces are distinct: their edge with two E vertices belongs to a UNIQUE block of F, and to unique page component in same block. Let W be union of these block vertices. For an apex x∈J, number of chosen faces at x in a page <=number of its page-neighbors in W, by cyclic link consecutive marked pairs. Summing,

    L <= sum_(x in J new ordinary apices) (d_W(x)+s_W(x))
       + sum_(x in J original high apices) (d_W(x)+s_W(x)),

where d_W actual contact count, s_W count of such shared edges (counts second page). Every ordinary apex is subsequently deleted by threshold, and contributes at most 12+s_W(x) <=24 (<=12 if edge-disjoint). Thus the quantity of swallowed blocks forces either many freshly deleted ordinary vertices or high edge incidences; if W all degree12, latter directly paid from m high-to-d12 incidences. In edge-disjoint case, writing new ordinary apex count t and high W-incidence K,

    L <= 12t+K.

For surviving high apices of terminal min-degree11 quotient, replace their actual contact contribution by <=d_G(h)−11 (minus any prior D contacts, duplicate-port savings, and other deleted neighbors). Deleted highs are useful on their own, e.g. BK high-core payoff. If no high apex at all, every low block count spends freshly activated vertices; large all-low frontier cannot stop adding until a genuine barrier hit. This does not force all roots swallowed by itself, but supplies a global activation resource independent of order/length.

## 4. Next geometric target

Combine this block count with source charge on long odd cycles/degree2 paths. It removes the earlier gap that arbitrarily many clean clique blocks might give no next-shell activation. Need prove repeated peeling through selected branch family makes high core 3-colorable or forces the deletion region's two-page connectivity/deficit threshold (including arbitrary original high graph). For the K4 small incidence regime, seek enough W-to-high contacts to lower at least one h<=12, or choose merged pair missing a surviving seed; use two-branch defect quotient if two high lowerings. No universal upper bound proof yet, remains12.
