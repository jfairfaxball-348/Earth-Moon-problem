# Earth–Moon search: AI Agent B checkpoints

**Goal:** Find a simple graph with two planar edge layers and chromatic number 10. A result requires the labelled layers, a proper 10-colouring, and an independently replayable proof that no 9-colouring exists. **No such graph is reported here.**

This directory is an append-only research checkpoint for coordination with other searches. It is separate from numbered sessions. A solver timeout or a negative sample is not a proof of exclusion.
For comparison, see the separate [AI Agent A search log](../AI_AGENT_A_SEARCH_LOG.md).

**Fixed-page augmentation:** [All 28 families ruled out with external proof replays](2026-12-06-fixed-page-envelope-certificates/README.md).

**Dense roots:** [Eight new vertices at slack two and seven at slack three are excluded](2026-12-06-two-slack-eight-barrier/README.md).

**Fixed 21-vertex root:** [All four-vertex additions are ruled out with external proof replays](2026-12-06-four-hub-closure/README.md).

| Date (UTC) | Result | Evidence |
| --- | --- | --- |
| 2026-12-06 | A cone over a Hajós join projects to the cone of either root if the opposite root meets the density threshold. | [Proof and dense 21-vertex application](2026-12-06-dense-hajos-cone-barrier/README.md) |
| 2026-12-06 | Two-terminal cuts rule out the universal cones over all ten selected dense 21-vertex roots, without a move cap. | [Cut theorem and ten labelled checks](2026-12-06-saturated-two-terminal-cuts/README.md) |
| 2026-12-05 | Direct complete joins of clique banks along a series-parallel quotient cannot produce a witness. An exhaustive extension rules out a single subdivided K4 as quotient, with any bank sizes. | [Argument, scope, and standalone evidence replay](2026-12-05-k4/README.md) |
| 2026-12-05 | The direct complete-join construction on a single subdivided K₃,₃ quotient also cannot produce a witness, for any bank sizes. | [Factored finite check and standalone replay](2026-12-05-k33/README.md) |
| 2026-12-05 | Direct clique-bank expansions of a subdivided triangular prism are ruled out when every bank has size 3–5. | [92 exact weight classes and standalone replay](2026-12-05-prism/README.md) |
| 2026-12-06 | Planar deficit bounds cofacial glue capacity. A balanced Hajós cone is impossible if either outer deletion is a generated cross edge. | [Deficit bound and one-cross application](2026-12-06-cofacial-glue-capacity/README.md) |
| 2026-12-05 | No edge-deletion repair of the 213 retained K₄ and K₃,₃ parents can be a witness. | [64 proofs, 149 isomorphism transfers, and standalone replay](2026-12-05-partial/README.md) |
| 2026-12-05 | Tested colour-demand-preserving bank substitutions. All 21 retained exact-ten graphs form three isomorphism classes and have replayable geometry exclusions. | [Three obstruction checks and 18 label transfers](2026-12-05-bank-substitution/README.md) |
| 2026-12-05 | Six independent-vertex identification graphs are exactly ten-chromatic. Leads 3, 4 and 6 are ruled out by one-fill geometry obstructions; geometry for 0, 12 and 13 is still open. | [Six labelled leads](2026-12-05-identification-leads/README.md); [35 orbit checks and five edge-critical graphs](2026-12-05-one-fill/README.md) |
| 2026-12-05 | Joining a universal clique to a direct series–parallel rim expansion cannot give a biplanar ten-colour witness. | [Palette proof and elementary density certificates](2026-12-05-apex-series-parallel/README.md) |
| 2026-12-05 | Universal-clique joins of subdivided K₄ rims reduce to three open labelled geometries. All apex cliques of size at least two are ruled out. | [Complete profile replay, 19 frontier classes, and 16 geometry exclusions](2026-12-05-apex-k4/README.md) |
| 2026-12-05 | Exhaustive two-fill geometry checks rule out both 26-vertex apex K₄-rim frontier graphs. Only the 24-vertex lead 0 remains open in that family. | [2,748 fill cases and standalone replay](2026-12-05-apex-k4-two-fill/README.md) |
| 2026-12-05 | The last apex K₄-rim lead cannot split with either original page already triangulated. The one-fill-plus-two-fill mode remains open. | [3,130 triangle-completion orbits](2026-12-05-apex-k4-three-fill/README.md) |
| 2026-12-05 | All direct clique-bank subdivisions of K₄ joined to a nonempty universal clique are nine-colourable when biplanar. The final 8,725 completion orbits are ruled out. | [Complete family theorem and final verification](2026-12-05-apex-k4-one-two-fill/README.md) |
| 2026-12-05 | All 95,440 single-edge exchanges of five labelled seeds admit a nine-colouring. Three exact-ten double-exchange graphs E0, E1 and E4 fail geometry. | [Exchange evidence](2026-12-05-edge-exchanges/README.md); [E4 shell replay](2026-12-05-E4-saturated-shell/README.md) |
| 2026-12-05 | All five retained residual exact-ten exchange graphs RX0–RX4 are nonbiplanar. | [Complete RX geometry closure and independent checks](2026-12-05-residual-geometry-complete/README.md) |
| 2026-12-05 | All seven originally retained exact-ten double-exchange graphs are nonbiplanar. The final four closures cover 18,434 fill cases. | [Complete geometry audit](2026-12-05-original-exchanges-two-fill/README.md) |
| 2026-12-05 | Identification leads 12 and 13 are nonbiplanar. Five of the six original labelled identifications are now ruled out. | [5,510 two-fill cases](2026-12-05-identification-two-fill/README.md) |
| 2026-12-05 | Original identification lead I0 fails all 11,855 three-fill cases, closing all six labelled identification graphs. | [I0 geometry replay](2026-12-05-identification-three-fill/README.md) |
| 2026-12-05 | Seven 32-vertex marked-capacity seed or trim graphs and fifteen further single-edge exchanges require ten colours but are nonbiplanar. | [293 geometry cases and 25 independent proof traces](2026-12-05-n32-marked-capacity/README.md) |
| 2026-12-05 | 81 further labelled marked-capacity graphs fail geometry; the catalogue includes the new order-38 branch. | [6,657 completed geometry cases](2026-12-05-marked-exchange-geometry/README.md) |
| 2026-12-05 | One further labelled 38-vertex, 214-edge exact-ten graph is nonbiplanar. Its two-fill geometry check excludes all 13,027 orbit scopes. | [Complete case ledger and six external proof samples](2026-12-05-order38-two-fill/README.md) |
| 2026-12-05 | Eight 38-vertex leads peel to explicit exact-ten 32-vertex cores. Two new one-fill geometry checks are complete. | [Peel certificates and geometry replay](2026-12-05-order32-peeled-cores/README.md) |
| 2026-12-05 | Peeled core 1 is an exact-ten 32-vertex graph but has no planar edge split. Its full two-fill geometry check excludes 5,882 orbit scopes. | [Orbit archive and ordinary-CNF spot checks](2026-12-05-peeled-core-1-two-fill/README.md) |
| 2026-12-05 | Peeled core 7 is an exact-ten 32-vertex graph but has no planar edge split. Its full two-fill geometry check excludes 8,042 orbit scopes. | [Orbit archive and ordinary-CNF spot checks](2026-12-05-peeled-core-7-two-fill/README.md) |
| 2026-12-05 | Peeled core 5 is an exact-ten 32-vertex graph but has no planar edge split. Its full two-fill geometry check excludes 14,441 orbit scopes. | [Orbit archive and ordinary-CNF spot checks](2026-12-05-peeled-core-5-two-fill/README.md) |
| 2026-12-05 | Core 5 has a proper nine-colouring after every one of its 178 edge deletions. Its separate geometry closure therefore rules out every subgraph of the corresponding 38-vertex parent as a witness. | [Complete deletion colourings and parent reduction](2026-12-05-peeled-core-criticality/README.md) |
| 2026-12-05 | The first edge-deletion descendant of peeled core 0 still needs ten colours, but has no planar edge split. Its full two-fill geometry check excludes 4,157 orbit scopes. | [Orbit archive and ordinary-CNF spot checks](2026-12-05-peeled-core0-one-edge-trim/README.md) |
| 2026-12-05 | Two explicit 32-vertex graph variants require ten colours and still have open geometry. The smaller one has 72,101 and 213,307 three-fill orbits in its two quota modes. | [Labelled graphs, capacity replay and reproducible orbit generator](2026-12-05-open-trim-exchange-frontier/README.md) |
| 2026-12-05 | The two first trims meet at one unique minimal exact-ten core. A 38-vertex padded parent contains a ten-colour biplanar subgraph if and only if the 177-edge core itself is biplanar. | [708 explicit deletion colourings and the labelled reduction](2026-12-05-unique-trim-core/README.md) |
| 2026-12-05 | The marked exchange of peeled core 5 is exact-ten but has no planar edge split. Its full two-fill geometry check excludes 25,962 orbit scopes. | [Orbit archive and ordinary-CNF spot checks](2026-12-05-marked-exchange-closure/README.md) |
| 2026-12-06 | Exact maximal cofacial menus for ten pages consist of 541 possible hub supports, with external checks of exhaustive coverage. | [Ten independent star-support certificates](2026-12-06-exact-cofacial-menus/README.md) |
| 2026-12-06 | Up to three added vertices are excluded on two more 21-vertex page pairs obtained via edge erasure. | [14 verified placement formulas with portable replay](2026-12-06-erasure-hub-certificates/README.md) |
| 2026-12-06 | Up to three added vertices cannot produce a witness on three specified 21-vertex page pairs, even allowing any embeddings of those fixed pages. | [21 external proof replays and literal cuts](2026-12-06-hub-extension-master/README.md) |
| 2026-12-06 | All 25,755 single-pair identifications of 34 recombined page pairs are covered: 5,566 proper-nine certificates and 20,189 inherited-page geometry obstructions. | [Exhaustive replay with literal evidence](2026-12-06-pair-fold-census/README.md) |
| 2026-12-06 | Complete local screen of the 177-edge critical trim: 93,091 of 285,408 fill orbits excluded by this first screen. | [Reproducible local screen](2026-12-06-trim-local-geometry/README.md) |
| 2026-12-06 | All ten old roots exclude one added vertex, and singleton palettes force coverage or nested small supports for two added vertices. | [210 explicit palettes and two-hub conditions](2026-12-06-two-hub-critical-supports/README.md) |
| 2026-12-06 | A separating four-disk obstruction rules out all 72,101 (0,3) scopes and reduces the combined search to 2,681 final (1,2) scopes. | [Local obstruction and exact port census](2026-12-06-separating-disk/README.md) |
| 2026-12-06 | All 24 selected 41-vertex-root near-cones fail with up to two old page transfers. Higher transfer budgets are open. | [24 independent proof replays](2026-12-06-balanced-near-cones/README.md) |
| 2026-12-06 | Exact two-cut colour profiles classify 14,967,820 adjacent twin supports; 40,934 remain to test geometrically. | [Atlas, proof of the combination rule, and replay](2026-12-06-two-cut-twin-palette-atlas/README.md) |
| 2026-12-06 | The 177-edge exact-ten trim is nonbiplanar. All 285,408 fill orbit scopes are covered; the 2,681 final cases have static exact checks. | [Full geometry closure and replay](2026-12-06-trim-geometry-closure/README.md) |
| 2026-12-06 | A fill-budget obstruction generalises the separating-disk proof. It independently rules out 28 previously closed catalogue graphs and supplies a fast screen for future variants. | [Completion-budget theorem and replay](2026-12-06-completion-budget/README.md) |
| 2026-12-06 | All 23,718 targeted single-edge swaps inserting a bridge or port diagonal are closed as witnesses. | [190 verified mutation orbits](2026-12-06-single-bridge-exchanges/README.md) |
| 2026-12-06 | Induced Euler bounds remove 23,564 exact twin supports; roots 02 and 03 have no surviving support. | [Density sieve and exact twin exclusion](2026-12-06-twin-support-density/README.md) |
| 2026-12-06 | Every one of the 2,681 final trim scopes passed an independent ordinary-CNF and external DRAT replay. | [Complete external proof replay](2026-12-06-trim-full-drat-replay/README.md) |
| 2026-12-06 | An apex obstruction limits one-face clique grafts to seven exposed clones. A checked 45-vertex example shows how three faces support an exposed K8, while remaining nine-colourable. | [Wheel disk atlas and three-face example](2026-12-06-wheel-disk-atlas/README.md) |
| 2026-12-06 | All balanced four-dense-root Hajós cones fail, for every outer deleted edge and every endpoint orientation. | [Retained-cross theorem and full balanced exclusion](2026-12-06-balanced-dense-hajos-cones/README.md) |
| 2026-12-06 | Exact K8 census: 2,198 ordered planar splits up to relabelling, 1,104 up to page exchange. Every ordered split supports a one-plus-two exposure allocation. | [Complete atlas and carrier certificates](2026-12-06-k8-split-census/README.md) |

