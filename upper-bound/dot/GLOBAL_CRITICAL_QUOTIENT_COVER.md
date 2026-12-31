# Global critical quotient cover of the entire graph outside a root

31 Dec 2026 ~00:14 UK. **Direct use of full vertex/edge criticality, not a conditional repair criterion or a test of a known-colourable graph.** No all-order contradiction yet; universal upper bound stays 12.

## Quantified proof obligation

Let G be an arbitrary minimum-order, edge-maximal biplanar graph with chi(G)=12, with no restrictions on the high-induced H, and let x be an arbitrary original degree-11 vertex (exists by Euler). Let S=N_G(x), U=G-x. Every proper 11-colouring of U makes S rainbow. The prior structural rank-zero barrier shows we cannot infer the needed repeat from one chosen coloured interface.

The universal bridge attacked here: for at least one nonedge p={a,b} inside S, prove that a 12-critical obstruction to identifying a,b cannot exist (or that its lifted support embeds with a,b cofacial in BOTH pages). By smaller-order minimality this would contradict the universal rainbow requirement. Crucially the following simultaneous cover is forced by actual criticality at **every other vertex**, not merely one locked colouring. We can no longer consider these pair obstructions as unrelated local configurations.

## 1. Simultaneous cover, including all original low-root edges away from S

Let P consist of every nonedge pair in G[S]. For each p independently, choose ANY vertex- and edge-critical 12-chromatic subgraph Q_p of U/p. The quotient is non-11-colourable (its proper colouring would make a,b equal in U and permit x). It is at most12-colourable: U is 11-colourable and we can replace the colours at a and b by a new unique colour for the merged port. Thus such critical subgraphs exist. Each contains the port, else it is a subgraph of U.

Lift Q_p back to W_p, a vertex subset of U containing both a,b. Since the port occurs in Q_p, |W_p|=|V(Q_p)|+1. For every edge of Q_p choose an original edge representing it; where the port edge has two representatives, pick either. Write E_p for this exact lifted set, with |E_p|=|E(Q_p)|. All independent choices are allowed.

**For EVERY v outside S union {x}, there exists a pair p such that v belongs to EVERY possible Q_p, hence to W_p for ANY simultaneous choices of cores.**

Proof: colour G-v properly with 11 colours by criticality. x occurs and its colour is missing from all eleven vertices of S, so two have the same colour. They are a nonedge pair p of G, and the colouring restricts to a proper 11-colouring of (U/p)-v. Every 12-chromatic subgraph of U/p must therefore contain v. This proves the assertion. Consequently the union of W_p contains ALL vertices of U outside S, without a graph-order bound.

If v outside S union {x} has original degree11 and belongs to W_p, it has degree at least11 in Q_p and at most its original degree. Thus ALL eleven of its incident original edges belong to E_p, and it cannot see both ports. In particular **EVERY edge incident to a degree11 vertex outside S union {x} is covered by the lifted cores**, for arbitrary choices. All nontrivial connected low-vertex components there have a common nonempty membership set M(C), and every boundary neighbour belongs to every core in M(C). The low root is no longer a one-colouring gadget: every such root of the original graph is globally accounted for.

P is bounded by 44, independently of original graph order: the two completed plane links of x contain d_0 and d_1 distinct link edges respectively. With s shared spokes, d_0+d_1=11+s. Any edge common to both links has both ends among the s shared-spoke endpoints, and there are at most s such edges since one link is a cycle. Hence G[S] contains at least11 edges, leaving at most55-11=44 nonedges. (The actual number may be smaller.) Shared spokes and high degrees elsewhere do not affect this bound.

## 2. Full edge cover from spanning edge-criticalisation

There is a companion statement covering essentially ALL edges, at the cost of using F rather than the completed layers. Let F be an inclusion-minimal edge spanning subgraph of G with chi(F)=12. Vertex minimality of G guarantees that F is vertex-critical as well. Because d_G(x)=11, criticality retains all x-incident edges and the same S. Use P_F the nonedges in F[S] (at most55); choose cores and lifts in F-x exactly as above. Some nonedges of F[S] may be edges of G; this is why the 44 bound belongs to the preceding version instead.

For every edge e of F-x except edges with BOTH ends in S, the union of E_p contains e, for ANY selection of quotient-critical cores and lifts.

Proof: take an 11-colouring of F-e, which exists by edge-criticality. The endpoints of e have equal colour (otherwise F would be colourable). x sees no occurrence of its own colour, so some pair p in S is equal; all S-S edges are retained, hence p is a nonedge of F. The equality yields a proper colouring of (F-x)/p with the image of e removed. The image of e cannot have two original representatives: the other representative would survive in F-e and, because p is equal, have the same colour conflict as e. It is not a loop since e does not have both ends in S. Therefore every critical subgraph of that quotient contains the image of e, and every lift uses e itself. This proves the edge cover. Edges with both ends in S are the sole exceptions: removing one may itself create the equal pair, which was not a nonedge of F.

