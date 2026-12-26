# Claim catalogue

Status records evidence; no programme claim resolves EMP.

## CLM-0001 — SOURCE_STATED

EMP asks for the maximum chromatic number of finite simple edge-unions of two planar graphs.

Sources: SRC-0001, SRC-0004, SRC-0005.



## CLM-0002 — SOURCE_STATED

Every biplanar graph is 12-colourable via two Euler bounds and degeneracy.

Sources: SRC-0005, SRC-0008.



## CLM-0003 — SOURCE_STATED

Published example K6 join C5 has chromatic number 9 and admits thickness two.

Sources: SRC-0004, SRC-0005.

Published statement retained; independent programme proof is CLM-0007 with validation/sulanke.json.

## CLM-0004 — SOURCE_STATED

Historical and modern indexed baseline is 9 <= chi_2 <= 12.

Sources: SRC-0004, SRC-0005, SRC-0006.

Not an exhaustive claim about all 2026 new publications.

## CLM-0005 — SOURCE_STATED

Boutinâ€“Gethnerâ€“Sulanke report 40 small nine-critical thickness-two graphs.

Sources: SRC-0002.



## CLM-0006 — SOURCE_STATED

Patil primary deposit reports a 241-graph corpus and candidate/order exclusions; certificate README retains independent lex-leader validation gap.

Sources: SRC-0007.

Primary DOI 10.5281/zenodo.22103613 located and sampled proofs inspected; external machine certificates not replayed.

## CLM-0007 — PROGRAMME_PROVED

The explicit source-reconstructed K6 join C5 graph is biplanar and has chromatic number 9.

Sources: SRC-0002.

Classical reconstruction: 26/24-edge layers, two planarity validators, written join/odd-cycle lower bound. validation/sulanke.json.

## CLM-0008 — SOURCE_STATED

Every biplanar graph with independence number at most two is 9-colourable.

Sources: SRC-0009, SRC-0010.

Published textual proof inspected; not externally replayed or programme-formalized. Classical and compiled-check trust retained.

## CLM-0009 — PROGRAMME_PROVED

Every biplanar clique blow-up of any odd cycle, allowing nonnegative integer weights, is 9-colourable.

Sources: SRC-0012, SRC-0014.

Complete elementary proof research/S002_ODD_CYCLE_BLOWUPS.md. C5 overlap known, other overlap possible; novelty unchecked.

## CLM-0010 — COMPUTED_EXACT

An explicitly certified 42-vertex biplanar graph has minimum degree 11 (24 degree-11 and 18 degree-12 vertices) and a proper 7-colouring.

Sources: None; programme proof/computation..

CAM-0002 certificate validation/degree11_witness.json; disproves universal 10-degeneracy. Exact chromatic number NOT claimed.

## CLM-0011 — PROGRAMME_PROVED

A 12-critical biplanar graph with deficit D=6n-12-m has n>=78+11D; hence every biplanar graph of order at most 77 is 11-colourable.

Sources: SRC-0011.

Corollary of external Kostochkaâ€“Yancey Theorem 3, whose full proof is not rebuilt; no universal improved bound. S003 correction: superseded by SRC-0017 Observation 7.1.1 (n>=89, see CLM-0024), which predates S002 and was missed by the S002 prior-art audit.

## CLM-0012 — PROGRAMME_PROVED

The universal apex over a HajÃ³s join of two Sulanke graphs is 10-chromatic but non-biplanar for every deleted-edge choice.

Sources: SRC-0002, SRC-0007.

Known saturated bridge obstruction, reconstructed in research/S002_AMPLIFICATION.md; no originality claim.

## CLM-0013 — PROGRAMME_PROVED

Identification of independent sets need not preserve biplanarity.

Sources: None; programme proof/computation..

Explicit planar matching quotient K12, symbolic proof; no new computation.

## CLM-0014 — PROGRAMME_PROVED

In a 12-critical biplanar graph, degree-11 vertices number 24+2D+sum_{d>=13}(d-12).

Sources: None; programme proof/computation..

Exact degree-sum identity; at least 24+2D, not an extension lemma or finite reduction.

## CLM-0015 — PROGRAMME_PROVED

apex(H) is biplanar iff E(H)=E1+E2 and V(H)=S1+S2 with Si on one face of a plane embedding of (V,Ei).

Sources: None; programme proof/computation..

research/S003_FACE_DEFICIT.md Lemma 1.

## CLM-0016 — PROGRAMME_PROVED

In a biplanar graph on N>=4 vertices, sum over edges with at most one common neighbour of (2-codegree) is at most 4(6N-12-e).

Sources: SRC-0017.

Lemma 2/Cor 3; generalizes the saturated bridge obstruction; overlap with SRC-0017 facial-incidence arguments likely; no novelty claim.

## CLM-0017 — PROGRAMME_PROVED

In a biplanar graph with deficit D at least N-4D vertices are wheel vertices in both layers; a 12-critical biplanar graph with D<=11 has at least 24-2D degree-11 double-wheel vertices.

Sources: None; programme proof/computation..

research/S003_UPPER_BOUND.md Lemma 6, Cor 7-8; not a reducibility result.

## CLM-0018 — PROGRAMME_PROVED

If a planar-union-outerplanar graph has chi>=9, or a union of two outerplanar graphs has chi>=8, then chi_2>=10 (apex / K2-join).

Sources: SRC-0003.

Observation 9; elementary, likely known in SRC-0003 (inaccessible).

## CLM-0019 — COMPUTED_EXACT

Every biplanar clique blow-up of a graph on at most 6 vertices is 9-colourable.

Sources: SRC-0014.

CAM-0004: reductions R1-R5 proved; zero survivors for k<=6; independent checker agrees k=3..6. Depends on K9 non-biplanarity.

## CLM-0020 — COMPUTED_EXACT

On bases with 7 (resp. 8) vertices, every clique blow-up with chi>=10 that passes the counting filters F1-F3 has a 10-core among 13 (resp. 828) explicit survivor vectors; 570 of the 841 have alpha=2, N=19.

Sources: None; programme proof/computation..

Independent checker agrees at k=7 only; k=8 not independently checked. validation/S003/census_*.json.

## CLM-0021 — COMPUTED_EXACT

The 13 order-7 survivors (base FCptO = K4 with the three edges at one vertex subdivided) and the 90 survivors of k=8 part 1 have chromatic number exactly 10.

Sources: SRC-0024.

DRAT-verified non-9-colourability (bag and vertex CNFs) plus checked 10-colourings; for FCptO also a hand proof N<=27-w5 for 9-colourings. All 103 graphs belong to the original 271-row corpus and are non-biplanar by CLM-0094 (validation/S025/TRANSFER_271.json), conditional only on K9 having thickness 3 (classical, SRC-0014; programme DRAT re-verified in the S025 smoke run).

## CLM-0022 — COMPUTED_EXACT

K9 is not biplanar, re-certified by a pure Kuratowski-lemma CNF (24946 independently checked lemmas, lex-leader symmetry breaking) with a drat-trim VERIFIED refutation.

Sources: SRC-0014, SRC-0024.

Calibration of the CAM-0003 v4 oracle; classical result, not new.

## CLM-0023 — COMPUTED_EXACT

K9-e, K9-P3, K9-K1,3, K2v(K4+K6+K6), K2v(K5+K5+K6), K3v3K5 and K10-C4 are biplanar.

Sources: None; programme proof/computation..

Explicit layers in validation/S003/splits checked by NetworkX LR and the stdlib rotation checker (K10-C4 split not archived; reproducible). Biplanarity of K9-e may be known.

## CLM-0024 — SOURCE_STATED

Every 12-chromatic biplanar graph has at least 89 vertices; every 10-chromatic one has at least 17 vertices.

Sources: SRC-0017, SRC-0018, SRC-0020.

n>=89 is SRC-0017 Obs 7.1.1 via KY Brooks-type refinement (not inspected); n>=17 is SRC-0018 (census-conditional) and SRC-0017 (SMS-certified).

## CLM-0025 — COMPUTED_EXACT

Of the 159 SRC-0017 pool graphs, 147 have e>5n-6 and 8 more are excluded by CLM-0016 as apex bases; the apices of the remaining 4 have UNKNOWN biplanarity.

Sources: SRC-0017.

Corpus chromatic numbers source-stated.

## CLM-0026 — COMPUTED_EXACT

Every one of the 271 listed alpha>=3 S003 blow-up survivors has chromatic number exactly 10.

Sources: SRC-0024, SRC-0025.

S004 independently checked F1/F2/F3, 271 bag and 271 vertex DRAT refutations of 9-colourability, and 271 explicit proper 10-colourings. Bag proofs retained compressed; biplanarity not inferred.

## CLM-0027 — COMPUTED_EXACT

Every universal apex of the 159 graphs in the pinned SRC-0017 pool is non-biplanar.

Sources: SRC-0017, SRC-0014, SRC-0024.

147 Euler exclusions, 8 CLM-0016 exclusions, 4 explicit K9 subgraphs. Last four also have checked face-CNF DRAT proofs. Supersedes S003 apex UNKNOWN obligation only; corpus chromatic numbers not assumed.

## CLM-0028 — PROGRAMME_PROVED

For each finite simple labelled n>=4 input supported by the triangulation-cover encoder, biplanarity implies satisfiability of its CNF with any well-formed registered connectivity/link cuts and automorphism lex constraints.

Sources: SRC-0009.

Necessary-condition proof in research/S004_TRIANGULATION_COVER.md; allows completion edges outside the input, overlapping layers and exact excess D. Implementation/cardinality/DRAT checker remain trust dependencies. No Lean or universal colouring theorem.

## CLM-0029 — PROGRAMME_PROVED

A 122-vertex, 187-edge biplanar graph with a degree-11 double-wheel vertex has an 11-colouring of its deletion for which no single Kempe component swap frees a neighbour colour; the graph itself is exactly 4-chromatic.

Sources: None; programme proof/computation..

Explicit layers, colourings and all 55 alternating paths checked; odd C5 wheel supplies chi>=4. D=533, not 12-critical. Does not refute multi-swap, criticality or D<=11 reducibility.

## CLM-0030 — COMPUTED_EXACT

An independent full 8^8-weight audit on each of the fixed bases GsUPOK and GrEKGc agrees with the S003 census for those two bases.

Sources: None; programme proof/computation..

GsUPOK: kept 485, colourable 458, F3 19, survivors 8; GrEKGc: kept 71, colourable 61, F3 0, survivors 10. Different chunk enumeration/MIS-cover method and main reruns. Not a full k=8 census check.

## CLM-0031 — COMPUTED_EXACT

Among positive C5 weights in {1,...,8} satisfying the registered F1-F3 filters, there are 297 dihedral classes and 13 maximal classes under dihedral componentwise containment.

Sources: None; programme proof/computation..

Full 8^5 enumeration in tools/s004_frontier.py; maximal list archived. This counts necessary-filter patterns, not biplanar graphs or an exhaustive graph universe.

## CLM-0032 — COMPUTED_EXACT

The explicit 22-vertex, 119-edge graph G|fH_K[4,2,2,2,2,2,2,6] (S003 alpha>=3 list index 165) is 10-chromatic and non-biplanar.

Sources: SRC-0009, SRC-0024, SRC-0025.

Checked chi=10 and regenerated completion-face CNF with 773 valid cuts; two DRAT-verified refutations. Compact core DRAT rechecked and publicly retained. Independent no-lex encoder found a non-planar SAT relaxation, not an independent exclusion. Finite result only, exact thickness/novelty not claimed.

## CLM-0033 — PROGRAMME_PROVED

C5[K3] is exactly 8-chromatic and its universal apex is exactly 9-chromatic.

Sources: None; programme proof/computation..

Alpha=2 on 15 vertices forces chi>=8; checked explicit 8-colouring. Universal join adds exactly one, with explicit 9-colouring checked. Biplanarity UNKNOWN when recorded; CLM-0169 shows that the universal apex graph is not biplanar. This calibration cannot lift the lower bound to ten.

## CLM-0034 — COMPUTED_EXACT

All 17 D=0 rows of the fixed 271-row S003 alpha>=3 list are 10-chromatic and non-biplanar.

Sources: SRC-0009, SRC-0024, SRC-0025.

Rows161,163,164,154,158,160,176,171,120,126,128,130,42,44,133,135,262. S005 regenerated completion CNFs and DRAT-verified each original and compact proof; inherited chi=10 certificates/upper colourings cold-hash audited. Not a theorem for every D=0 biplanar graph or all clique blow-ups.

## CLM-0035 — COMPUTED_EXACT

Nine of those D=0 exclusions have independently implemented reduced-encoding DRAT certificates; row120 also has a separate no-lex direct-incidence certificate.

Sources: SRC-0009, SRC-0024, SRC-0025.

Global selected-triangle cover excludes158,171,120,130,42,44,133,135; layer-consistent reduction also excludes262. Thirteen independent full-incidence positive controls and eleven relabellings of a real D=0 witness for reduced controls. Shared classical premise/library/checker; no external review. Row165 no-lex challenge UNKNOWN at620s.

## CLM-0036 — PROGRAMME_PROVED

A biplanar n>=4 graph with D=0 has a 0/1 triangle selection covering every edge twice; with D=1 its completion has exactly one new pair or one doubled input pair and a 0/1 facial selection with respective edge incidence demands two or four.

Sources: SRC-0009.

research/S005_FACE_REDUCTIONS.md. Repeated facial triangle would require at least three doubled edges, impossible at D<=1. Necessary encodings only; relaxed SAT has no planarity converse. Actual completion controls for both D=1 cases passed.

## CLM-0037 — PROGRAMME_PROVED

The stored S004 122-vertex, 187-edge one-swap Kempe-lock colouring of G-v extends after two complete Kempe component swaps.