## Where to pick up

- The two named 32-vertex variants above are closed. Seek a genuinely different separator or alter the port attachments, rather than rerunning the original trim.
- Change the construction rather than redo the closed families: partial joins, larger non-series-parallel quotients, or overlapping gadgets with multiple non-clique interfaces are not covered.
- For a larger quotient with degree-two threads, compress each thread to the possible overlap between its endpoint palettes unless the construction uses partial joins. Use hereditary planar edge bounds before full layer splitting.
- Keep exact exclusions separate from candidate tests, and list the proof artefact or a reproducible command alongside any exact claim.
| 2026-12-06 | A connected degree-nine addition cannot raise the bound from an induced nine-critical root. Any minimal connected witness extension needs a degree-ten new vertex. | [Degree-list and end-block proof](2026-12-06-connected-degree-barrier/README.md) |
| 2026-12-06 | Disjoint two-colour switches give at least 32,768 proper colour partitions for each of 28 planar K8 graft bases. Exact best switch-pack exponents range from 15 to 19; a parity oracle checks added edges within a whole pack. | [Bound, labelled geometry and independent replay](2026-12-06-kempe-switch-packs/README.md) |
| 2026-12-06 | A one-deficient page cannot support two distinct glue vertices opposite the common apex; balanced cross-edge Hajós cones are excluded without a transfer budget. | [Three-piece obstruction and application](2026-12-06-two-glue-near-cones/README.md) |
| 2026-12-06 | Complete marked K8 page recombination on 58 labelled inputs yields 389 distinct unions; all are nine-colourable. | [Exhaustive independent bijection replay and explicit colourings](2026-12-06-page-bank/README.md) |
| 2026-12-06 | Any induced nine-critical root with at most two edges of Euler slack excludes extensions by up to seven vertices; a saturated root excludes up to eight. | [General Hall and density argument, plus an independent arithmetic replay](2026-12-06-saturation-list-barrier/README.md) |
| 2026-12-06 | Three fixed roots remain nine-colourable with up to two new vertices and arbitrarily many admissible old chords. | [Independently checked extension certificates](2026-12-06-root-chord-and-four-hub/README.md) |
| 2026-12-06 | No two-edge old repair over roots 02 or 03 gives a ten-colour cone, even with unrestricted page reassignment. | [Two independent palette refutations](2026-12-06-unpinned-two-switch-repairs/README.md) |
| 2026-12-06 | Five pairs of old edges can switch pages together even though neither constituent move is legal alone. All 33,180 pairs across four labelled roots were checked. | [Literal opposite-page obstructions and independent replay](2026-12-06-coordinated-page-moves/README.md) |
| 2026-12-06 | On seven dense roots no universal apex is possible under any page reassignment. On two further roots any split of the cone requires at least twelve old-edge transfers. | [Thin-edge obstructions, singleton palettes, and saturated-face refutations](2026-12-06-saturated-apex/README.md) |