In particular, if a nonterminal edge belongs to exactly one lift E_p, then in **every** proper 11-colouring of F-e the only repeated anchor pair is p. Proof: each repeated pair would imply e belongs to its own core by the same argument. Thus the anchor set in every such colouring uses precisely ten colours, with only the pair p duplicated. For each of the other nine used colours j, the two p anchors must be joined in a bichromatic component of F-e (colours j and the duplicated colour), else swapping the component of one endpoint changes which pair of anchors is repeated, contrary to uniqueness. This is an all-colourings statement about critical edges, unlike the preceding single-colouring obstruction.

## 3. Structural forcing at a low component, and page obstruction

In the original G version write M(v)={p:v in W_p}. All vertices of an induced degree11 component C disjoint from S union {x} have the same nonempty profile M(C). Every degree11 anchor a touching C must be a PORT in every p in M(C), because otherwise the loss of x alone reduces its degree below11 in the quotient. Hence if there are two such low anchors, M(C) is forced to the singleton pair of these anchors, which must be nonadjacent. Three such anchors would contradict the cover. This recovers a useful low-interface restriction and (in the edge-critical version) forces all edges of the component to have the same unique repeated pair in colourings of F-e. Do not claim it exceeds all known Gallai restrictions; its role here is to propagate the simultaneous cover.

For each p retain the actual page embeddings of E_p; shared edges can occur in both, or can be assigned one page. **In some page the two ports are NOT cofacial in this lifted support.** Otherwise add a virtual ab edge within a common face in each page and contract it; the two planar quotient drawings cover Q_p. (If an isolated port in one page is at its inherited position, it can still be treated as an isolated vertex; a common face gives the required route.) Order is at most |G|-2, contradicting minimality of G. This is a necessary geometric obstruction on the ACTUAL selected critical support, not the full dense original graph. A route through a sequence of faces across omitted edges, or via deleted interior vertices, is enough to make ports cofacial in the remaining support. For p with both anchors neighbours of x in one page, that page is already cofacial after x's deletion; the critical support MUST separate them in the other page.

Thus the target is now a simultaneous family of at most44 lifted critical supports which covers every vertex except possibly anchors and x, all low-source incident edges away from x, and each member must retain a specific planarity obstruction. The edge-critical version alternatively covers every nonterminal edge with at most55 labels. One cannot rely on independent subdivisions of locked Kempe paths as in the previous barrier without meeting this global criticality requirement.

## 4. Exact global overlap budget: deduction and its limitation

Use B=G-x for the 44-cover or B=F-x for the 55-cover; s=number of pairs in the chosen family. For v in B let k_v=|M(v)|, and define B_t as the induced subgraph on {v:k_v>=t}, t=1..max k. Define per-edge missing overlap
    D=sum_uv in E(B) [ min(k_u,k_v) - |{p: uv in E_p}| ] >=0.
It counts missing lifted edges even when both vertices belong to a core, and also incomparable profiles on adjacent vertices; no double counting. Coarea gives exactly
    D + sum_t (6|B_t|-e(B_t)) = 6 sum_v k_v - sum_p |E_p|.
By the published Kostochka–Yancey bound for a 12-critical graph with N vertices (the same bound used in ORE_PALETTE_WITNESS_FORESTS.md and HARMONIC_WEIGHTED_PALETTE_BOUND.md),
    11 e(Q_p) >= 65 |V(Q_p)| - 54 = 65 |W_p| -119.
Substitution yields the global necessary inequality
    11 D + 11 sum_t rho(B_t) <= sum_v k_v +119s.
Here rho(B_t)=6|B_t|-e(B_t), >=12 if |B_t|>=3, >=6 if nonempty smaller. For the non-Ore improvement already imported in BOOTSTRAP_DEFICIT_BARRIER.md, the constant 119 can be replaced by108: a 12-Ore graph has K11 avoiding any specified vertex, impossible in Q_p-port, a biplanar graph (K11 has55 edges>54). This refinement is not needed for the elementary cover result.

Equivalently, for every edge uv, incomparable membership losses min(k_u,k_v)-|M(u) intersect M(v)| and the unused common support |M(u) intersect M(v)|-|{p:uv in E_p}| are two nonnegative summands of D. They are globally budgeted simultaneously, rather than counted independently for one contraction.

This is an actual all-order restriction of the full criticality hypothesis. However the right side includes the unbounded sum_v k_v. Even with s<=44 it is not an absolute constant. Density/cover counting by itself has NOT forced a zero-cut pair or a contradiction. No argument is offered that the supports are disjoint, laminar, or each small. Do not proceed by bounding just the order of an individual core or by creating more local repair criteria.

## Next exact global bridge

For arbitrary G/H, prove that the simultaneous critical-cover constraints plus both completed-page embeddings are impossible: use the mandatory coverage of all original low-source regions and the noncofacial obstruction of each support to force one pair cofacial in both pages. Or derive a global density contradiction using the overlap loss D and *criticality*, not the unbounded upper bound alone. This attacks the quantified existence step directly; if a different universal proof is more promising, preserve this cover theorem and pivot. At present no universal 11-colouring proof. No BK assumption for this theorem, no graph enumeration or lower-bound work, no claim of novelty beyond the repository's use of full criticality.