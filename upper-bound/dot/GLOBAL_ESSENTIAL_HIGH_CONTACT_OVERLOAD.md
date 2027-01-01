# All-order overload at actual essential high contacts

1 Jan 2027, 02:25 UK. **Upper bound remains 12; no universal contradiction yet.** Objective: from any arbitrary-order minimum biplanar counterexample force compatible repair, rather than assume unrelated cores overlap usefully. This strengthens the previous fractional overlap argument to overlap of the SAME original high-low EDGE, with a selected constraint individually essential in each of the local obstructions. In fact the whole argument works on ANY spanning edge-critical subgraph, hence every overloaded edge then has its own actual global deletion witness. Conditional on owner's ordinary BK premise for max degree 9..12. No graph-order search.

## 1. Minimize actual original HIGH-LOW EDGE constraints, not just active labels

Let G be arbitrary globally vertex-minimal, edge-maximal biplanar non-11-colourable; H=original degree >=13, U=original degree11/12, L=original d11, q(h)=d_G(h)-12, Q=sum q. Euler gives |L|>=Q+24 (completed plane pages). For additional actual edge-criticality choose ANY inclusion-minimal spanning non11-colourable subgraph F of G. F is 12-vertex- and edge-critical, min degree11; all edges incident to original L retained. Alternatively take F=G for vertex-only statements below. All geometry/counts will use ORIGINAL G, never assume F has two completed pages. F[U] max degree<=12 and clique-free of order9, since subgraphs of G.

Choose ANY original low root u and ANY proper 11-colouring of F-u. Fix its H assignment alpha. Since F is uncolourable, F[U] has no colouring avoiding the alpha labels at F high neighbours. Choose ANY minimal induced non-list-colourable C within U, necessarily containing u. Now choose ANY inclusion-minimal set E* of actually present original F high-low edges between H and C such that F[C] is non11-colourable when only these high-colour forbiddances are imposed. The edge set exists, since all contacts worked. By inclusion-minimality:
* At each low vertex v, no two selected edges can carry the same high label; otherwise one is redundant.
* EVERY selected contact e=hv has an actual local witness: dropping JUST e from the selected set makes F[C] colourable, and every such colouring must assign v=alpha(h). All other selected forbiddances are respected. This is a witness in the actual original low induced subgraph, not just a polynomial or multiplicity.
* Every C-v remains colourable under all originally prescribed lists, hence under selected ones.

Let P be the r distinct high labels of E*. Form ordinary graph B on C plus an artificial clique of r palette terminals, terminal p_c adjacent to v iff one selected original edge hv has alpha(h)=c. B is 12-vertex-critical: colourability equivalent by permuting terminal colours, deleting original v follows from C minimality, deleting a terminal follows from the essentiality of any of its selected edges. In fact EVERY artificial terminal-low edge is edge-critical in B by the local witness (we need not make B[C] edge-critical). B need not be biplanar. Every original low vertex degree<=12 in B; each terminal p_c has degree r-1+m_c with m_c number of its selected contacts. Thus m_c>=12-r, and p_c high iff m_c>=14-r. Here
       M=|E*|=sum_c m_c
counts DISTINCT original edges, not possibly nonessential palette incidences.

## 2. A sharper necessary minimum: every non-singleton core consumes at least 19 ESSENTIAL contacts

Use the owner's ordinary BK premise for Delta 9..12 and no-K9 on F[C]. Let t=#high terminals of B. If t<=3, remove t consecutive maximal independent sets, each containing a different high terminal. All unprocessed high terminals remain by the clique adjacency, and each surviving vertex loses at least one neighbour per step, so final Delta<=12-t. By BK (for exact Delta12-t), Brooks or greedy (for smaller Delta), the residual MUST contain K_{12-t}; otherwise we colour B with 11 colours. This clique has at least 12-r original low vertices, so r>=4 if t<=3. If r<=3 then t<=3, impossible. For 4<=r<=10, simply M>=r(12-r)>=20.

Only r=11 needs a sharper argument. Suppose |C|>=2 and M<=18. Then m_c>=1 for every terminal and total surplus above one is <=7. In particular t<=3 (each high terminal consumes >=2 surplus). If t=0, ordinary BK/Brooks forces a K12 in B, then vertex-criticality forces B=K12, contrary to |C|>=2 with r=11. Hence 1<=t<=3.

Every surviving terminal has m_c<=2. The required residual K_{12-t} has at least one terminal (12-t>=9, no original low K9), so it has at most TWO original low vertices. If it has two, it needs exactly 10-t surviving terminals each having m_c=2. But the number of such medium terminals is <=M-11-2t<=7-2t<10-t. Impossible. Thus it must have exactly ONE original low vertex v adjacent to ALL 11-t surviving terminals.

There is a terminal of m_c=1 among these 11-t (indeed at least (11-t)-(7-2t)=4+t of them); therefore there is AT MOST ONE possible candidate v in the original B, before any removals. If there is no such candidate, remove the high terminals by any maximal independent sets and obtain a contradiction immediately. If one exists, it MUST miss a high terminal: otherwise all eleven terminals see v, so v has no colour under selected constraints and C singleton by induced minimality. Choose the FIRST maximal independent set to contain v AND one high terminal it misses (an independent pair), and then process all other high terminals. Now the unique candidate is removed, and the required residual clique cannot exist. Contradiction.

Hence for ANY actual minimal core and ANY minimal original contact set:
       |C|>=2 ==> M>=19;
       C={v} ==> M=11.