Sources: None; programme proof/computation..

Choose neighbours1,6 and third colour at2, recolour one gadget vertex then neighbour1; both complete induced components have size one. Exact layers/rotations, properness at every stage and full extension verified. This graph is4-chromatic and not12-critical; no universal multi-swap theorem.

## CLM-0038 — PROGRAMME_PROVED

A Gallai forest with l vertices, c components, maximum degree at most 11 and clique number at most 8 has at most (31/8)l-3c edges. In a 12-critical biplanar graph, 48h>=312+26D+9Q+24c+8e_H and 8D_H>=216+26D+9Q+24c.

Sources: SRC-0027, SRC-0014.

Full block-contraction proof and algebra in research/S005_UPPER_ROUTES.md. h high(degree>=12) vertices, Q=sum(deg-12), c low-forest components, e_H high-induced edges, D_H=6h-12-e_H; h>=7 follows. Uses externally source-stated Gallai theorem; no independent proof of that theorem, order upper bound, reducible configuration or improved universal colouring bound.

## CLM-0039 — COMPUTED_EXACT

The fixed D=1 candidate rows 177,179,180,102,103,117,123,143 are 10-chromatic and non-biplanar.

Sources: SRC-0009, SRC-0024, SRC-0025.

S005 full completion-face CNF regeneration and checked DRAT certificates; inherited exact chromatic certificates cold-hash audited. Other registered D=1 rows UNKNOWN: []. Total 25 new finite exclusions; 245 of the original 271 remain UNKNOWN. No stronger thickness, novelty or headline bound claimed.

## CLM-0040 — PROGRAMME_PROVED

A Gallai forest with l vertices, c components, maximum degree at most11 and clique number<=8, t K8 blocks and u=l-8t, satisfies e<=(7/2)l+(5/2)t-(5/2)c=(61/16)l-(5/2)c-(5/16)u. The61/16 coefficient is sharp for this class.

Sources: None; programme proof/computation..

Full contraction/root-weight proof including empty/singleton cases and all-order K8/K5 equality family in research/S006_CRITICAL_DENSITY.md. Nine actual layer/rotation/colour controls are corroboration, not universal proof. No novelty or12-critical equality witness asserted.

## CLM-0041 — PROGRAMME_PROVED

Every12-critical biplanar graph obeys96h>=648+54D+19Q+40c+16e_H+5u and16D_H>=456+54D+19Q+40c+5u, with h>=8 and u the number of low vertices outside K8 blocks.

Sources: SRC-0027, SRC-0014.

Uses CLM-0040 and the source-stated Gallai low-vertex theorem. Exact low/high cut algebra in research/S006_CRITICAL_DENSITY.md. No upper bound on counterexample order, colouring extension or universal upper improvement.

## CLM-0042 — PROGRAMME_PROVED

An explicit40v/60e biplanar chi8 graph with degree11 K8 core and pairwise disjoint external neighbourhoods has identical rainbow four-colour exterior palettes whose fixed11-colouring cannot extend.

Sources: None; programme proof/computation..

Labelled private leaves, exact disjoint layers/rotations, proper8-colouring and K8 lower bound checked; fixed boundary leaves only seven core colours. External vertices degree1; not12-critical. Refutes unconditional extension/common-neighbour inference, not actual criticality.

## CLM-0043 — SOURCE_STATED

Bradshaw2026 Theorem1.10 states K_(d+1)-free graphs of mad<=d+1/28 are correspondence d-colourable for d>=3.

Sources: SRC-0029.

Primary statement and local deduction inspected, full main proof not audited. At d=11 biplanarity only supplies mad<12; the required threshold is unproved. No headline improvement or transfer of list-criticality to ordinary criticality.

## CLM-0044 — PROGRAMME_PROVED

In a12-critical biplanar graph, if every degree11 low component has an endblock pair of noncut vertices with unequal actual exterior neighbour sets, then e_H+c>=66. In particular this holds if every low component is a single K8.

Sources: SRC-0027, SRC-0014.

Published Section2.2 Lemma3 good-colouring edge budget and Theorem1.3 extension, both local proofs inspected. Programme deduction in research/S006_PALETTES.md. Identical-cardinality actual sets required; heavy components not excluded, edge budget unbounded; no universal upper improvement or novelty.

## CLM-0045 — COMPUTED_EXACT

S006 adds15 checked non-biplanarity exclusions among the fixed271 chi10 candidates, rows[17, 29, 35, 46, 47, 80, 81, 82, 187, 189, 190, 195, 197, 258, 260]; 230 remain UNKNOWN.

Sources: SRC-0009, SRC-0024, SRC-0025.

Each new necessary Cover CNF regenerated and original/retained compact DRAT freshly checked. All19 target lower chromatic proofs replayed and upper colourings checked. D1 remaining[]; registered UNKNOWN[162, 155, 157, 159], NOT_RUN[157, 159]. Finite domain only; no thickness-minimality, novelty or headline advance.

## CLM-0046 — PROGRAMME_PROVED

For biplanar n>=4 inputs of deficit D<=2, two planar sphere completions have disjoint facial triple sets; the S007 global multiplicity CNF and stronger planar-subset/K5 Cover cuts are necessary.

Sources: SRC-0009.

Surplus/necessity/orbit-minimum proof in research/S007_ENCODINGS. StrongCover implementation is restricted to at most11 closed-twin classes; mathematical cuts are necessary in general. Distinct faces disabled at D>=3; both encodings lack a SAT converse. Finite controls are not the proof.

## CLM-0047 — PROGRAMME_PROVED

For every low component C in an actual12-critical biplanar graph, chi(G-C)=11. If the low subgraph is nonempty and connected, chi(G[H])=11.

Sources: SRC-0027, SRC-0014.

Complete spare-colour/endblock proof in research/S007_CRITICAL_PALETTES; uses published Gallai and extension theorem. No conclusion chi(H)=11 for disconnected L, simultaneous extension, universal upper improvement or novelty.

## CLM-0048 — PROGRAMME_PROVED

A heavy K8 endblock in a12-critical biplanar graph has four independent common exterior neighbours with total excess sum(deg-12)>=13, hence one has degree>=16.

Sources: SRC-0027, SRC-0014.

Actual common neighbour set, K9 exclusion and11-colour blocking count; general independent-Z bound (s-2)|Z|-11 in research/S007_CRITICAL_PALETTES. May not be summed over overlapping boundaries; no contradiction with unbounded Q/D.

## CLM-0049 — COMPUTED_EXACT

The explicit12v/51e graph K6 joined to independent6 is biplanar and exactly7-chromatic.

Sources: None; programme proof/computation..

Labelled exact disjoint split, independent LR/sphere rotations and proper7-colouring in validation/S007/heavy_search.json; K7 clique lower bound. Local heavy-K7 control only, not12-critical or chi>=10.

## CLM-0050 — PROGRAMME_PROVED

Completion K5/input K3,3 clauses and the S008 totalizer representation are necessary in the registered full-layer CNFs.

Sources: SRC-0009.

Euler/bipartite Euler and orbit-minimum proof in research/S008_ENCODING; library counter trust,27 direct controls/23 independent enumeration/2304 truth tests/23 tree pins. No SAT converse.

## CLM-0051 — PROGRAMME_PROVED

For every nonempty family of t heavy K8 noncut cores in a12-critical biplanar graph, its common exterior boundaries have union size at least ceil((7t+12)/6), hence admit distinct high-neighbour representatives.

Sources: SRC-0027, SRC-0014.

All-order49t-edge Euler subgraph proof and classical Hall induction in research/S008_SHARED_SUPPORT. Overlap-weighted excess only; not distinct high-excess representatives, recolouring or universal upper improvement.

## CLM-0052 — PROGRAMME_PROVED

An11-colouring of G minus a family of heavy K8 noncut cores extends simultaneously through them iff every five-vertex exterior boundary uses at most four colours.

Sources: None; programme proof/computation..

Exact clique/list argument in research/S008_NO_SPARE. No existence theorem for a suitable exterior colouring; actual criticality forces at least one bad block in every such colouring, possibly different blocks.

## CLM-0053 — COMPUTED_EXACT

S008 adds4 checked non-biplanarity exclusions among the fixed271 exactchi10 candidates, rows[155, 157, 159, 162]; 226 remain UNKNOWN.

Sources: SRC-0009, SRC-0024, SRC-0025.

New full-layer negatives use their own cold CNF/counter representation and original/compact/cold retained DRAT checks; any transfer uses independently checked labelled injection from a checked obstruction. Fresh lower chromatic proofs/proper10-colourings separate. Finite inputs only, no thickness-minimality/novelty/headline advance. Exact per-lane/transfer artifacts in validation/S008.

## CLM-0055 — PROGRAMME_PROVED

A heavy odd-cycle endblock in an actual12-critical biplanar graph has length r<=11; a whole heavy odd-cycle low component has r<=9. Independent exterior Z obeys excess>=(r-2)|Z|-11 for an endblock and(r-1)|Z|-11 for a whole component.

Sources: SRC-0027, SRC-0014.

Euler subgraph and published-method blocking count with explicit path/cycle extension in research/S008_NO_SPARE. Actual common9-neighbour sets; overlaps cannot be summed freely. Necessary all-order constraints, no universal upper bound or novelty. S010 CLM0065 sharpens both odd-length bounds to5 under the same actual-common-neighbour premise; prior bounds remain valid but weaker.

## CLM-0056 — PROGRAMME_PROVED

For every selected family of t heavy K8 noncut cores in an actual12-critical biplanar graph, unweighted excess on the union of their high boundaries is at least4t, with arbitrary support overlap.

Sources: SRC-0027, SRC-0014.

Complete all-order truncated-demand/degree-multiplicity proof in research/S009_GLOBAL_CHARGE.md;3331 finite charge checks corroborate only. Arithmetic equality model is not an actual critical biplanar witness. No maximum multiplicity, distinct high-excess representatives, universal colouring or novelty.

## CLM-0057 — PROGRAMME_PROVED

For every nonempty selected family of t heavy K8 endblocks in an actual12-critical biplanar graph, common high-boundary union size is at least ceil((8t+12)/6).

Sources: SRC-0027, SRC-0014.

Distinct full eight-vertex low blocks contribute56t distinct edges on8t+a vertices. Complete Euler/subfamily/boundary proof in research/S009_GLOBAL_CHARGE.md. Stronger than noncut-only expansion, no colour/list conclusion.

## CLM-0058 — PROGRAMME_PROVED

For a fixed11-colouring outside all selected heavy-core boundaries, simultaneous extension exists iff some nonadjacent pair choice in each boundary induces independent equality classes whose quotient admits proper colouring from common-list intersections.

Sources: SRC-0033.

Complete logical equivalence including cuts/overlaps/all edges/empty cases in research/S009_SIMULTANEOUS_COLOURS.md. Classical contraction idea attributed; no planar contraction or guaranteed feasible pair/list choices.1029 abstract list controls, not critical witnesses or universal theorem.

## CLM-0059 — PROGRAMME_PROVED

All completion K3,3 subgraph clauses in the registered S009 small full-layer tree model are necessary for every genuine planar completion.

Sources: SRC-0009.

Bipartite Euler/six-set partition enumeration/orbit-minimum proof in research/S009_CONSTRUCTION.md;23 actual full pins/rotations and independent enumeration controls. Not all Kuratowski subdivisions, no SAT converse or verdict from partial CNFs.

## CLM-0060 — PROGRAMME_PROVED

For disjoint selected heavy low cores in an actual12-critical biplanar graph, total high excess Q is at least4t8+4e11+2e9+3w9+w7, counting K8 endblocks, C11/C9 endblocks and wholeC9/C7 components respectively.

Sources: SRC-0027, SRC-0014.

All-order truncated mixed demand/degree-budget proof in research/S009_GLOBAL_CHARGE.md. Independent16384 Cartesian arithmetic vectors/16 integer knapsacks validate smallq; q>=16 analytic. Supports may overlap across types; selected cores must be disjoint. Shorter/smaller/light/all-deficit colouring still open; no novelty or headline advance. S010 shows all these selected heavy types absent from the actual critical class (CLM0063/0065); inequality valid but vacuous there.

## CLM-0062 — COMPUTED_EXACT

The explicit12v56e graph K7 joined to independent5 is non-biplanar.

Sources: SRC-0009, SRC-0024, SRC-0025.

Necessary all-completionK33 tree CNF independently cold regenerated; original/compact/cold retained native DRAT checked. Labelled edges and source proof chain in validation/S009/heavy_extended/result.json; the initial validation/S009/heavy/result.json remains UNKNOWN. Exactchi8 follows from proper8-colouring/K8 clique, not a lower-bound lift; novelty unchecked.

## CLM-0063 — PROGRAMME_PROVED

Every7-clique in a finite simple biplanar graph has at most4 common neighbours outside it; in particular an actual12-critical biplanar graph has no heavy K8 endblock with a genuine low cut vertex.

Sources: SRC-0009, SRC-0024, SRC-0025, SRC-0027.

Necessary all-completionK33 tree CNF independently cold regenerated; original/compact/cold retained native DRAT checked. Explicit local subgraph transfer in research/S009_CONSTRUCTION.md. Does not exclude lightK8 endblocks/allK8 blocks/smaller heavy blocks/odd blocks or prove universal11-colouring. Finite source proof plus all-order conditional deduction; novelty unchecked.

## CLM-0061 — COMPUTED_EXACT

S009 certifies additional non-biplanarity for fixed exactchi10 rows[15, 23, 24, 28, 38, 41, 45]; 219 of271 remain UNKNOWN.

Sources: SRC-0009, SRC-0024, SRC-0025.

