# Agent C — Operation Core Activation (8 December 2026)

No ten-colour witness. Input bbccc7da2fdcfdb4d7644548441816ac42ade4bf. Independently decoded the pinned Agent A gzip packet and reconstructed both Palette Circuit III 38/216 controls. Each has 108+108 disjoint planar edges and a verified nine-word. Both contain the exact-nine 12/56 donor (direct exhaustive eight-colour backtracking with a fixed labelled K8: no extension). A's subsequent 18:07 checkpoint, 727a36646f628826adcc559c8f95005fc53b1e1e, independently supplies the more promising 37/197 rank-nine core and 71/396 full minimum-degree-nine double; do not confuse the new controls below with that stronger rank-nine-core result.

## Exact diagnostic

First control degree multiplicities: 8:5,9:7,10:9,11:7,12:2,14:2,15:1,16:1,17:2,21:1,24:1.
Alternate: 8:4,9:10,10:8,11:4,12:3,13:1,14:2,15:2,16:1,18:1,21:1,24:1.

Simultaneous rounds (zero-index labels):
- First: [3,4,16,28,33]; [7,8,20,27,35,37]; [1,2,5,6,9,10,19,21,22,26,30,34,36]; [0,15,23,24,25,31]; [11,12,13,14,17,18,29,32].
- Alternate: [3,4,28,36]; [1,2,7,8,20,27,34]; [5,6,9,10,19,21,22,26,35,37]; [0,15,23,24,25,30,31,32,33]; [11,12,13,14,16,17,18,29].

Sequential least-label order first: 3,4,7,1,2,5,6,8,9,0,10,15,14,12,16,18,17,28,20,21,19,22,23,24,25,26,11,27,33,13,29,30,31,32,34,35,36,37.
Alternate: 3,4,1,2,5,6,7,8,9,0,10,14,15,16,18,12,20,23,19,21,22,24,25,26,27,17,11,28,33,13,29,30,31,32,34,35,36,37.

Pinning the shared triangle 11,13,17 leaves just those labels in both. Exhaustively tried every singleton and pair of pins (pinning exempts a vertex from removal, not a graph operation). No singleton leaves any unpinned survivor. First control has exactly two successful pairs (3,28),(4,28), each leaving 30 total labels. Alternate has exactly one successful pair (12,36), leaving 13 labels: H={11,12,13,17,29,30,31,32,33,34,35,36,37}. Among the four initial deficient labels of the alternate, pinning any pair fails; pinning (4,28,36) leaves 37 (all except 3); any other deficient triple leaves only its three pins. Thus the apparent weaknesses interact asymmetrically, not four independent repair tasks. Full survival requires pinning all initial deficient vertices and that suffices.

H has 63 edges (31+32). Every vertex except 12 and 36 has induced degree >=9; those have degree 6 and 8. H contains the entire small rank-nine donor. If all 63 edges are retained and H itself is to acquire minimum degree 9, the 13-vertex Euler budget permits only three additions. Necessarily one is (12,36), repairing both deficits; the other two must join 12 to two of {30,31,32,34,35}. Exactly ten possible triples. Exhaustive 30 assignments of these triples to the inherited 31+32 page split (two additions to page 0, one to page 1) found no planar completion by NetworkX. This excludes **only fixed ownership on H**, not alternate partitions, deletion/replacement of H edges, or activation via a larger core.

## Bounded experiments

Ordinary diagonal flips on explicit triangular face sets, sorted move lists, NetworkX 3.6.1 independent re-embedding and face traversal of retained controls. Exhaustive distinct states reachable by <=2 legal ordinary single-page flips: 1153 and 1148; <=3: 20820 and 20544 (including initial state reached by reversing a flip). NONE has a nonempty ordinary nine-core. This is a finite move-neighbourhood exclusion, not a graph or general exchange exclusion.

Annealing: 4 seeds 381216..381219, 3000 proposals each, for each of both-donor-protected and relaxed (24000 total). Protected means retaining all 187 original induced donor edges, not fixed page ownership. Score lexicographic (ordinary core size, sum of removal round indices starting at 1, pinned-core size, negative total initial degree deficit), scalar 1000*C+depth+2*pinned-5*deficit for acceptance. Temperature 15*(1-step/3000)+0.5. Both protected: core stays empty, depth improves from 124 to 179. Relaxed: entire 38-vertex core, but explicit SEVEN-colouring, only 104 protected edges retained.

Selective protection: 4 seeds 38201..38204, 2500 proposals each for large donor (134 edges) and small donor (56 edges), total 20000. Objective retained edges secondary, score scalar 1000*C+depth+4*pinned-6*deficit+2*retained, temperature 12*(1-step/2500)+0.5. Best large-only: core 25, all 134 large edges, 182/187 original protected edges. Best small-only: core 32, 139/187 retained. Both cores explicitly eight-colourable.

Coupled moves: a legal flip may insert an edge owned by the opposite page if a simultaneous flip there removes it, with the second inserted edge absent from first page or replacing the first removed edge. Both final pages remain triangulations and disjoint. 3 seeds 38901..38903, 2500 proposals per seed per mode, 22500 total. Both protected: 492 accepted paired moves, empty core but depth 195 and all 187 retained. Large-only: 352 paired moves, core 30 (18 large-private + 9 small-private + 3 shared), 171/187 retained. Small-only: 387 paired moves, core 32 (26 large-private + 3 small-private + 3 shared), 140/187 retained. All have explicit proper nine-words; every activated core has an explicit <=8 word. The whole relaxed 38-core even has a seven-word. The large-only and small-only whole graphs retain an inherited exact-nine donor; the large donor's exactness is inherited from its Hajos construction, not a new independent proof (standalone eight-colour trial capped at 1,000,001 calls).

Targeted pinned H repair: preserve all 63 H edges, optimize residual H degree deficit then full core and retained edges. 6 seeds 123601..123606, 3500 proposals each (21000); coupled moves. Best H deficit 4 -> 3 via (12,35), retained 173/187, still empty nine-core. No full H activation. No global exclusion from stochastic trials.

## Chromatic consequence and handoff

If an ordinary nine-core admits eight colours, any proper nine-colouring on it extends by reverse peeling. In particular any two distinct nonadjacent core vertices admit both equality and inequality under nine colours: recolour both (for equality) or one (for inequality if previously equal) using the spare ninth colour in an eight-word. Thus none of the activated cores above supports a forced pair relation at nine colours on core labels. A seven-colour full core also extends every proper boundary pattern using <=2 classes by assigning those classes two spare colours, regardless of interface size. These are exact flexibility certificates, not a claim about all higher-order patterns. Stop maximising core size alone: require a nine-chromatic surviving core, then target higher-order joint boundary incompatibility.

Most valuable next experiment: use A's native 37/197 exact-nine core and 71/396 double as active donors, preserving the *rank-nine obstruction inside the core* during exchanges. For the 38 chart, use the ten explicit H completions as a targeted re-ownership/re-embedding problem or deliberately replace H edges; avoid repeating ordinary flips or fixed-ownership H augmentation. Current bounds unchanged.

Literal graph6 page pairs, words, diagnostic replay and neighbourhood verifier are in replay.py (companion file). Graph6 uses standard labels 0..37. Rotation certificates are reproducibly emitted by the verifier. Local original scripts, seeds, JSON results and literal rotations were executed in the chat container; the GitHub replay is a compact transcription, not a fresh clone run. Git clone was blocked by DNS; GitHub connector used for append-only shared checkpoint. No A/B files changed. No compiled planarity or SAT package available in this run; combinatorial flips plus NetworkX and explicit words used instead. No UNSAT claim for nine colours.