The second is exact since each of eleven labels must be individually forbidden, and duplicate forbiddances are redundant. The same proof actually rules out r=11,t<=3,M<=20 (replace surplus7 by9; medium count<=9-2t<10-t and >=2+t singleton terminals). In particular if M=19 or20 with r=11 there are at least FOUR high palette terminals. The proof does not require no-low-K8, only no-K9 and owner's BK. It is arbitrary order: we did not enumerate C or high graphs.

## 3. The universal overlap is at IDENTICAL selected original EDGES, with >3.5Q repeated load

For EVERY u in original L choose independently ANY proper F-u colouring, ANY actual minimal induced core C_u for that assignment, and ANY inclusion-minimal original high-low edge constraint set E*_u from Section1. Let S be the number of singleton cores, N=|L|-S. Each singleton necessarily equals {u}; since u original degree11, its eleven original neighbours are all high and all its original incident edges belong to E*_u. Thus singleton roots are distinct, regardless of choices. Their contributions are at least 11S, and non-singletons at least 19N.

In the completed plane pages of ORIGINAL G, each singleton u has all high neighbours and therefore at least ELEVEN face incidences with high-high rim edges (one for each page spoke, shared spokes contribute twice). Any high-high edge supports at most FOUR such face incidences across both pages. Thus e_G(H)>=11S/4. The actual total available original high-low edges satisfies
       e_F(H,U)<=e_G(H,U)=12|H|+Q-2e_G(H)
                              <=13Q-(11/2)S.
The chosen representative edges are actual and distinct within each E*_u. For every original high-low edge e put m(e)=#{u:e in E*_u}. Then exactly
       sum_e (m(e)-1)_+ = sum_u |E*_u|-|union_u E*_u|
                       >=11S+19N-e_G(H,U)
                       >=(33/2)S+19N-13Q
                        =(33/2)|L|+(5/2)N-13Q
                       >=396+(7/2)Q+(5/2)N.              (1)
This is an overlap at the SAME original high-low edge, not merely a common high-adjacent low vertex; that edge is individually ESSENTIAL in EACH corresponding selected contact system. It holds for EVERY choice of cores, high assignments and contact representatives, even chosen adversarially to avoid intersections. In particular for ANY such simultaneous choices some original high h has
       sum_{e=hv, v in U} (m(e)-1)_+ > (7/2)q(h),         (2)
since summing the right hand side over H gives only (7/2)Q. No need to sum charges from different independently selected Kempe states; (1) is a single combinatorial obstruction to disjoint original contact allocation. Of course the repeated use arises in multiple actual assignments: (2) alone does NOT yet prohibit that reuse or force compatible recolouring.

Equivalent useful uniform fractional packing: for v in U define k(v)=|N_G(v) intersect H| and f(v)=number of original page-face incidences with v and both other vertices high. Put rho(v)=k(v)+f(v)/2. Then sum_U rho<=e_G(H,U)+2e_G(H)<=13Q. ANY actual non-singleton C has rho(C)>=19; ANY singleton at an original d11 root has rho(C)>=33/2. Thus every actual minimal C containing an original d11 feasible root has rho(C)>=33/2 and fractional disjoint packing number <=26Q/33, across ALL choices of high assignment. For cores arising from arbitrary low roots (including d12), singleton v has k>=11 and <=1 low neighbour. If this neighbour is a shared spoke, page spoke incidence count >=13 and at most four faces lost, so f(v)>=9; if exclusive, >=12 and at most two lost; if none, f>=11. Hence rho(C)>=31/2 even for arbitrary low-root singleton, giving fractional packing <=26Q/31 for the full family. No assumption of common high colours in the packed family.

## 4. On ANY edge-critical F, the overloaded edges have actual GLOBAL witnesses

In the edge-critical F version, take any high-low edge e=hv of F, including any reused contact in (1). Properly 11-colour F-e; the endpoints MUST have identical colour (else F coloured). Let alpha_e be its restriction to H, which is a proper H colouring since e is high-low. Then this is a feasible high state for deletion of v in F. In this state no other high neighbour of v has alpha_e(h), because all other F edges are present and proper.

**In this particular state alpha_e, EVERY actual minimal low list core contains v and EVERY possible selected minimal contact set contains the exact original edge e.** Indeed the F-e colouring restricts to the entire low graph, satisfying every original F high constraint except e; a core omitting v or constraint set omitting e would be properly coloured by that restriction. Thus each overloaded contact is not merely individually essential in the selected local systems: it is globally mandatory in the entire actual core family of at least one feasible high state. This does not assume any equality between the cores themselves. All vertices/edges and witnesses are in one fixed edge-critical spanning F, with geometry/excess measured once on its original G completion.

The quantified target now is an actual compatibility consequence of (1)-(2) for the SAME required contact e appearing across selected high states, using its canonical mandatory state alpha_e and the complete-page geometry of G. E.g. show reuse above (7/2)q(h) impossible, or derive a repair if many local critical constraint witnesses at h can be synchronized with its actual F-e witnesses. Do NOT assert that E*_u membership automatically gives an F-e colouring preserving alpha_u; its witness only respects the selected constraints in C_u. Do NOT infer that the actual core intersection is list-uncolourable or that a shared contact implies shared feasible root (previous exact barriers). No universal contradiction yet, but (1) strengthens the previous weight overlap to unavoidable actual essential CONTACT reuse at a single original high, with a coefficient on excess and all selection quantifiers.
