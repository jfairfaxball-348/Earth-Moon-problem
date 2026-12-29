# Order20 strict-range progress after disjoint K7 theorem

29 December 2026, 01:48 UTC. **Partial search only.** [TWO_K7_ORDER20.md](TWO_K7_ORDER20.md) now shows exactly one K7 in the target F20 e76 profile; [K7_AT_MOST_ONE_LOW.md](K7_AT_MOST_ONE_LOW.md) analytically excludes q≤35, so the only case is q=36 or 37, Csum=13 or 14. The earlier whole low-range primary pruning produced zero output; its full audit replay was stopped once the hand proof made it unnecessary.

Use [hall20prune_disjoint2.c](hall20prune_disjoint2.c), with d_Q≤10 and c_i≤5 following pairwise-disjoint K7s. In a partial Q with r≤13, upper weights W_i=min(5,d_Q0(i)+9−r). Any packing of existing disjoint cliques with total savings six and upper capacities at most six, **at most one part of capacity six**, implies Hall-safe seven-colouring for every valid completion, since all singleton parts cap at five. Patterns: six pairs; triangle+four pairs; two triangles+two pairs; three triangles; K4+three pairs. Same hereditary logic as previous runs.

Exactly residues **0 through 255 inclusive of modulus 1024**, with flags -q -d4 -D10 13 36:37 r/1024, completed with this hook. Total PRUNE calls at n=12 1,051,801,115 (1,051,437,160 matched); n=13 5,508,814 (5,508,671 matched). Only 143 final Q graphs emitted, stored in [order20_disjoint_prefix_Q.txt](order20_disjoint_prefix_Q.txt). Exact profile/attachment filter results:

    graphs=143 degree_profiles=5719 gallai_excluded=3442 hall_safe=2277
    unresolved_profiles=0 unresolved_graphs=0
    profiles=0 attachments=0 colored=0 K8_excluded=0 unresolved=0

The sorted 143-line Q output SHA-256 is 70add226c513d5b19a61a743e67d0cd9f22c22ce489aca695d159993da54cd8d. These 256/1024 generator residues were all excluded. **768 residues 256..1023 remain unrun for this exact hook.** Do not combine residue prefixes from older hooks; those used a different graph generation tree. Resume with the identical source and flags. On 9 logical cores, 256 residues took ~8–10 minutes concurrently with other tasks. For the next cycle, run remaining residues in batches or all at once, passing Q output through k7_capacity20.cpp and k7_attach20.cpp. This exact checker safely overenumerates c≤6, so no need to modify for correctness; any nonzero candidates should first require c≤5 and no second K7.

Build using nauty 2.8.9 same W1 settings as before:

    gcc -O4 -mpopcnt -march=native -DMAXN=WORDSIZE -DWORDSIZE=32 \
      -DPRUNE=hall20prune -DSUMMARY=hall20summary -o geng_hall20disjoint2 \
      geng.c hall20prune_disjoint2.c gtoolsW.o nautyW1.o nautilW1.o naugraphW1.o schreier.o naurng.o
    ./geng_hall20disjoint2 -q -d4 -D10 13 36:37 256/1024
    # then through 1023/1024, distinct outputs, aggregate and verify

New structural lemma also forbids any independent seven-set in Q. It could make generation much faster if incorporated into an alternate hook, but then start the full new residue range and compare rather than combining with this prefix.

This remains a partial exclusion of the one carrier-11 case, not an upper-bound proof.
