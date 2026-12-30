# At a maximal preserving annihilation stall, cross-cluster channels are an actual matching

30 Dec 2026. Unconditional algebra/criticality geometry, with no-low-K8 only for same-cluster exclusion and the singleton gate implication. Stronger all-order restriction than the general weighted correspondence classification. No graph-order bound.

## 1. Any cross-cluster channel incident to a nontrivial physical cluster gives a NONZERO-TOTAL bypass

Use ANNIHILATION_BATCH_BYPASS: at a candidate first singleton annihilation u, d_H(u)=10, w=s 1_X, X=N_H[u], s!=0, eligible neighbors current<=11 induce clique clusters (otherwise diamond pays). Let K be eligible exterior connected component outside X contacting distinct clusters via exactly two terminals a,b, one from each. Choose shortest induced a-b path through K. No other eligible cluster terminal adjacent K, and a,b physically nonadjacent. If path length even, path plus u gives induced even cycle through u, nonzero total by §2.

If path length ODD and the cluster of a contains ANY other eligible vertex c, then consider even cycle

    u − c − a − (path through K) − b − u.

It has precisely ONE chord u-a, same-parity endpoints (distance2). No c-to-K edge by exact two-cluster terminal rigidity; c,b nonadjacent, a,b nonadjacent, path induced, u has no interior contact. The marked positions are exactly u,a,c,b. Therefore ANNIHILATION_BATCH_BYPASS §4 applies DIRECTLY, with t=a: the exact alpha all1 except a2 pays T_a=0, sum T=2s, new total −s≠0. This works at every odd path length. By symmetry cluster of b also must be singleton. Thus **all cross-cluster channels in any nonzero-total-preserving stall connect SINGLETON physical clusters only**.

## 2. Distinct cross-neighbor connections cannot share a terminal

Suppose eligible exterior components K1,K2 join a-b and a-c, respectively, with three distinct singleton cluster terminals a,b,c. All three mutually nonadjacent, each shortest path odd (else immediate even-cycle bypass), interiors disjoint/anticomplete with no extra terminal contacts. The cycle

    u − b − (odd path to a) − a − (odd path to c) − c − u

is even with sole same-parity chord u-a, exactly four marks u,a,b,c. Again §4 gives new total −s. Thus no such shared terminal at maximal nonzero-total-preservation stall. Remaining repeated connections are same terminal pair a,b with different K. Prior §8 two-odd-path theta yields transfers T=s e_a or s e_b retaining nonzero VECTOR unless a,b are both universal to X−{u,a,b}; with at least TWO other eligible neighbors that is impossible by cluster structure (indeed a,b are nonadjacent and would share an eligible common neighbor, violating disjoint-cluster condition).

Therefore at any maximal nonzero-VECTOR-preserving stall with at least FOUR eligible neighbors, **the graph of cross-cluster exterior components on eligible u-neighbors is a simple MATCHING on singleton physical clusters.** No triangle, star, cycle, parallel or large channel network; no length bound. The path parity remains odd. This is stronger than only excluding large effective cliques and most relevant to occurrence.

## 3. Same-cluster channels, singleton gate, one exceptional branch

Under u original low with at least SEVEN original low eligible neighbors (e.g. an ordinary annihilation gate with at most three high neighbors and a true original boundary profile), MULTICONTACT_RAINBOW_CHANNELS §4 gives nonzero boundary bypass for ANY eligible exterior component contacting two same-cluster terminals. Thus at a maximal nonzero-vector-preserving stall, each eligible outside component either touches exactly one terminal or exactly two distinct singleton-cluster terminals in the simple matching. Components with no terminals are anticomplete to X and Gallai (otherwise degree-list batch of zero weights would preserve w). All such components with terminals are also Gallai, by same zero-weight batch argument.

Also every currently greedy-eligible vertex belongs to true-twin clique U (all must have d_H=10 and same X). If U contains another vertex v besides u, v is an eligible neighbor universal to all other X vertices. Since eligible neighbor graph is disjoint clique clusters, all eligible neighbors belong to one clique, yielding low K8 with u whenever >=7 original low eligible neighbors. So U={u}. Hence **at most one exterior original degree11 root can touch D**, namely u if itself degree11; all other original low exterior vertices have <=1 D-contact (original degree11 actually zero). If u originally degree11 or12 it has exactly 1 or2 D-contacts respectively. This strengthens p in TWIN_STALL_ROOT_SUBSIDY to p<=1 in this case, giving K_sep<=x+y+5−b (or <=x+y+4−b if u degree12) in K4 under the same BK hypotheses.

## 4. Exact unary saturation forces Gallai blocks all along the ordinary branches