Each direct negative has necessary cold LF CNF and original/compact/cold retained native DRAT; any transfer independently checks actual injection/source cold certificate and target non9/proper10. Exact source and per-lane provenance in validation/S009. No minimality, census closure, novelty or headline advance.

## CLM-0064 — PROGRAMME_PROVED

No finite simple biplanar graph contains K5,13, K6,9 or K7,7; for a+b>=3 these are exactly the minimal unordered complete-bipartite violations of the two-layer bipartite Euler edge bound.

Sources: SRC-0009, SRC-0034.

Complete independent all-order proof with connected/tree/disconnected/small cases in research/S010_BIPARTITE_RESET.md. Classical counting attributed; not a complete bipartite thickness classification or novelty claim.

## CLM-0065 — PROGRAMME_PROVED

In an actual12-critical biplanar graph, a heavy odd low endblock or whole heavy odd low component with identical actual exterior neighbour sets has length exactly5.

Sources: SRC-0027, SRC-0009.

Any length>=7 gives six distinct low noncut/core vertices complete to nine distinct high vertices, hence K6,9. Triangles treated as cliques; light blocks/palette equality excluded from premise. This closes long-heavy-odd subroute, not universal colouring.

## CLM-0066 — PROGRAMME_PROVED

A12-critical biplanar graph cannot admit an independent high set R meeting each chosen heavy boundary at least twice, safe light-pair residual choices, and e(H-R)+|M_residual|<=54 simultaneously.

Sources: SRC-0027.

Full sufficient-extension contradiction, three safe-pair cases/unused colour/component boundaries in research/S010_SIMULTANEOUS_EXTENSION.md.112640 exact palette cases corroborate only. Existence of R/safe pairs/residual budget not proved; no universal upper improvement or new method priority.

## CLM-0067 — COMPUTED_EXACT

The explicit P4 joined to independent9 (13v39e) and C5 joined to independent9 (14v50e) are biplanar and exactly3-/4-chromatic respectively.

Sources: None; programme proof/computation..

Public labelled disjoint layers, independent LR/component sphere rotations, proper3/4 and hand path/cycle-plus-join lower proofs in validation/S010/local/results.json. New13/14 model pins/calibration and cold baseline gates passed. Local positives do not construct actual12-critical heavy components or lift9; no minimality/novelty claim.

## CLM-0068 — COMPUTED_EXACT

None of the fixed271 S003 exactchi10 rows contains an edge-preserving K5,13, K6,9 or K7,7 subgraph.

Sources: None; programme proof/computation..

977231 complete bounded bag allocations across813 source-row pairs; independent4096 direct-subset controls, labels in validation/S010/bipartite_detector.json. No row exclusions, planar converse, whole-census or distinct-isomorphism-class claim.


## CLM-0069 — PROGRAMME_PROVED

The ordinary Mycielski lift of any finite simple graph with chromatic number at least 9 cannot be biplanar.

Sources: SRC-0036 (primary abstract only; S011 proof self-contained).

Induced 9-critical H has minimum degree at least 8, hence m>=4n. M(H) is induced in M(G), has 2n+1 vertices and 3m+n>=13n edges, versus the 2-planar Euler limit 12n-6. Details in research/S011_CONSTRUCTION.md. Obstruction is only a construction-family filter, not EMP resolution or novelty.

## CLM-0070 — COMPUTED_EXACT

The six *specific labelled* S003 rows 2,55,59,61,199,200 are edge-critical exactly-10-chromatic graphs.

Sources: in-repository proof computations; no external priority claim.

Original no-9 DRAT proofs cold checked, explicit proper10 checked. All 863 edge deletions produced a valid 9-colouring independently checked in a separate standard-library implementation using a second graph6 expander. Permanent full witness archive validation/S011/edge_critical_witnesses.json.gz (SHA256 d43bfe323a52666a7811630f8cff549e7eed8fd8b628f2ff6a1cf84cbf26e554). Other rows/biplanarity remain UNKNOWN.

## CLM-0071 — PROGRAMME_PROVED

All original-edge / original-nonedge single swaps of a clique blow-up with bag sizes>=2 preserve the existence of a proper q-colouring after edge deletion; for S011's six fixed 10-edge-critical rows every one of **194,896 swaps is properly nine-colourable**. Source: original in-repository CAM0014 colours. Hand proof and independent complete CAM0015 witness audit in research/S012_CONSTRUCTION.md, validation/S012/SUMMARY.json; no biplanarity exclusions, general singleton/multi-swap claim or novelty assurance.

## CLM-0072 — PROGRAMME_PROVED

A finite simple biplanar graph retaining the original **induced** 11v50e nine-critical Sulanke H=K6 vee C5 and adding <=5 vertices is at most 9-chromatic. Direct criticality/degree/Euler induction (r1 universal apex density; r2..5 degree>=9 versus two-layer bound) in research/S012_CONSTRUCTION.md. Modifying H or taking 6+ new vertices is outside scope; no general chromatic upper bound or originality claim.

## CLM-0073 — PROGRAMME_PROVED

Any **hypothetical** biplanar 10-chromatic six-new-vertex extension of induced Sulanke H must have K6 or K6-e among new vertices and total 89 or90 edges on17 vertices; the K6-e case forces90 and both layers triangulations. Only necessary arithmetic; no such witness constructed. Details and scope in research/S012_CONSTRUCTION.md.


## CLM-0074 — PROGRAMME_PROVED
K6-e six-new-vertex induced Sulanke extension with necessary biplanar 90-edge budget always has nine-colouring by allowed-colour Hall (two nonadjacent new vertices may share a colour); details research/S013_CONSTRUCTION.md. Only conditional construction-family statement.

## CLM-0075 — PROGRAMME_PROVED
K6 six-new-vertex induced Sulanke extension with necessary 89/90 edges is nine-colourable unless it contains K9: five new degree-4-to-H neighbourhoods must coincide as a K4 if Hall extension fails under every proper H 9-colouring. Classical K9 nonbiplanarity CLM0022/SRC0014, independently checked.

## CLM-0076 — PROGRAMME_PROVED
Every biplanar G on <=17 vertices containing Sulanke H as ANY subgraph has chi(G)=9. H's five missing C5 chords individually create K9, so any biplanar H copy is induced; apply S012 <=5 and S013 six-extension cases. No claim about arbitrary 17-vertex graphs or general upper bound, novelty not cleared.

## CLM-0077 — COMPUTED_EXACT
GitHub Actions CAM0016 run38639416513 job116110828710 generated eighty 17v unions of actually planar edge-disjoint layers, LR+component rotation/Euler+proper colouring checked. Retained 17v90e 45+45 split with proper8 colour in validation/S013/layer_pair_control.json. Forty-eight tested two-edge modifications of six source blowups all partial, best12 unplaced, never classified nonbiplanar. Same-job full D043 smoke PASS 271/271 and native K9. No 10-chromatic split.

## CLM-0078 — PROGRAMME_PROVED

H=K6∨C5 is nine-chromatic and any single original edge deletion permits an eight-colouring, in three automorphism edge orbits (K6, join, cycle). See research/S014_CONSTRUCTION.md. This does not preserve non9 under rewiring.

## CLM-0079 — PROGRAMME_PROVED

A biplanar 18-vertex graph containing H with induced new-side K7 or K7-e has chi=9. CLM0076 deletion-critical degree condition, Euler deficit, Hall's theorem and old-C5 singleton recolouring show nine-colourability unless it contains forbidden K9. Full proof research/S014_CONSTRUCTION.md. Not all order18 graphs.

## CLM-0080 — PROGRAMME_PROVED

Remaining hypothetical biplanar chi>=10 H-containing order18 extensions require K7 minus m=2..4 edges, c_i=3+m_i+δ_i, Σδ_i<=4-m. Exactly7525 labelled missing-edge sets, only a combinatorial formula; no cross-incidence search or planar certification run. See research/S014_CONSTRUCTION.md.

## CLM-0081 — PROGRAMME_PROVED (elementary, NOT NOVEL)

For a simple n-vertex m-edge graph with an exact edge-disjoint biplanar partition E1,E2, Euler gives |E_j|<=3n-6 and hence max(0,m-(3n-6))<=|E_j|<=min(m,3n-6). Rows156,3/9,173 require respectively 62..66,63..72,64..69 edges in each planar layer. This does not prove a split exists, disprove biplanarity or improve χ₂; S016 exact SAT did NOT encode these new constraints. Source SRC-0005; proof in research/S016_ORIGINAL_CERTIFICATES.md.


## CLM-0082 — PROGRAMME_PROVED (elementary / non-novel)

For disjoint nonempty A,B with s≥3, the subgraph consisting exclusively of edges crossing A|B within each planar layer is bipartite planar and has at most 2s−4 edges; original G hence has at most4s−8 total crossing edges. Standard Euler fact, *necessary only*, no S021 biplanarity decision. See research/S021_ROW148_CROSS_EULER.md, source SRC-0005, independently verified120 source-indexed cross SAT inequalities.


## CLM-0083 — PROGRAMME_PROVED (elementary / non-novel)

For fixed disjoint labelled A,B,U partitioning E(G), every complete two-layer edge assignment uniquely corresponds to the set F of baseline-placed edges changing sides together with one of two layer choices for each edge of U. Thus exactly `binom(|A|+|B|,r)·2^|U|` complete assignments differ on exactly r baseline-placed edges. Planarity is hereditary under edge deletion: any nonplanar layer prefix in the exhaustive branching cannot become planar by adding remaining edges. Consequently fully exhausted radii rigorously describe that restricted labelled neighbourhood, **never** unrestricted original nonbiplanarity. See research/S022_ROW148_EXACT_NEIGHBOURHOOD.md.

## CLM-0084 — COMPUTED_EXACT (restricted radius, non-novel)

