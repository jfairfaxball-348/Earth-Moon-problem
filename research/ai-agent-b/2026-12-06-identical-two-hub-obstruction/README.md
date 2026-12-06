# Identical adjacent two-hub supports are excluded on all ten roots

For each of the ten labelled 21-vertex roots, there is no ten-colour biplanar extension obtained by retaining the root as an induced graph and adding two adjacent vertices with identical old neighbourhood S. Old edges may change pages arbitrarily.

The [exact palette atlas](../2026-12-06-two-cut-twin-palette-atlas/README.md) covers every geometrically possible support size. If a support is not retained, some proper old nine-colouring uses at most seven colours on S, so the two hubs can take distinct available colours. For **every one of the 40,934 retained labelled supports**, a literal K7 lies in S. Together with the two adjacent hubs it forms a K9 subgraph. By the [planar-complement theorem of Battle, Harary and Kodama](https://doi.org/10.1090/S0002-9904-1962-10850-7), K9 is not biplanar, and biplanarity is hereditary.

The clique check applies directly to all retained labelled supports, without using the induced-density sieve or any automorphism reduction. It closes the identical-support adjacent pair, not unequal supports, nonadjacent pairs, or old-edge additions.

Run the palette atlas first, then replay this check with Python 3 and NetworkX:

    python verify.py --atlas ../2026-12-06-two-cut-twin-palette-atlas/replay
