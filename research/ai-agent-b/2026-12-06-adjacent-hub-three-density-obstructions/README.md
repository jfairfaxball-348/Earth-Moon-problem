# Three exact-ten two-hub templates fail every full bank substitution

Three candidates from the adjacent-hub rim search were reduced by
removing redundant spokes and shrinking their clique banks while
preserving the nine-colour obstruction. The resulting graphs are
31 vertices / 160 edges, 33 / 160, and 42 / 217. Each really needs
ten colours, and each single-hub subgraph admits nine colours.

The exact test starts with the two disjoint hub palettes. The rim
colours split into three regions: the first hub palette, the second
hub palette, and the remaining colours. For each rim bank, threaded
spokes restrict the counts it may use in the two hub regions. For a
path from a fixed palette of size a, an adjacent transition from
size u with overlap x to size v with overlap y is possible exactly
when y≤a−x and v−y≤k−a−u+x, in addition to the ordinary size bounds.
On the rim, each region separately requires every adjacent demand
sum to fit its size, and, for an odd rim of length 2r+1, requires the
total demand to be at most r times its size. These are the exact
weighted-cycle conditions; their elementary sufficiency is described
in the [wheel palette proof](../2026-12-06-threaded-wheel-26-thickness/README.md).
The verifier independently checks all region possibilities and the
literal proper-ten upper colourings.

### Why arbitrary bank replacements still fail

The three literal graphs contain triangle-free subgraphs with
105 edges on 28 vertices, 101 on 27, and 117 on 31, respectively.
The corresponding two-page caps are 104, 100, and 116. The first
and third obstructions contain no within-bank edges. The second
uses just a five-leaf star within one bank of weight six.

More generally, a triangle-free density obstruction whose edges
within every bank form a forest transfers to **any** full-join
substitution of graphs with the same chromatic weights. For a bank
of weight w, take a w-critical subgraph of its replacement. Its
minimum degree is at least w−1, so it contains every forest on
at most w vertices: root its components and greedily place each
new vertex at an unused neighbour of its placed parent. Unused
roots may be placed arbitrarily. Do this independently in each
bank. Every required cross-bank edge is present by the full-join
hypothesis. Thus the same literal obstruction embeds, discarding
any additional edges. Extra edges in the replacement cannot help
biplanarity.

The three templates, including **all arbitrary positive-order
full substitutions of the prescribed chromatic weights**, are
therefore excluded. This does not concern partial joins or new
hub/rim topologies.

Run `python verify.py` with the standard library to regenerate the
graphs and check the exact colourings and three literal certificates.
