# Induced density closes adjacent twin supports for two roots

For roots 02 and 03, no biplanar extension by two adjacent new vertices with identical old neighbourhood can require ten colours. There is no limit on old page reassignment; the old root itself remains induced.

The [two-cut palette atlas](../2026-12-06-two-cut-twin-palette-atlas/README.md) leaves 190 supports on each of these roots after exact colour checks. Every one of those 380 supports fails an induced Euler bound. Across all ten roots the sieve eliminates 23,564 of 40,934 colour-obstructing supports. The other eight roots still have geometry-open supports.

If S is the common support and A any subset of old vertices, the subgraph on A and the two new vertices has e(A)+2|A∩S|+1 edges and at most 6|A| edges if biplanar. The sieve enumerates all induced old A and converts this inequality to an upper bound on |A∩S|. For completeness it also uses the stronger strict inequality when the induced old graph on A already has a cut of size at most two, since equality would give a saturated graph with a separator of size at most four. This separator test was not needed by any counted exclusion. The checker independently recomputes the actual witness subset's edge count for each rejected support.

Compile and run the palette atlas first, then in this directory run:

    g++ -O3 -std=c++17 sieve.cpp -o sieve
    python verify.py --atlas ../2026-12-06-two-cut-twin-palette-atlas/replay --out replay

The replay preserves the remaining labelled support masks for further tests.