S022 CAM-0024 [run38765947247](https://github.com/jfairfaxball-348/Earth-Moon-problem/actions/runs/38765947247) completed exactly r=0,1,2,3 switchsets around the original148 frozen 62+63+6 partial: **1 + 125 + 7,750 + 317,750 = 325,626** distinct switch subsets, with all six unplaced edge placement possibilities explored or soundly pruned by nonplanarity. All radii marked EXHAUSTED_LOCAL_RADIUS with zero completed split; first unplaced (0,1) had no planar placement at any surviving baseline state. Source SHA256 4f8dab6cb2f936ba0c69613decab88f578e4692926baa09b4d387289cefae598, elapsed305.53s, peak39.4MiB; same-job 271/271 original CNF/native DRAT and K9 smoke PASS. This COMPUTED_EXACT finite search is not a checker-independent full original negative, does not classify graph148, and does not change 52 certified NONBIPLANAR/219 UNKNOWN or χ₂ classical9..12.


## CLM-0085 — PROGRAMME_PROVED (restricted conditional / novelty unchecked)
K6 universally joined to H within any biplanar graph forces chi(H)<=3 and hence chi<=9. Euler bounds e(H)<=9; K9 prohibition makes H triangle-free; triangle-free graphs with <=9 edges are 3-colourable by 4-critical minimum degree and the unique triangle-free cubic six-vertex graph K3,3. Complete hand proof and scope in research/S023_UPPER_VS_LOWER_AUDIT.md. Source: classical SRC-0005, SRC-0014.

## CLM-0086 — PROGRAMME_PROVED (necessary obstruction / novelty unchecked)
Every degree-11 vertex in any biplanar graph has >=6 nonedges between its 11 neighbours (induced 12-vertex Euler bound). In any 12-critical graph, all these nonedges must be Kempe-locked in every proper 11-colouring after deleting v. Not a reducibility theorem or universal chi<=11 bound. Hand proof and S004 adversarial witness in research/S023_UPPER_VS_LOWER_AUDIT.md. Sources: SRC-0005, SRC-0014.

## CLM-0087 — PROGRAMME_PROVED, elementary/non-novel
Thickness<=2 iff the original simple graph is edge-covered by two maximal sphere triangulations on the same vertices: complete each planar layer, or choose one covering triangulation for each original overlapping edge. For 25v131e row148, triangulation edge total 2*69=138 implies **q+r=7** (q common triangulation edges, r new exterior edges). This is global cover defect NOT edge-switch radius. Research in research/S024_GLOBAL_TRIANGULATION_COVER.md; full topology clauses specified, not implemented. Existing S018/Szeider prior art, no originality claim.

## CLM-0088 — COMPUTED_EXACT in finite recorded CAM0026 ONLY
Actions run38862555457 job116847945627 with full original271 and native retained/fresh K9 smoke passed. 18 preregistered maximal-planar pair trials: 17 edge-disjoint n22/28/36 pairs with explicit edges, checked rotation/Euler and SAT produced proper colourings using <=8 colours, one n28 overlapping pair. Thus every 17 candidate **fails** to be chi>=9; no original219 classification and no improvement to 9<=chi2<=12. Permanent validation/S024 and tools/s024_layer_first.py. A proper colour assignment is an upper chromatic certificate, never a lower certificate.


## CLM-0089 — PROGRAMME_PROVED
Complete two-sphere-triangulation encoding: per layer, triangle=>edges, every selected pair in exactly two selected triangles, exactly 3n-6 edges, every vertex covered, plus valid lazy LINK (vertex link is one cycle) and CONN (spanning connected) cuts. Any model violating no cut is a sphere triangulation (closed connected simplicial 2-manifold with V-E+F=2), and every sphere triangulation on n>=4 vertices satisfies all clauses. Elementary; implemented in tools/s025_tricover.py with independent decoder tools/s025_check.py. Validated (K8/K9P3/J1/J2 SAT with checked splits) but K9 UNKNOWN at 600 s, so not used for refutations. Unoriented triangles replace the S024 oriented-dart spec (orientability is automatic for chi=2).

## CLM-0090 — PROGRAMME_PROVED
Lemma B: in any biplanar decomposition (L1,L2) of G, if Q is a clique and R_1..R_k (|Q|+k=9) are pairwise disjoint vertex sets disjoint from Q, each dominating Q and pairwise joined by G-edges, then some L_j[R_i] is disconnected. Contract each R_i in both layers; union contains K9, which has thickness 3. Hand proof in research/S025_C5_OBSTRUCTIONS_CORPUS_CLOSURE.md section 5. Novelty not claimed.

## CLM-0091 — PROGRAMME_PROVED
Lemma C: let Q be a K8 of G, R disjoint from Q with r in R, and j a layer of a biplanar decomposition. If L_j[R] is connected and every q in Q-N_G(r) has an L_j-neighbour in R, contradiction. Hence the clause -c[R,j] | OR_q -a[q,R,j] (with c,a auxiliary connectivity/adjacency variables implied by spanning trees/edges) holds for every biplanar split. Contract R in L_j, keep only r in the other layer; union contains K9. Encoded in tools/s025_minor_cegar.py --lemmaC; every clause independently re-justified by tools/s025_check_minor_cert.py. Novelty not claimed; depends on K9 thickness 3.

## CLM-0092 — COMPUTED_EXACT
The following 18 clique blow-ups of C5 (17 vertices each) are NOT biplanar: C5[1,1,7,1,7], C5[1,2,6,1,7], C5[1,2,6,2,6], C5[1,3,5,1,7], C5[1,3,5,2,6], C5[1,3,5,3,5], C5[1,4,4,1,7], C5[1,4,4,2,6], C5[1,4,4,3,5], C5[1,4,4,4,4], C5[1,5,3,2,6], C5[1,5,3,3,5], C5[1,6,2,2,6], C5[2,2,5,3,5], C5[2,3,4,2,6], C5[2,3,4,4,4], C5[2,5,2,6,2], C5[3,3,3,3,5]. Per graph: Kuratowski+Lemma-C CEGAR UNSAT; every CNF clause re-justified; CNF regenerable byte-for-byte from gzipped lemma JSON (tools/s025_regen_cnf.py); S004-pinned native CaDiCaL DRAT proof VERIFIED by drat-trim. Certificates validation/S025/C5_CERTIFICATES.json and validation/S025/certs/. Conditional only on K9 thickness 3 (classical; programme DRAT).

## CLM-0093 — COMPUTED_EXACT
Every clique blow-up C5[a1..a5] with all a_i>=1, a_i+a_{i+1}<=8 and sum a_i<=16 is biplanar (262 dihedral classes, explicit independently checked splits). Every C5[a] violating a_i+a_{i+1}<=8 contains K9, and every C5[a] with sum>=19 fails the Euler or triangle-free cross-edge bound; every sum-18 filter-feasible class contains a sum-17 feasible class. Together with CLM-0092 this yields: C5[a] is biplanar iff a_i+a_{i+1}<=8 for all i and sum a_i<=16, PROVIDED the sum-17 classes not listed in CLM-0092 are also non-biplanar (status UNKNOWN for those). Positive side: validation/S025/C5_CLASSIFY.json.gz (E1/E2 per class, checked by tools/s025_check.check_split). Filter count 297 matches S004. The iff is complete only once all 26 sum-17 classes are certified.

## CLM-0094 — COMPUTED_EXACT
All 219 formerly BIPLANARITY_UNKNOWN rows of the original 271 exactly-chi10 clique blow-up corpus (including row148, sha 4f8dab6c...) contain a DRAT-certified non-biplanar C5 blow-up of CLM-0092 as a subgraph and are therefore NOT biplanar. With the 52 earlier certified rows, the entire 271-row corpus is non-biplanar. Explicit injective vertex maps, every obstruction edge checked to be a row edge (validation/S025/TRANSFER_271.json, tools/s025_transfer_all.py). Not a chi2 statement; the corpus is a restricted biased source.

## CLM-0095 — PROGRAMME_PROVED
C5[1,1,7,1,7] is not biplanar (hand proof): it is two K9-e copies sharing the vertex r plus the edge pq between their other non-adjacent endpoints; a one-layer path argument adds a missing edge to a layer and yields a biplanar K9. Independent cross-check of one CLM-0092 instance; section 6 of the S025 dossier.

## CLM-0096 — HEURISTIC
S025 exploratory annealing minima: row148 two-triangulation covers leave >=4 edges uncovered in all 5 runs; alpha<=3 biplanar graphs found for n<=24 (minima 1,4,13,35 at n=25..28); weighted (W=3, total 28) minima >=8; alpha<=4 found for n<=32. Search outcomes only, never bounds. validation/S025/ARM_A_FRONTIER.json, ROW148_ANNEAL.json. Zero-objective states are certificates of existence for the stated n only.

## CLM-0101 — COMPUTED_EXACT

P29-B14-0001, g6 MLo?KqX@`[}@PcYW_ with fourteen clique bags of size2, has28 vertices,154 edges,alpha3,omega8 and chi>=10, but is NOT biplanar. Independent assignment CNFs with26 native checked DRAT proofs show it avoids every K9-free sum17 C5 class. Hence K9 and all such C5 obstructions are insufficient biplanarity filters even in this restricted source.

validation/S026/filter-recovery/candidate: independent alpha3 enumeration,K9 absence,all clause justification,CNF byte regeneration,native DRAT. Search UNSAT107.8s, native solve3.35s/check2.83s; anneal defects8,7 are only heuristic.26 containment absence certificates include5 UNKNOWN obstructions without using their non-biplanarity. No novelty or chi2 advance. Positive-weight larger C5 blow-ups reduce to17 by vertex deletion; K9-containing ones cannot embed in this omega8 graph.

## CLM-0097 — PROGRAMME_PROVED

Two-branch one-layer contraction lemma: disjoint connected R,S outside K7 Q, with representatives r,s, layer neighbours replacing every missing Q-representative edge, and rs present in G or an R-S edge in that layer, contradict biplanarity.

Hand proof research/S026_TWO_BRANCH_LEMMA.md; independent clause checker s026_check_two_branch.py; actual-meaning positive controls; K9 thickness3 dependency. Necessary candidate filter only; no novelty claim.

## CLM-0098 — COMPUTED_EXACT

S026 additionally certifies non-biplanarity of C5 weights ['24335', '23525', '23534']. Cumulative 21/26 sum17 classes certified; remaining ['23435', '24344', '24425', '33344', '33434'] UNKNOWN. All262 K9-free sum<=16 classes independently rechecked biplanar. The full iff remains pending unless all26 are certified.

validation/S026/local per-graph clause justification, byte CNF regeneration and native checked DRAT. Three recovered S025 cut sets newly obtain complete proofs. Caps are UNKNOWN; original S025 claims retained historically.

## CLM-0099 — PROGRAMME_PROVED

Direct quotient-assignment CNF with exactly-one bag rows, explicit bag-capacity clauses, nonedge incompatibility and within-true-twin ordering is SAT iff a fixed clique blow-up obstruction embeds as a non-induced subgraph of the target clique blow-up.

research/S026_CONTAINMENT_ENCODING.md. Independent decoder checks explicit injective vertex maps on labelled graph edges. A negative needs checked native DRAT for the exact CNF; no encoder/cardinality-library dependence.

## CLM-0100 — COMPUTED_EXACT

S026 restricted 28-vertex alpha<=3 source:2185 models,2180 independently checked old-C5 transfers,one initial filter timeout and four initially admitted graphs. Each admitted graph has alpha=3, noK9, and72 total native DRAT proofs show old18 absence. Each contains a newly certified obstruction, so all4 are NON-BIPLANAR. Five zero-model exact profile CNFs have native DRAT proofs.

P29-B14-0001 is a fifth admitted candidate:28 vertices,154 edges,alpha3,omega8,chi>=10 by counting;21 native DRAT proofs certify absence of all currently certified C5 obstructions. Its biplanarity verdict is NONBIPLANAR_CERTIFIED. All5 remaining C5 classes also have native DRAT absence proofs. Thus P29 avoids all26 sum17 classes, yet is NON-BIPLANAR_CERTIFIED. All2185 generated source models are now excluded; generator profiles remain capped, not exhaustive. validation/S026/source and audit. Base orders9..14,30 fixed profiles,seed260018,capped model counts and SAT calls; not an exhaustive family theorem or headline advance. An explicit proper colouring would only be an upper bound; chi>=10 here follows from28/alpha3, while biplanarity fails.

## CLM-0102 — PROGRAMME_PROVED

Support lemma: if a bag assignment f of a certified non-biplanar clique blow-up H=A[u] into a fixed labelled profile w respects capacities and every cross-bag H edge uses a base pair in S, then every base graph B with S a subset of E(B) has a non-biplanar blow-up B[w]; weight-preserving relabellings of S and whole-bag Euler-excess edge sets give equally sound generator clauses.

research/S027_LEARNED_OBSTRUCTIONS.md. Sound only for the fixed capacities w; learned only from certified obstructions. Independent checker tools/s027_check_learned.py with three rejected corrupted-clause controls. Sources: SRC-0014, SRC-0042.

## CLM-0103 — COMPUTED_EXACT

S027 profile-domain closure: for 13 of the 30 seed-270018 profiles (indices 0-8,15,16,17,25), no base graph B with alpha(B[w])<=3, omega(B[w])<=8 and at most 156 blow-up edges yields a biplanar 28-vertex clique blow-up B[w].

Each profile CNF = base constraints + learned PRELOAD/CONTAIN/EULER(+PERM) clauses, no blocking clauses; every learned clause independently justified, CNF regenerated byte-identically, native CaDiCaL DRAT verified by drat-trim and cold-replayed (validation/S027/REPLAY.json). Finite fixed-profile statements only; members with alpha>=4 not addressed; edge-bound encoding (pysat seqcounter) adversarially tested at 1200 boundary-biased assignments. No headline advance. Sources: SRC-0005, SRC-0014, SRC-0037, SRC-0012, SRC-0017, SRC-0042.

## CLM-0104 — COMPUTED_EXACT

Three new certified non-biplanar clique blow-ups: P29-B14-0001 minus one vertex of bag 12 (27 vertices), and P26-B11-0051 (base JHOW}Ai|@m?, w=[7,4,3,3,3,2,2,1,1,1,1], 155 edges) and P27-B12-0040 (base KQOGlL[BactB, w=[3,3,3,3,2^8], 154 edges), both 28 vertices with alpha=3, omega=8, chi>=10 by counting, each avoiding all 23 previously certified obstructions by native DRAT containment proofs.

S025 minor CEGAR --lemmaC5 UNSAT (59s, 8s, 31s), clause justification, byte regeneration, native DRAT, cold replay. Being non-biplanar they are NOT witnesses. Twin symmetry: all bag-12 deletions of P29 are isomorphic. validation/S027/local/descent and source/candidates. Sources: SRC-0005, SRC-0014, SRC-0037, SRC-0012, SRC-0017, SRC-0042.

## CLM-0105 — COMPUTED_EXACT

C5[2,3,4,3,5], C5[2,4,3,4,4] and C5[2,4,4,2,5] are not biplanar; with S025/S026 this gives 24 of the 26 sum-17 K9-free C5 clique blow-up classes certified non-biplanar. C5[3,3,4,3,4] and C5[3,3,3,4,4] remain BIPLANARITY_UNKNOWN after 3600s each.

Two-branch lemma (research/S026_TWO_BRANCH_LEMMA.md) with branch sets of size 2..4 seeded by re-verified S026 Kuratowski cuts; independent S026 two-branch checker, S027 byte regeneration, native DRAT (solve 61/262/143s, check 105/552/194s), cold replay. Full C5 iff NOT closed. Patil (SRC-0017) states the C5[3,4,3,4,3] exclusion; Trivedi (SRC-0012) claims C5 blow-ups 9-colourable; no novelty claimed. Sources: SRC-0005, SRC-0014, SRC-0037, SRC-0012, SRC-0017, SRC-0042, SRC-0007.

## CLM-0106 — COMPUTED_EXACT

S027 learned-obstruction source: 1831 labelled models over 30 profiles (seed 270018, caps 100 models/180s per profile); 1401 excluded by checked certified-obstruction maps, 346 by Euler subset violations, 0 by cut density/closed K6; 84 filter-clean graphs (6 admitted, 78 surplus), all independently rechecked as 28-vertex, <=156 edges, alpha<=3, omega<=8.

Of the 6 admitted, 2 certified non-biplanar (CLM-0104) and 4 (P10-B10-0001, P11-B10-0067, P20-B11-0070, P22-B11-0043) BIPLANARITY_UNKNOWN after 2x60s anneals (best 10-15 uncovered edges, heuristic) and 600s exact. The 78 surplus are UNKNOWN, untested. Capped labelled source, not exhaustive; no chi>=10 biplanar witness; 9<=chi_2<=12. Sources: SRC-0005, SRC-0014, SRC-0037, SRC-0012, SRC-0017, SRC-0042.

## CLM-0107 — COMPUTED_EXACT

S028 deletion descent: 13 clique blow-ups obtained by vertex deletion from P26-B11-0051 and P27-B12-0040 (orders 27 down to 18) are certified non-biplanar, including D036 = B[7,3,2,2,1,1,1,1] with base graph6 GJaVBo (18 vertices, 78 edges, omega 8).

S025 minor CEGAR --lemmaC5 UNSAT within 120s each, clause justification, byte regeneration, native DRAT, cold replay (validation/S028/REPLAY.json). Each tested child first screened as not containing an already certified obstruction (screen only, not a DRAT absence proof). Not witnesses (alpha/counting lost). Two 17/18-vertex children have checked biplanar splits; 44 tested children UNKNOWN at 120s. No minimality claim. Sources: SRC-0005, SRC-0014, SRC-0037, SRC-0012, SRC-0017, SRC-0042.

## CLM-0108 — COMPUTED_EXACT

All 4 S027 admitted UNKNOWN graphs and 71 of the 78 S027 surplus filter-clean graphs contain a certified non-biplanar obstruction (explicitly checked maps; mostly C5[2,4,3,4,4] and C5[2,3,4,3,5]), hence are not biplanar; 9 surplus graphs remain screen-clean UNKNOWN.

validation/S028/local/REFILTER_S027.json; explicit injective maps checked on every target edge. Screen-clean means no map found within the conflict budget, not certified absence. Sources: SRC-0005, SRC-0014, SRC-0037, SRC-0012, SRC-0017, SRC-0042.

## CLM-0109 — COMPUTED_EXACT

S028 rerun of the seed-270018 source closes 16 of 30 profiles (S027 13 plus indices 12, 14, 24): in each, no alpha<=3, K9-free, <=156-edge 28-vertex clique blow-up is biplanar.

All learned clauses independently justified, CNFs regenerated byte-identically, native DRAT, cold replay; closed profiles have no unresolved blocking dependency. 1522 models, 1235 excluded by checked obstruction maps, 263 by Euler subset clauses; 4 new admitted, 20 surplus. Finite fixed-profile statements only. Sources: SRC-0005, SRC-0014, SRC-0037, SRC-0012, SRC-0017, SRC-0042.

## CLM-0110 — PROGRAMME_PROVED

Lemma F: a biplanar graph with alpha<=3 on n>=3 vertices has n<=36 (Turan vs 6n-12; n=37 forces K13+K12+K12 containing K9).

Full written proof in research/S029_LANDSCAPE.md section 7. Superseded by CLM-0111 and the SRC-0045 claim; elementary; no novelty claimed. Sources: SRC-0014.

## CLM-0111 — SOURCE_STATED

A biplanar graph with alpha<=3 has at most 30 vertices (deg(v)>=n-19 from Szeider's alpha<=2 => n<=18, then Euler).

Re-derived by hand in research/S029_LANDSCAPE.md section 7; validity inherits SRC-0037's computer-assisted Theorem 1 (not replayed). Source-stated in paper 59 section 4. Sources: SRC-0045, SRC-0037.

## CLM-0112 — PROGRAMME_PROVED

A biplanar graph with alpha<=3 and chi>=10 forced by counting exists iff a biplanar graph on exactly 28 vertices with alpha<=3 (Gethner-Sulanke OP1(b)) exists; every such 28-vertex graph has chi>=10.

Induced subgraphs preserve biplanarity and alpha<=3; ceil(28/3)=10 and n/3<=9 for n<=27. Trivial; attribution to OP1(b). Sources: SRC-0003, SRC-0037.

## CLM-0113 — SOURCE_STATED

rStation claims (unrefereed): alpha<=3 biplanar => n<=28; no 11-regular alpha<=3 biplanar graph on 28 vertices; every biplanar graph on <=20 vertices is 9-colourable; 10-critical biplanar on 21 vertices has alpha=3. Open there: delta<=10 and delta=11 with m in {155,156} at n=28; T3.

Recorded for prioritisation and attribution only; not used as a discard filter until re-proved or replayed. Sources: SRC-0045, SRC-0046, SRC-0047, SRC-0050.

## CLM-0114 — PROGRAMME_PROVED

Necessary order28 alpha<=3 biplanar filters: K9-free,117<=m<=156,delta<=11, every triangle-free subgraph has<=104 edges. Unconditionally delta>=8; conditionally on SRC-0037 Theorem1 delta>=9.

Full attributed proofs sessions/S030/RESEARCH.md; the conditional delta9 statement does not discharge S8 without its source premise. No novelty or colouring theorem. Sources: SRC-0014, SRC-0012, SRC-0037.

## CLM-0115 — PROGRAMME_PROVED

Every K9-free order28 graph of minimum degree11 can be relabelled with independent roots0,1,2, neighbors of0 exactly3..13, and nondecreasing adjacency-to-(1,2) types in blocks3..13 and14..27. A biplanar split can put edge03 in layer1.

Antineighborhood of a degree11 vertex has16 vertices and is not a clique; pick a nonadjacent pair, fix the root star, sort within blocks, exchange layers. Full proof sessions/S030/RESEARCH.md. No automorphism assumption and no novelty. Sources: SRC-0014, SRC-0045.

## CLM-0116 — COMPUTED_EXACT

Paper59 v3 finite branches q=2,3,4 regenerate71834-variable173170-clause formulas and have independently checked49,188,193 RUP additions ending in empty clauses.

Supplied stdlib checker plus independent naive unit propagation; all15 supplied file hashes match API manifest. This is only the propositional part: full11-regular graph exclusion remains SOURCE_STATED; hand coverage and reductions are separate premises. Sources: SRC-0057.

## CLM-0117 — COMPUTED_EXACT

S031 finite replay checks46 saved S11 relaxation assignments chronologically,1809 sound semantic cuts and the exact regenerated17976-variable336030-clause final formula; both layers of each saved model have checked nonplanar subdivisions.

validation/S031/SEARCH_REPLAY.json; scripts/replay_s031_search.py. This is a finite audit only:28692s WALL_CAPPED, S11 UNKNOWN, no certified stratum or biplanar witness.1629 K9/180 Kuratowski cuts total,1114 seeds/695 new. No complete graph biplanarity exclusion inferred from one rejected split. Sources: internal saved assignments and independently checked cut certificates; no external theorem promoted.

## CLM-0118 — COMPUTED_EXACT

S032 300s native partial-planarity diagnostic emits162536 negative single-layer Kuratowski clauses, all independently checked by subdivision suppression; the336030-clause17976-variable S031 formula is retained by a checked bijective literal renaming.

artifacts/tmp/S032/DIAGNOSTIC_AUDIT.json and frozen validation/S032/start/DIAGNOSTIC_AUDIT.json. Native829538 planarity checks, no model, cap UNKNOWN; no graph/stratum exclusion. Scoped native controls retain free K9 UNKNOWN. The later campaign was owner-stopped under D070, UNKNOWN; see CLM0119 for the final finite audit. Source: SRC-0055 (method attribution only); independent internal audit.

## CLM-0119 — COMPUTED_EXACT

All2579937 persisted S032 geometric clauses independently satisfy the single-layer K5/K33-subdivision check; original336030 clauses/17976 variables retained by independently checked bijective renaming.

Owner-stopped campaign UNKNOWN; no complete model, witness or whole-stratum proof. Lossless189309949-byte rule archive matches final SHA256. Rebuilt progress tools pass finite controls; encoded cell128 DRAT closure is baseline encoder/symmetry closure, not a new nonbiplanarity theorem or increment attributable to learned rules. Exact projected graph count and ETA not computed. Source: SRC-0055 (method attribution); internal independent audit.

## CLM-0120 — COMPUTED_EXACT

S034 finite audit checks93047 persisted additional single-layer K5/K33-subdivision clause occurrences and exact256-region partition;16 encoded region formulas match original independently verified DRAT receipts.

validation/S034/SUMMARY.json and FINAL_MANIFEST.json.102 visits,240 unresolved, safety disk stop. No fresh second DRAT replay; final audit checks reconstructed formula hashes, proof/log hashes and pinned successful original checker receipts. No individual graph decision, whole stratum, learned-rule benefit, exact projected count, ETA or lower-bound advance. Full runtime bytes archived losslessly. SRC-0055 method attribution only.

## CLM-0121 — COMPUTED_EXACT

S035 final finite audit reconstructs247 encoded formula hashes and checks original independently verified proof/checker receipts; nine regions remain UNKNOWN.

validation/S035/closeout/AUDIT.json and PREFIX_AUDIT.json. Accepted and retained geometric journal occurrences independently subdivision-audited; overlapping prefixes are not new unique clauses. No fresh final DRAT replay, individual graph exclusion, whole-stratum decision, SAT witness or headline advance. Source attribution method only;9<=chi2<=12. Lossless delta actual restore verified; private CDCL RAM is not serialized.

## CLM-0122 — COMPUTED_EXACT

S036 closeout audit: all 60 S036 geometric clause blocks (14165211 occurrences) are independently checked Kuratowski-subdivision lemmas with matching SHA256/counts; the nine S11 regions remain UNKNOWN.

validation/S036/closeout/CUTS_AUDIT.json, STOP_RECORD.json, SAT_FINAL_AUDIT.json, REGIONS_FINAL.json. Occurrences overlap across blocks and are not unique clauses. No SAT witness, native UNSAT, region closure, whole-stratum decision or headline advance; private CDCL not serialized; 9<=chi2<=12. Source attribution method only.

## CLM-0123 — PROGRAMME_PROVED

For the actual sorted S11 encoding and registered eight-bit partition, exactly the nine prefixes 0,1,3,7,15,31,63,127,255 satisfy sorting alone; all 247 historical certified closed prefixes violate sorting.

Tiny monotone-type proof plus independent exhaustive 65536 local assignments, full-eleven-position DP, all 16 type truth-table rows, frozen formula/mapping hash and exact historical certificate-ID comparison. tools/s037_symmetry.py; validation/S037/SYMMETRY.json. No fresh historical DRAT replay, graph exclusion or surviving S11 satisfiability decision.

## CLM-0124 — COMPUTED_EXACT

S037 preserved 19 independently checked saved planar-layer records (including duplicates), best 91/125 independent four-sets at 156/155 edges. Every saved pair has a checked proper colouring with at most nine colours.

Explicit layers, sphere rotation certificates, direct 20475-four-set enumeration and colourings: validation/S037/PAIR_CHECKS.json. Discovery heuristics and capped permutation solves remain UNKNOWN. Nonplanar hitting relaxations are not witnesses. Source IDs attribute methods, not these computations; 9<=chi2<=12.

## CLM-0125 — COMPUTED_EXACT

The explicit S037 91-violation pair has 43 admissible disjoint single flips, all with at least 93 violations. Two explicit 155-edge fixed layer splits admit no disjoint one-edge completion of their second layer, across all embeddings.

Direct finite neighbor enumeration plus 446 explicit independently checked K5/K33 subdivisions covering all 223 absent pairs in each fixed split. validation/S037/STRUCTURE.json and NONEXTENSION.json. Elementary deficit-one/degree lemmas in RESEARCH.md; no novelty claimed. Does not exclude alternative repartitioning, larger patch moves, other graphs or a global witness.

## CLM-0126 — PROGRAMME_PROVED

For a selected tree-dual plane patch with r+1 faces (triangles except for at most one quadrilateral), a simple boundary and no interior vertex, all compatible r-chord noncrossing fillings preserve the layer embedding and deficit. Added edges must hit a current independent four-set for strict objective improvement.

Elementary disk Euler/gluing and monotonicity proofs in sessions/S038/RESEARCH.md; independent polygon/chord controls and trace replay. No novelty claim; only the selected patch family, not all planar edge changes.

## CLM-0127 — COMPUTED_EXACT

Neither original S03791/125 state has a strict improvement in one-layer disk supports1..4 or joint support splits1+1,1+2,2+1,2+2, in the selected fixed embeddings.

28039 family-member records, including overlap across support families, matched exactly by independent removed-edge/chord-subset replay. validation/S038/neighborhood-*.json.gz, coupled/, radius4/ and replay receipts. Does not cover1+3/3+1, interior vertices, disconnected supports, larger moves, other embeddings, other seeds or non-monotone escape paths.

## CLM-0128 — COMPUTED_EXACT

S038 explicitly validates22 saved planar-layer records (including duplicates); best discovery scores91/123 at156/155 edges. All records have proper <=9-colourings; saved123 states have8-colourings.

validation/S038/PAIR_CHECKS.json and exact transition replay. No lower-bound advance. Twelve matched capped arms show no best-score advantage for patches over single moves; capped searches remain HEURISTIC/UNKNOWN. Source IDs attribute related methods only, not these exact results;9..12 unchanged.

## CLM-0129 — PROGRAMME_PROVED

A degree d simple-disk vertex star with q incident quadrilaterals has rim length d+q. Filling with d-3 noncrossing diagonals and q quads, then inserting the same vertex into a triangle, preserves the layer edge count and planar deficit; final opposite-layer disjointness must be checked.

Elementary counting/gluing proof in sessions/S039/RESEARCH.md; implemented only3<=d<=6,q<=1. SRC0061 is related insertion/removal documentation, not the proof or a novelty claim.

## CLM-0130 — COMPUTED_EXACT

Selected degree3..6 star neighborhoods at the frozen S03891/123 inputs have766/1045 unique effects at156/155 edges, minimum83/116 and4/5 strict improvements.

All1811 effects exactly reproduced by independent chord-subset/polygon-splitting replay. These fixed-embedding neighborhoods omit degree2/>6, non-simple links, simultaneous other-layer moves and arbitrary embeddings. No global exclusion.

## CLM-0131 — COMPUTED_EXACT

S039 saved planar pairs reach82/79 independent four-sets at156/155 edges. All22 saved records have checked <=9-colourings. The saved155 star bests91/79 have alpha exactly4; best15682 has an independent5-set.

Explicit pair, sphere, colouring, all20475 four-set checks and762 trace transitions independently replayed. Two-seed matched heuristic discovery improves both basins but gives no statistical superiority, whole-stratum decision or chi10 witness. SRC0054 attributes existing relocation experimentation.

## CLM-0132 — PROGRAMME_PROVED

The verified K6-join-C5 core has chi=9. Paired disjoint-face coning through triangular/quadrilateral faces preserves a9-colouring because every insertion has <=8 earlier neighbors. Four saved order28 seeds and their protected search bests have exact chi9.

Core layer26/24 rotations and clique/join/cycle checked from inherited Sulanke record; all17 insertions per seed independently reconstructed. Pure coning is a calibration family, not a chi10 source. Subsequent non-insertion moves preserve the lower bound only; separate saved colourings establish their upper bound9. Old through17 exclusions not repeated.

## CLM-0133 — PROGRAMME_PROVED

For single-layer components a (layer0) and b (layer1) that each keep their own layer a simple sphere map, the final layers are edge-disjoint iff C_a<=R_b, C_b<=R_a and A_a,A_b are disjoint, where C=A meets the other layer. Type1 pairs (one C empty) are two-step sequential S039 paths; type2 pairs (both nonempty) are not two-step compositions of their components.

Set identity L0'&L1'=(C_b-R_a)|(C_a-R_b)|(A_a&A_b); proof in sessions/S040/RESEARCH.md. Controlled on full cartesian products (14.6M pairs) and by per-move replay. SRC0060 is related simultaneous-flip context only, not the proof.

## CLM-0134 — COMPUTED_EXACT

At the S039 bests (82 independent four-sets at156 edges, 79 at155), the registered degree3..6 one-star-per-layer coordinated neighborhoods, including S039-legal singles, have216582/119281 exactly scored states and no strict improvement; minima single/type0/type1/type2 are82/89/90/96 and80/83/88/79.

Independent chord-subset regeneration over the full cartesian product with delta scoring and with OR masks reproduces both canonical table hashes. Fixed embeddings and the registered family only; coordinated flips/patches, multi-star moves and other embeddings unsearched.

## CLM-0135 — COMPUTED_EXACT

S040 matched arms (12 unprotected, 4 protected; caps150 CPU s, plateau30) end at their starts82/79 except protected coord seed4010 (193->192). The registered D077 criteria (A) witness, (B) halving to <=41/<=39 in all four coord arms, (C) protected <=39 all fail: decision PIVOT. All24 saved records have checked <=9-colourings.

482 transitions, sphere rotations, all20475 four-sets and colourings independently replayed; protected bests keep the Sulanke core (exact chi9). Two seeds and early plateaus give no statistical or global statement. Heuristic verdict UNKNOWN.

## CLM-0136 — COMPUTED_EXACT

At the S040 inputs the independent-four-set hitting number is exactly5 (156) and7 (155); every four-set has a pair addable by an S039-legal single move, and only2/5 useful pairs need relaxed pairs. Post-hoc, the minimum hitting sets complete K10 from omega8 unions, the K9-safe hitting number is exactly17/11, and that safe set still forms K9/K10; label-fixed alpha<=3 repairs within edit distance10/13 contain K10.

Packings and hitting sets checked in code; K9 non-biplanarity inherited (CLM0022/SRC0014). Label-fixed statements only, not about relabelled or arbitrary graphs. Post-hoc items registered in PLAN_ADDENDUM.md after the gate; explanatory learning, no construction or biplanarity claim.

## CLM-0137 — PROGRAMME_PROVED

If sigma != id of odd prime order p preserves a simple sphere triangulation, it fixes no edge, fixes a face only if p=3, and #fixed vertices + #invariant faces = 2. Hence a layer-preserving automorphism of odd prime order of a 156-edge 28-vertex biplanar pair has order 13 (exactly two fixed vertices) or 3 (exactly one fixed vertex).

Proof in sessions/S041/RESEARCH.md from classical inputs (3-connectivity of triangulations, Whitney uniqueness, Lefschetz on S^2). Explains why fixed-point-free Z7 cannot preserve layers (cf. SRC-0048). Layer-swapping symmetries, involutions and 155-edge pairs not covered.

## CLM-0138 — COMPUTED_EXACT

Every 156-edge 28-vertex biplanar pair with a layer-preserving automorphism of order13 is among 3510 explicitly enumerated pairs of 156 certified planar invariant layers (from 50600 certified candidates); none has alpha<=3, and the minimum number of independent four-sets is767.

Nonplanarity certified by failed necessary triangulation tests or stdlib-checked Kuratowski subdivisions, planarity by checked rotations; portable stdlib replay in CI. Uses CLM-0137 and a pair lemma. Not a statement about order3, involutions or non-symmetric graphs.

## CLM-0139 — PROGRAMME_PROVED

Conditional on the Kostochka-Yancey bound: no (generalized) Mycielskian of a 9-chromatic graph is biplanar, and a biplanar 10-chromatic join must be K1vH9, K2vH8 or K3vH7 (h<=16) with omega(H)<=8-a and apex budgets e(H)<=5h-6, 4h-1, 3h+3; for a Hajos-join H the apex case needs e(H)<=5h-7.

Exact integer tables in validation/S041/P2_COUNTING.json; K4vH6/K5vH5 cases removed with Gallai join theorem (SRC-0027) and the classical 11-vertex triangle-free 4-chromatic minimum. Necessary conditions only, no construction.

## CLM-0140 — COMPUTED_EXACT

The graphs K5 v pentagonal bipyramid = (K7-e)vC5 (12 vertices, 60 edges), (K4-e)vHajos(K6,K6) (15, 78) and (K3-e)vHajos(K7,K7) (16, 82) are not biplanar. Hence no K1vH with H containing Sulanke K6vC5 minus at most one edge, and no apex-over-Hajos composite using leaves Sulanke, K3vHajos(K6,K6) or K2vHajos(K7,K7), is biplanar.

S025 Lemma-B/C K9-minor CEGAR (CLM0090/0091; K9 premise CLM0022), pinned CaDiCaL DRAT verified by pinned drat-trim, every clause justified; zero Kuratowski lemmas needed. Plain Kuratowski CEGAR was UNKNOWN after 600 s. Hajos biplanarity is BGS prior art (SRC-0002).

## CLM-0141 — PROGRAMME_PROVED

If H is a Hajos composite of (10-a)-critical graphs (a=1,2,3) and some composition leaf L has every census leaf graph K_av(L-e) non-biplanar, then K_avH is not biplanar: each e gives a K9, an Euler-infeasible K_av(L-e), or a census leaf graph contained in K_avH.

Proof in sessions/S042/RESEARCH.md. Covers Hajos composites and edge-deleted DHGO operands only; vertex-split operands are not covered.

## CLM-0142 — PROGRAMME_PROVED

For apex leaves on at most 21 vertices exactly 45 (a,c,factor) types meet the leaf budget: 15 resolved (odd cycle C5, 6-Ore on 11, 7-Ore on 19, empty 7-critical orders 17-18) and 30 unresolved non-Ore windows (9-critical 17-21, 8-critical 15-21, 7-critical 13-16 vertices).

Gallai join decomposition, Kostochka-Yancey bound with equality iff k-Ore and the non-Ore bound of SRC-0020 Theorem 6 (statement-level). Table independently re-derived by separately written stdlib code.

## CLM-0143 — COMPUTED_EXACT

All 97 non-isomorphic apex leaf graphs from the resolved types (plus PARTIAL 7-Ore/13 members) are not biplanar; 23514 (a,L,e) choices reduce to them. Hence no apex-over-Hajos composite with a leaf of these types is biplanar.

Lemma-B/C CEGAR (CLM0090/0091; K9 premise CLM0022), pinned DRAT verified by pinned drat-trim, every clause re-justified; independent VF2 replay; CNFs regenerate byte-identically and the committed DRAT re-verifies. Unresolved windows not excluded.

## CLM-0144 — PROGRAMME_PROVED

Conditional on CLM0137, the order3 layer-preserving156-edge28-vertex alpha<=3 class is represented without loss by126 size3 pair-orbits, exactly26 per disjoint layer,6831 four-set orbit clauses, two pinned distinct invariant triangles and17 sound subgroup lex-leader constraints. Every recorded Kuratowski orbit-support clause is independently justified.

sessions/S043/PLAN.md and RESEARCH.md; stdlib checker reconstructs all36200 base clauses and checks every subdivision. This encoding theorem and the recorded cuts do not settle a capped class. No global upper-bound consequence or full normaliser canonicalisation is claimed.

## S044 scope correction — CLM-0140, CLM-0141, CLM-0143

Historical sections above are superseded for the iterated-composition implication only.

CLM-0140: The three explicit S041 apex leaf graphs (K7-e) join C5, (K4-e) join Hajos(K6,K6), and (K3-e) join Hajos(K7,K7) are not biplanar. A graph containing any certified obstruction is excluded. Arbitrary iterated mixed compositions with only one tested leaf are not excluded by the recorded leaf-containment proof.

CLM-0141: If K_a join H contains a surviving K_a join (L-e) with a certified non-biplanarity verdict, then K_a join H is non-biplanar. For iterated Step-One Hajos trees, testing every edge deletion for EVERY leaf is sufficient (CLM-0145); one tested leaf somewhere in an arbitrary mixed tree is not justified by the former proof.

CLM-0143: All 97 S042 non-isomorphic apex leaf graphs from resolved types and PARTIAL 7-Ore/13 members are certified non-biplanar; 23514 choices reduce to these graphs. Their certificates are unchanged. Composition exclusions require a surviving obstruction or the all-tested-leaves hypothesis of CLM-0145; unresolved windows remain open.

Original JSON entries: validation/S044/CORRECTIONS.json. All 97 individual certificates remain intact.

## CLM-0145 — PROGRAMME_PROVED

For a Step-One Hajos tree of t>=2 leaf copies, some leaf loses at most one original edge, since at most 2t-2 original leaf edges are deleted. Thus if every K_a join (L-e) for EVERY leaf and edge is certified non-biplanar, K_a join H is non-biplanar. A specified leaf can lose more than one edge; one tested leaf in an arbitrary mixed tree is not covered by this proof.

Written injectivity/provenance and deletion-count proof in sessions/S044/SCOPE_CORRECTION.md. Fixed three-triangle control checks the designated-copy issue only. No independent-set identification, general DHGO split, formalisation or global counterexample is claimed.

## CLM-0146 — PROGRAMME_PROVED

For every map c from V to at most nine colours, every non-nine-colourable graph on V has an edge inside a class of c. Consequently the disjunction of union-edge variables within those classes is a necessary clause for the chi>=10 construction search.

Elementary contrapositive: absence of all same-class edges makes c proper. S045 RESEARCH.md; independent 4-vertex truth table controls and saved colouring certificates. This is an encoding lemma, not a graph exclusion or bound advance.

## CLM-0147 — PROGRAMME_PROVED

Every biplanar graph with chi>=10 contains a biplanar 10-critical subgraph H; H has minimum degree >=9, is connected with no cut vertex, is K9-free, has n>=11 and 9n/2<=|E(H)|<=6n-12. Hence the domain of labelled layer pairs of order exactly n with union minimum degree >=9 contains every 10-critical biplanar graph of order n; it is not an order-at-most-n domain.

Classical criticality arguments written in sessions/S046/RESEARCH.md section 1; K9 non-biplanarity from SRC-0014. The Kostochka-Yancey bound (SRC-0011) is recorded, not encoded. Construction filter only; no exclusion claimed.

## CLM-0148 — PROGRAMME_PROVED

For any set of layer assignments closed under vertex relabelling and layer swap, if nonempty it contains an assignment whose union adjacency rows satisfy row_i >=lex row_j over columns other than i,j for all i<j and whose first present union pair lies in layer 1.

Self-contained proof via the lexicographically maximal full-row concatenation, sessions/S046/RESEARCH.md section 2; CNF and soundness exhaustively controlled at n=4,5 (classes) and n=5,6 (graphs), validation/S046/CONTROLS.json. Removes equivalent labellings only; no automorphism required. Attribution to SRC-0072 (metadata only).

## CLM-0149 — COMPUTED_EXACT

Of the 642381 saved S045 candidate records, 640299 (99.676%) have an empty 9-core and are therefore 8-degenerate and 9-colourable by smallest-last greedy; none has minimum degree >=9; there are no labelled duplicate unions or layer assignments. All 300 registered stratified sample records have explicit checked colourings with at most 8 colours.

validation/S046/diagnostics/E1.json and E1_CERTS.json.gz; the NumPy census was cross-checked against NetworkX core numbers on all sampled records. Describes saved records only, not the S045 domain or coverage.

## CLM-0150 — COMPUTED_EXACT

In the 15 registered S046 matched pilots (orders 24,28,32,40,50; arms baseline, minimum-degree-9 core, core plus lex-leader symmetry; 60 s each, k=9), all 300 analysed candidates have explicit checked colourings with at most 8 colours; no arm met the registered targeting criterion; all runs ended at the time cap.

validation/S046/pilots/E2.json, E3.json, E3_CERTS.json.gz and runs/. A statement about these runs only; no domain exclusion, coverage or witness probability.

## CLM-0151 — COMPUTED_EXACT

With k=8 the S046 colouring-feedback generator found a non-8-colourable biplanar graph (exactly K6 v C5, chi=9, drat-trim verified) at n=11 in arms B and C, and found none within 40 s in arm C at n=13,15,17,20,24, arm B at n=15,20 and arm CS at n=15,20.

Post-hoc amendment A1, validation/S046/AMENDMENT_A1.json and calibration/A1.json; certificates under validation/S046/certificates. Not-found rows are UNKNOWN for existence; a padded K6 v C5 lies in the B domain at n=15,20. Calibration of the mechanism only.

## CLM-0152 — PROGRAMME_PROVED

For k>=8 let G be a minimum-order (then minimum-size) non-k-colourable biplanar graph. For every K8 Q of G with vertex excesses d(q)-k sorted e_1<=...<=e_8, some j in {2,...,8} has e_j>=j-1. Hence no K8 of G consists of degree-k vertices; if seven vertices of a K8 have degree k the eighth has degree >=k+7; and if Delta(G)<=k+1 every K8 has at most one vertex of degree k.

Hand proof in upper-bound/low-k8/README.md: Szeider's K9-contraction identification (SRC-0074, property (iv), proof repeated there) colours G-Q via a smaller biplanar graph in which a neighbour s of a low vertex of Q inherits the outside neighbourhood of some x in Q; Hall's theorem then extends to Q. Minimum-order counterexamples only. Rechecked step by step in a second session on 21 December 2026, with computational checks in check_low_k8.py; no outside review. For k=11 it excludes, for minimum counterexamples, the all-low K8 components treated in CLM-0044.

## CLM-0153 — COMPUTED_EXACT

Each of the eight open route H candidates has beta(G) at most 10 (0665), 21 (0890), 35 (0901), 9 (1455), 13 (1456), 10 (1457), 20 (1458) and 34 (1459), and 0890's tight 28-vertex subgraph has beta at most 2: explicit partitions of each edge set into two planar layers and the listed unplaced edges.

validation/lower-bound/flip-annealing/splits and verify_splits.py (networkx planarity; checks exact edge coverage; negative tests run). Improves the 30-minute native partial splits in route-h/native-runs.json. Upper bounds on beta only: no candidate is split or refuted.

## CLM-0154 — HEURISTIC

Flip annealing over labelled pairs of sphere triangulations found no ten-chromatic biplanar graph and no M1 witness. Best values found: beta>=2 for all 102 structured ten-chromatic graphs tried and for 20 graphs K1 v H with H a nine-chromatic biplanar core; fewest 9-colour partitions of a biplanar graph 2,3,5,6,7,21,63,189,504,1920 for n=9..18 (n=13: K5 v complement of the Wagner graph, then padding by degree-6 vertices); with a K7 cap at eight colours no nine-chromatic graph was found for n<=18, so the hard control (chi=9 with chi_f<=8) was not passed (it was passed on 22 December, CLM-0158). On 22 December, runs keeping two vertices universal reached 720 (n=17) and 2,676 (n=18) at nine colours. Their positive control at eight colours on 16 vertices did not reach 0.

validation/lower-bound/flip-annealing/README.md; sources in its src/. Best-found values, not optima; calibration cases listed there.

## CLM-0155 — PROGRAMME_PROVED

Let G be a biplanar graph with 6n-12 edges and S a vertex set with G-S disconnected. In every split of G each layer has a cycle with all its vertices in S, so G[S] contains two edge-disjoint cycles and |S|>=5. Hence every biplanar graph with 6n-12 edges is 5-connected.

Hand proof in validation/lower-bound/route-h/README.md and in the docstring of check_separator (tools/earth_moon_certificate.py); rechecked step by step in a second session on 22 Dec 2026, no outside review. review_clm0155.py checks it for every vertex set of every triangulation on 4 to 11 vertices, and checks the solver rule's clauses against their meaning. It is the tight case of the per-page satellite inequality (lower-bound/SATELLITE_CAPACITY.md), which that note credits to lunar_structure; no priority is claimed. Control: 104,239 random separators in random triangulations all contain a cycle.

## CLM-0156 — COMPUTED_EXACT

The route H candidate 0890-91-522 is not biplanar: 28 of its vertices induce 156=6*28-12 edges, and {2,3,6,7} separates them with only five edges inside, against CLM-0155. CLM-0159 and CLM-0160 exclude the other seven.

validation/lower-bound/route-h/evidence/0890-tight-separator (17-clause formula, DRAT proof verified by drat-trim, replayed by earth_moon_solver.py verify) and the solver-free brute-force check in route-h/tight_separators.py. Rests on the hand proof of CLM-0155. The solver-verdict ledger still lists 0890 as UNKNOWN because it is rebuilt from the owner's queue.

## CLM-0157 — PROGRAMME_PROVED

For 8<=k<=11 let G be a minimum-order non-k-colourable biplanar graph. Then G has no K9-e whose nine vertices all have degree at most k+1. For k=11 and Delta=12, no two K8s share seven vertices, so the seven-overlap pairs of Agent 4's K8 classification do not occur.

Hand proof in upper-bound/delta-twelve/README.md, rechecked step by step in a second session on 22 Dec 2026, no outside review. In every colouring of G-R the seven core vertices of R=K9-e have one common palette. An outside neighbour s of the core can be identified with a core vertex that its two layer components do not reach. Such a vertex exists because K10 minus a triangle is not biplanar: Agent 4's triangulation enumeration, replayed, and the repository solver with a DRAT proof checked by drat-trim (check_delta12.py --solver). The identification gives a colouring in which s misses that vertex's palette. Minimum order only. CLM-0162 excludes the three-overlap pairs; lone K8s remain open.

## CLM-0158 — COMPUTED_EXACT

The graph validation/lower-bound/flip-annealing/hard-control/chi9-chif8-18-96.json is biplanar with 18 vertices, 96=6n-12 edges, omega=7, chi=9 and chi_f=8. Its 9-critical core is K2 v R with R 7-critical on 14 vertices and 55 edges, omega(R)=5, chi_f(R)=6; R is not a join. It was found from random starts by flip annealing with chi_f<=8 imposed (frac_anneal), so the hard control of CLM-0154 is passed. The 16-vertex core is smaller than every one of the 61 harvested seeds with chi_f<=8, the smallest of which have 20 vertices.

verify_hard_control.py in the same folder checks the two planar layers, a 9-colouring, a Glucose DRAT proof of no 8-colouring with drat-trim, rational fractional colouring and fractional clique of weight 8, and with --core the criticality and the join structure (plain SAT without proofs, floating-point LP for chi_f(R)). An eight-colour control result, not lower-bound evidence. A second graph with the same numbers, chi9-chif8-18-96b.json, passes the same checks; its 9-critical core is K1 v R on 17 vertices with 90=6n-12 edges, R 8-critical with omega(R)=6 and chi_f(R)=7. Such finds are rare: 1 of 400 restarts with the chi_f test and 0 of 200 without it (heuristic rates).

## CLM-0159 — COMPUTED_EXACT

No biplanar graph contains three copies of K4 v K(2,2,2) that share one face of their octahedra and are otherwise disjoint; two such copies do have a split. The route H candidates 0665-47-268, 1455-55-305, 1456-52-299, 1457-55-312, 1458-95-538 and 1459-103-591 are not biplanar, each already on an induced subgraph with 24 to 43 vertices.

validation/lower-bound/route-h/README.md#hub-triangles and evidence/hub-triangles. Thirteen facts about one copy, twelve with DRAT proofs and one from K9; then one unsatisfiable formula per graph, all rebuilt by hubs.py check and verified by drat-trim. That every clause holds for every split is a hand proof by the same session, unreviewed. The three-copy statement also has a short hand proof from facts 5, 9 and 11. Controls: 267 planted biplanar graphs, none refuted and no clause violated; every condition of every fact is needed.

## CLM-0160 — COMPUTED_EXACT

K3 v C4 v C5 (12 vertices, 59 edges) is not biplanar. Vertices 0-11 of the route H candidate 0901-94-545 induce it, so 0901 is not biplanar. With CLM-0156, CLM-0159 and the edge count of 1412, none of the nine K8-free route H candidates is biplanar.

validation/lower-bound/route-h/centre_0901.cpp and centre_0901.py. One layer would be one of the 7595 triangulations on 12 vertices, and the other its complement without a five-cycle and two edges. The first program tests every choice that leaves minimum degree 2 (62,798,481 planarity tests); the second uses SAT with 1,078,167 Kuratowski cuts checked by networkx. No DRAT proof of the whole statement. Positive control: with one more edge dropped, splits are found.

## CLM-0161 — PROGRAMME_PROVED

Let Q be a K7 in a biplanar graph with planar layers L1, L2. Let X1, X2, X3 be disjoint vertex sets outside Q, each connected in L1, and Y1, Y2, Y3 disjoint sets outside Q, each connected in L2. Then for some j some vertex of Q has neither an L1-neighbour in Xj nor an L2-neighbour in Yj.

Contraction would give a biplanar K10 minus a triangle, which is excluded by enumeration and by a DRAT proof (CLM-0157). Statement, proof and checker in validation/lower-bound/route-h/k7_branch.py; unreviewed. As a solver cut it excluded no planted split (15,900 cuts) and decided none of the seven route H candidates it was tried on.

## CLM-0162 — PROGRAMME_PROVED

Let G be a minimum-order non-11-colourable biplanar graph with maximum degree 12. Then no two K8s of G share three vertices. With CLM-0157 and Agent 4's K8 classification, all K8s of G are pairwise disjoint.

Hand proof in upper-bound/delta-twelve/README.md#theorem-2, unreviewed. It builds on the palette rigidity in Agent 4's K8_OVERLAP_EXTERIOR_RIGIDITY.md. Each of the 200 ways to merge two disjoint A-B pairs must be blocked by an outside component in some layer. Blocking costs Euler slack, and the 13-vertex pair has 13 units. The table of how many ways one component can block is computed by two programs that agree (check_pair.py table, pair_words.cpp). One configuration meets the bound, and a degree argument excludes it; check_pair.py last excludes it again by planarity tests. The Delta=12 case is not closed: lone K8s remain.

## CLM-0163 — PROGRAMME_PROVED (conditional on SRC-0075, an unrefereed preprint)

Suppose every graph with maximum degree at most 9 and no K9 is 8-colourable. Then for every j>=0 every biplanar graph with maximum degree at most 9+j is (8+j)-colourable. In particular a 12-chromatic biplanar graph has a vertex of degree at least 13, so the Delta=12 case, lone K8s included, does not occur.

The implication is elementary: delete maximal independent sets one at a time. The hypothesis is the main case of the preprint SRC-0075 of 20 Dec 2026. One reading found no gap and tests of its finite steps passed, which is not a review: see upper-bound/delta-twelve/BK_PREPRINT.md. Until the preprint is reviewed, treat Delta=12 as open. The bounds 9<=chi_2<=12 do not change either way.

## CLM-0164 — COMPUTED_EXACT

If K8 is split into two planar layers, no face of either layer has seven of its vertices. So in a biplanar graph, a component of one layer minus a K8 is adjacent in that layer to at most six vertices of the K8. The merge rules of the Delta=12 note do not settle every lone K8: a biplanar graph with 60 vertices and maximum degree 12 has a K8 with all degrees 12 where, in the given split, no two identifications are possible at any one vertex of the K8.

upper-bound/delta-twelve/README.md#the-smallest-configuration-the-rules-cannot-handle, lone-k8-example.json and check_lone_k8.py. The first statement is checked by 330 triangulated heptagons and again on all 1104 splits of K8. The example's 7520 pairs are tested by planarity. It is 8-colourable, so it limits the method only and says nothing about whether lone K8s occur.

## CLM-0165 — PROGRAMME_PROVED

Every biplanar graph on at most 18 vertices is 9-colourable. So a 10-chromatic biplanar graph has at least 19 vertices. This replaces the 17 of CLM-0024 and settles the windows of CLM-0142 on at most 18 vertices for biplanar joins.

Hand proof in validation/lower-bound/m1-below-19/CLOSED_WINDOWS.md, unreviewed. Conditional on the Gallai join theorem (SRC-0027) and the Kostochka-Yancey bound (SRC-0011), both used as stated, and on CLM-0022. An edge count around an independent triple of the core F leaves two shapes, and both are coloured by hand and by finite checks (close_windows.py). With independence number 2, four graphs on 17 vertices are left. K1 v F is not biplanar for each of them, by the repository solver with drat-trim-checked proofs. The bounds 9<=chi_2<=12 do not change. CLM-0167 covers graphs that are one edge from biplanar. Unrefereed sources claim 9-colourability up to 18 (SRC-0062) and up to 20 vertices (SRC-0047); they are not used here.

## CLM-0166 — COMPUTED_EXACT

The file validation/lower-bound/flip-annealing/hard-control/two-apex-16.json holds 17 pairwise nonisomorphic biplanar graphs K2 v R on 16 vertices with omega=7, chi=9 and chi_f=8, none of them the core of CLM-0158. Sixteen have 84=6n-12 edges and one has 83. They were found from random starts by a flip search restricted to K2 v R (apex_anneal), which reached such a graph in 62 of 80 restarts of 20 s, so two-apex search passes its positive control at eight colours.

verify_apex.py in the same folder checks the two planar layers, the join, a 9-colouring, a Glucose DRAT proof of no 8-colouring with drat-trim, rational certificates for chi_f, and nonisomorphism. An eight-colour control result, not lower-bound evidence. The same engine at ten colours, with one edge allowed outside both layers, found no ten-chromatic graph on 17 or 18 vertices; that part is heuristic.

## CLM-0167 — PROGRAMME_PROVED

If a graph on at most 18 vertices needs ten colours, at least two edges must be deleted to make it biplanar. So milestone M1 of lower-bound/PROOF_MAP.md, a 10-chromatic graph with beta<=1, needs at least 19 vertices, and so does a biplanar graph with a 9-forced pair. This contains CLM-0165 and closes the windows of CLM-0142 on at most 18 vertices with one more edge allowed.

Hand proof with large computer-checked steps in validation/lower-bound/m1-below-19/ONE_MISSING_EDGE.md, unreviewed. Conditional on Gallai's join and low-vertex theorems (SRC-0027) and the Kostochka-Yancey bound (SRC-0011), all used as stated, on CLM-0022 and on the lists and refutations of CLM-0168. Edge counts leave joins K_a v F with F k-critical, k=10-a. If F has no K_(k-1), hand arguments leave only independence number 2. The other F come from an exhaustive search. If K_a v F has a K9, the missing edge lies in every K9. The bounds 9<=chi_2<=12 do not change.

## CLM-0168 — COMPUTED_EXACT

Let F be k-critical on h vertices with a K_(k-1) and no vertex adjacent to all others. For (k,h) = (6,11), (7,13), (7,14), (7,15), (8,15), (8,16), (9,17) and at most 29, 43, 46, 49, 60, 64, 80 edges there are exactly 2, 5, 3, 0, 67, 10, 256 such graphs. With C5 and the 32 graphs of independence number 2 without K_(k-1) they leave 2343 one-edge deletions of 10-critical joins on at most 18 vertices, up to isomorphism. None of the 2343 graphs is biplanar.

validation/lower-bound/m1-below-19. attach.cpp and geng list the graphs (exhaustive, no proof log). search_tests.py tests the search against published counts of critical graphs (SRC-0076), without its pruning rules, and against random walks. one_missing_edge.py checks criticality and matches every deletion with a verdict in one-missing-edge/verdicts.jsonl: repository solver, one DRAT refutation each, verified by drat-trim. The hashes are stored, the proofs are not.

## CLM-0169 — COMPUTED_EXACT

K1 v C5[K3], Catlin's graph with one more vertex joined to everything (16 vertices, 75 edges, 9-chromatic by CLM-0033), is not biplanar. Deleting any one of its edges makes it biplanar.

upper-bound/high-degree/catlin-cone. There are 68 cases, by which edges at the apex are in the first layer. In each case a SAT solver refutes clauses that check_catlin_cone.py builds itself, together with stored cuts that it checks from their definitions (contractions to K9 and nonplanar subgraphs). No DRAT proofs are stored. The checker has confirmed all 68 cases (24 December 2026, about 10 hours of processor time). It also holds the three splits with one edge deleted, and its clauses allow real splits of the graph with a few edges deleted. Not independently reviewed. The bounds 9<=chi_2<=12 do not change.

## CLM-0170 — PROGRAMME_PROVED

Let G be a biplanar graph that is not 11-colourable, with as few vertices as possible. Suppose at most six of its vertices have degree at least 13, and no five of these are mutually adjacent. Then G has an induced 8-critical subgraph F with maximum degree 8 that is not regular, and all vertices of F have degree at most 12 in G. This covers every G with exactly four vertices of degree at least 13. No such F is known; Conjecture 4.5 of SRC-0078 says that there is none. F has at least 17 vertices.

Theorem 4 and its addition in upper-bound/high-degree/FOUR_HIGH_VERTICES.md. Unreviewed, not using SRC-0075. For at most five vertices of degree at least 13 the proof is by hand. It rests on the partition theorem of Borodin, Kostochka and Toft (SRC-0077), sections 2 to 4 of the K8 overlap note, the linking lemma of rStation paper 13, and Gallai's join theorem (SRC-0027). check_partition.py tests its main lemma on random small graphs. For six it also rests on CLM-0172 and the search of CLM-0168. The number 17 rests on the search of CLM-0168. CLM-0180 has a version for up to nine. The bounds 9<=chi_2<=12 do not change.

## CLM-0171 — PROGRAMME_PROVED (conditional on SRC-0075, an unrefereed preprint)

Suppose every graph with maximum degree at most 9 and no K9 is 8-colourable. If a 12-chromatic biplanar graph has exactly four vertices of degree at least 13, they are mutually adjacent and one of them has degree at least 16. If it has exactly five, one of them has degree at least 15.

Propositions 1 to 3 of upper-bound/high-degree/FOUR_HIGH_VERTICES.md, unreviewed. The proofs are by hand, except that raising 15 to 16 for four vertices is a computer search (check_small_degrees.py). The method removes three independent sets and then uses the hypothesis. For four vertices it cannot give a full answer: on a biplanar graph with 30 vertices and largest degree 19 no choice of the three sets works (check_limits.py). The bounds 9<=chi_2<=12 do not change either way.

## CLM-0172 — PROGRAMME_PROVED

Let G be a biplanar graph that is not 11-colourable, with as few vertices as possible. Then G has no induced C5[K3], Catlin's graph, in which all 15 vertices have degree at most 12 in G. There is no condition on the number of vertices of larger degree.

Proposition 5 of upper-bound/high-degree/FOUR_HIGH_VERTICES.md, unreviewed, not using SRC-0075. It rests on CLM-0169, on the identification step of SRC-0074, and on a list-colouring property of C5[K3] that follows from the theorem of Alon and Tarsi with a finite check (check_catlin.py). C5[K3] is the only 8-critical graph with maximum degree 8 that is known. The bounds 9<=chi_2<=12 do not change.

## CLM-0173 — PROGRAMME_PROVED

Let G be as in CLM-0172 with at most four vertices of degree at least 13. Then G has two different induced 8-critical subgraphs with maximum degree 8 that share at least four vertices, and all their vertices have degree at most 12 in G. Neither is C5[K3]. Also, every vertex of degree 11 lies in a K8 or in an irregular 8-critical graph of this kind.

Theorems 6 and 7 of the same note, unreviewed, not using SRC-0075. Theorem 6 rests on CLM-0172, the search of CLM-0168, Haxell's theorem on independent transversals (SRC-0079) and the Kostochka-Yancey bound (SRC-0011). The bounds 9<=chi_2<=12 do not change.

## CLM-0174 — PROGRAMME_PROVED

Let G be as in CLM-0172. Then G does not contain four disjoint K4s A, Q1, Q2, B, each joined completely to the next, in which the vertices of Q1 and Q2 have degree at most 12 in G. This graph itself is biplanar.

Theorem 10 of the same note; proof in upper-bound/high-degree/k4-chain, unreviewed, not using SRC-0075. A hand argument leaves three cases. In each case a SAT solver refutes clauses that check_chain.py builds itself, with stored cuts that it checks from their definitions. The cuts are nonplanar graphs and contractions that give a smaller biplanar graph. CaDiCaL refuted the same three formulas with proofs that drat-trim verified; the proofs are not stored. Real splits of the graph pass all other clauses. The bounds 9<=chi_2<=12 do not change.

## CLM-0175 — PROGRAMME_PROVED

Let L be an independent set of l>=1 vertices in a biplanar graph, and take any disjoint K8s that avoid L. Some independent set contains L and meets all of these K8s except at most 2(l-1). For every l there is a biplanar graph in which exactly 2(l-1) K8s must be missed.

Theorem 12 of the same note, a hand proof, unreviewed. For l=1 it is the theorem of rStation paper 98 for disjoint K8s, and the method is the linking lemma of rStation paper 13. We found no earlier statement for l>=2; the search was short. check_hitting.py builds the extremal graphs and tests the theorem and its proof on random graphs.

## CLM-0176 — PROGRAMME_PROVED

Let G be as in CLM-0172, and suppose that its vertices of degree at least 13 induce a 4-colourable graph H. Call an 8-critical graph unknown if its maximum degree is 8 and it is not C5[K3]. Then G has an unknown induced 8-critical subgraph on vertices of degree at most 12, or for every 4-colouring of H there is a K8 of such vertices with at least 23 edges to H. The first holds if H has at most seven vertices, if H-w is 3-colourable for some w, if H has h vertices and at least 6h-23 edges, or if H is two disjoint K4s with at most one edge between them. For eight vertices the K8 has a neighbour of every colour at each vertex, for every 4-colouring.

Theorems 4, 11 and 13 of the same note, unreviewed, not using SRC-0075. They rest on CLM-0172 and Haxell's theorem (SRC-0079). The case of two disjoint K4s also rests on CLM-0174 and on ten graphs with 24 vertices and 131 or 132 edges that are not biplanar, by an exact search without a proof log (check_two_k4.py). For G with as many edges as possible, CLM-0179 excludes the K8. The bounds 9<=chi_2<=12 do not change.

## CLM-0177 — PROGRAMME_PROVED (conditional on an open question)

If every biplanar graph with at most one vertex of degree at least 10 is 8-colourable, then in every 12-chromatic biplanar graph the vertices of degree at least 13 are not 3-colourable among themselves after deleting any one of them. A counterexample to the assumption has at least 18 vertices and contains an unknown 8-critical graph in the sense of CLM-0176.

Proposition 15 of upper-bound/high-degree/FOUR_HIGH_VERTICES.md, unreviewed. Until 25 December 2026 this claim also had a version for several pairwise nonadjacent vertices of degree at least 10. Its assumption is false (CLM-0178). The bounds 9<=chi_2<=12 do not change.

## CLM-0178 — PROGRAMME_PROVED (computer-checked)

There is a biplanar graph with 23 vertices and 106 edges that needs nine colours and has only two vertices of degree at least 10, which are not adjacent. Every such graph has at least 17 vertices.

Proposition 14 of the same note, unreviewed. It is K2 v C5[3,2,3,3,2] with two edges replaced through a K8 that passes on a colour. check_limits.py checks the two layers and the steps of the proof.

## CLM-0179 — PROGRAMME_PROVED (computer-assisted)

Let G be a biplanar graph that is not 11-colourable, with as few vertices as possible and, among these, as many edges as possible. Then every K8 in G has a vertex of degree at least 13.

> **Draft.** The computation behind Theorem 16 is still running. Until it is complete, everything here about K₈s of low vertices, and what follows from it for 4-colourable high vertices, is only a conjecture.

Theorem 16 in upper-bound/high-degree/no-low-k8, unreviewed, not using SRC-0075. Deleting the K8 and drawing new edges among its outside neighbours, in both layers, gives a smaller biplanar graph whose 11-colourings extend to the K8. The facts about the layers and the rules for new edges are proved by hand. search_k8.cpp finds enough reductions for each of the 27,560 ways to draw K8 in two layers. check_k8.cpp checks every reduction by the rules, builds the clauses itself and checks every step of the refutations by CaDiCaL. The reductions are not stored; run_k8.py makes and checks them again. The list of drawings was made by two scripts. The method, for nine colours, is in the papers of SRC-0080. The bounds 9<=chi_2<=12 do not change.

## CLM-0180 — PROGRAMME_PROVED (computer-assisted)

Let G be as in CLM-0179, and suppose that its vertices of degree at least 13 induce a 4-colourable graph H. Then G has an unknown induced 8-critical subgraph, in the sense of CLM-0176, on vertices of degree at most 12. If H has at most nine vertices, G has one that is not regular. If H has at most eight vertices, G has two different unknown ones that share at least three vertices. In general, for every 4-colouring of H, G has one that is not regular or an 8-regular one in which every vertex except at most one has a neighbour in each colour class of H. If H has at most four vertices, every vertex of degree 11 has degree 7 in one that is not regular.

Corollary and Theorem 17 in upper-bound/high-degree/FOUR_HIGH_VERTICES.md, hand proofs from CLM-0179, unreviewed. They also rest on CLM-0172, the search of CLM-0168, SRC-0079 and SRC-0011. So Conjecture 4.5 of SRC-0078 would imply that H is not 4-colourable or has at least ten vertices. The bounds 9<=chi_2<=12 do not change.

## CLM-0181 — PROGRAMME_PROVED (computer-assisted)

Let G be as in CLM-0179, and suppose that its vertices of degree at least 13 induce a graph H on five or six vertices that contains a K5. Let w be a vertex of this K5 such that H-w is 4-colourable; there is one unless H is a K6. Then G has two different induced 8-critical subgraphs F1 and F2 that contain no vertex of H except perhaps w and have at least three common vertices, one of them different from w. All vertices other than w have degree 7 or 8 in F1 and in F2, and at least one has degree 8 in F1.

Theorem 18 in upper-bound/high-degree/FOUR_HIGH_VERTICES.md, a hand proof from CLM-0179, unreviewed. It also rests on SRC-0011 and SRC-0079. The idea of combining a lemma of Hajnal with Haxell's theorem is in SRC-0081. check_five.py tests its combinatorial steps on random graphs. F1 may be a known graph if it contains w. The bounds 9<=chi_2<=12 do not change.

## CLM-0182 — PROGRAMME_PROVED (computer-assisted)

Let G be as in CLM-0179, and suppose that its vertices of degree at least 13 induce a 4-colourable graph. Split the vertices of G into a 4-colourable set Y that contains all vertices of degree at least 13, a 3-colourable set, a 4-colourable set and leftover vertices, with as few leftover vertices as possible, then as few edges inside the three sets as possible, and then as few edges between vertices of degree at least 13 and the rest of Y as possible. One of these splits has a leftover vertex u of degree 12 that has a neighbour of degree at least 13 and exactly four neighbours in Y. In the component T of u in the graph on u and the vertices of degree at most 12 in Y, every vertex has exactly four neighbours in Y and u together, and at least four edges join T to vertices of degree at least 13.

Proposition 19 in upper-bound/high-degree/FOUR_HIGH_VERTICES.md, a hand proof from CLM-0179 and the lemmas in Section 2 of SRC-0083, unreviewed. It says where the exchanges of SRC-0083 stop, not how many such places there are. The bounds 9<=chi_2<=12 do not change.

## CLM-0183 — PROGRAMME_PROVED

Let G be a biplanar graph that is not 11-colourable, with as few vertices as possible, and suppose that its vertices of degree at least 13 induce a 4-colourable graph H. Choose four disjoint independent sets that contain all vertices of H, such that the rest R has as few edges as possible and then as few vertices as possible. Let Y be their union. Then every vertex of R has at most eight neighbours in R. Let v be one with exactly eight, and let T be its component in the graph on v and the vertices of Y outside H. Every vertex of T has degree 12, has exactly four neighbours in Y and v together, and can take the place of v in R. T is a K5, or at least four edges join T to H. If G also has as many edges as possible, H is a K4 and G[R] is 8-critical, then R has at most 44 vertices.

Lemma 20 in upper-bound/high-degree/FOUR_HIGH_VERTICES.md, a hand proof, unreviewed. The last sentence also rests on CLM-0179 and SRC-0011. check_few_edges.py tests the lemma on random graphs with smaller numbers. It does not exclude any H. The bounds 9<=chi_2<=12 do not change.