Consider the full compressed system of MULTICONTACT_RAINBOW_CHANNELS with all eligible outside components touching S. Its effective graph M now consists solely of physical clique clusters and matched singleton pairs (each a two-vertex component). For unary K with terminal v let F_K be labels forbidden at v by coloring K. Initial lists L0(v) satisfy degree+1 including all physical contacts. Each |F_K∩L0(v)|<=r_{v,K}. Effective lists L'(v) delete the union of these F_K; no loss for multi-terminal K. Let e_v be sum of multi-terminal actual contacts minus number of new M-neighbors (nonnegative), l_v exact initial-list slack, and o_v=sum |F_K∩L0(v)| minus union size (overlap loss). Direct subtraction gives

    |L'(v)| − d_M(v) − 1
       >= e_v + l_v + o_v + sum_(unary K)(r_{v,K}−|F_K∩L0(v)|).

In fact equality with actual l_v as defined. All RHS integers nonnegative. Since label supports clique and total palette <=|S|+1, every vertex has at most ONE surplus, and all surplus positions lie in ONE effective clique component (the only possible spare-support component). Consequently in EVERY other effective component all unary K SATURATE full contact capacity (all r forbidden labels, disjoint across K), initial lists tight, and for a cross matched pair both terminal contact counts exactly1. This improves former t−1 lower bound to t in all nonspare components. The spare component can vary with fixed exterior coloring; do NOT treat selected spare component as fixed across all colorings in general. If an effective component has structural extra physical contact e_v>0, however, it MUST always be the unique spare component.

Apply PARTIAL_PORT_GALLAI_BAD_PALETTE to a unary K with r=|P| contacts (P its vertices adjacent v), r bad colors. For r=1, adding v by one edge to K preserves Gallai; for r=2, signed support path of odd length of bridges between two ports, so adding v creates an odd cycle block, still Gallai. For r>=3, PB requires all positive blocks beta>=r−1. Any nontrivial signed support tree has >=2 positive leaf blocks each consuming >=r−1 port positions, total>r. Thus exactly one positive isolated block, P its full vertex set, necessarily a clique K_r (r=3 also a 3-cycle, same clique). Add v complete to this clique; block grows to K_(r+1), all other Gallai blocks unchanged. Hence every saturated unary component together with its single terminal is a GALLAI TREE, even if it has arbitrarily many vertices. For a nonspare cross matched pair a,b: effective degree1, lists exactly same 2-label palette (all closed-neighbor baseline labels); one actual contact each. Both common labels bad equal assignments. PB gives odd bridge path in K between the ports, so K plus a,b,u creates an odd cycle block (including two port edges and u-a,u-b, adding four to odd length). All branches off this cycle remain Gallai.

Each physical clique component plus u is a clique block; union with its saturated unary K preserves Gallai. Therefore **the entire connected eligible component containing u is a Gallai tree apart from at most ONE exceptional branch attached at u**. A branch means either one physical clique cluster plus its attached components or one matched singleton pair plus its connecting component and attached components, with u added as common articulation. This conclusion is structural for each fixed exterior coloring, and thus at most one structurally non-Gallai branch can exist in the graph: any such branch cannot ever be a nonspare branch. Arbitrary exterior component sizes and arbitrary high graph allowed given stated eligibility/low-neighbor hypotheses. The one exceptional branch may itself contain an arbitrary number of Gallai blocks but receives only one unit of slack per terminal, all other incidences saturated. In particular if there is a structurally non-Gallai branch, in all exterior colorings every other branch has saturated unary bad sets and exact matched-pair lists.

## 5. Geometric high-barrier consequence before annihilation

For a maximal nonzero-vector-preserving stall with singleton u as above, take any nontrivial component C of a completed layer T[D]. Every exterior ordinary position except u has at most one D-neighbor. In each cyclic link of a C vertex having an ordinary exterior neighbor other than u, the two transitions from C vertices to ordinary exterior vertices must pass through DISTINCT barrier vertices (surviving highs or u). If C contacts fewer than two distinct barriers on that page, no such ordinary neighbors exist; then its whole outside page-neighborhood has size at most1, contrary to triangulation 3-connectivity with >=2 exterior vertices. Therefore each nontrivial D-page component touches >=2 distinct members of surviving highs plus u. If u originally degree11, it has just one actual D contact, so it can act as barrier in only one component per page and only one page in edge-disjoint triangulations. More generally if u originally low, across both pages

    2 C_nontriv <= (# actual high-to-D page incidences) + (# u-to-D page incidences)
                 <= K_H+s_cut,H+2+s_cut,u.

In the degree11 case replace 2 by 1; if u absent in a page then that page requires two high barriers per nontrivial component. This is a pre-annihilation version of TWO_HIGH_PAGE_BARRIER, usable without absorbing u and losing its profile. With K4 p<=1 the restricted root-subsidy threshold bounds K_sep simultaneously, and if S<=26 any h lowered<=12 already contradicts the narrow support (TWIN_STALL_ROOT_SUBSIDY). Thus all highs current>=13 in that regime. These constraints do not yet force high budget exhaustion for every possible D.

## Scope

The route is now from arbitrary unbounded histories to a very restricted one-exception Gallai stall and cheap high subsidy, rather than growing finite order exclusions. The remaining obstruction is occurrence: either prove this Gallai-branch geometry incompatible with two completed triangulations and actual 11-color criticality, or show the high-contact/separator budget forces a root trim. No universal proof yet, upper bound remains12.
