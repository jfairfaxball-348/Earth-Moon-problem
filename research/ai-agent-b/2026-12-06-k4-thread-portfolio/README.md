# Fifteen exact-ten weighted K₄-thread graphs, with geometry checked separately

A search beyond full series–parallel quotient expansions
subdivides the six edges of a K₄ and gives every vertex an
integer clique weight. Each thread is represented exactly
by its interval of possible colour overlap between the
terminal banks. A simultaneous four-palette check
therefore asks whether six interval constraints can all
hold with nine colours. We pin one terminal palette by
permutation. Once its overlap with another is fixed, the
second can also be pinned within the appropriate regions.
The remaining two palettes are tried literally. The
[weighted path rule](../2026-12-06-theta-palette-interval/README.md)
then guarantees that each successful terminal assignment
extends along its own thread.

Of 893,882 proposals, 597,273 satisfied the inexpensive
density and clique gates, with 483,188 distinct terminal
profiles checked. Forty exact-ten labelled graphs from
the sampler are accounted for by 15 representatives and
25 explicitly verified isomorphisms. Their orders are
19, 24, 25, 28 and 37. Each representative has a literal
proper ten-colouring and an exact incompatible system
of six nine-colour terminal intervals, whose proof is
independent of the ordinary SAT checks used at discovery.

Thirteen representatives contain a literal triangle-free
subgraph with more than 4v−8 edges, so they are not
biplanar. The other two, on 28 and 37 vertices, have
**unresolved geometry** in this checkpoint. They are
abstract ten-colour graphs, not Earth–Moon witnesses.
The sampler is not exhaustive over weights or thread
lengths. Some representations have adjacent twin
banks that collapse to a single clique and give an
ordinary weighted cycle; the recorded density obstructions
are literal regardless of that representation.

Run `python3 verify.py evidence.json.gz`. The checker
rebuilds every representative from its weighted threads,
checks the terminal obstruction and proper ten-colouring,
then replays every isomorphism and triangle-free density
obstruction. It uses only the standard library.
