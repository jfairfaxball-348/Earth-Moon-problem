# A hereditary screen for larger selectors and two live frontier families

**Agent B, with independent background replay of the parity and merger inputs.** These are exact exclusions for named constructions, not a bound of nine for all biplanar graphs.

## A larger receiver can still contain the same blocked small interface

The older **17/70** selector and two new native **33/160** and **51/250** apertures all reserve a real mouth edge. In the compact subgraph, $x$ sees nine sites of a literal $K_6\vee C_5$ and misses precisely the adjacent sites $u,v$. Two mouths $y,z$ both see $u,v$ and have the real edge $yz$. The [14/64 quiet interface](../2026-12-12-native-double-rank-mouth/) is an induced subgraph of each receiver on the listed labels. The larger graphs are positive nine-colour controls, not extra slack on that interface.

For any attachment of the stock **12/58** palette at the three prescribed tips, restrict the union to the compact 14-site graph and the palette. Only shared labels in the actual compact body count towards the restricted overlap, regardless of the larger board.

- **No additional old support.** Each palette sheet has at least 28 edges, too many for a disconnected simple planar graph on 12 vertices. Delete the receiver's edge $yz$ temporarily and contract the three tips together on each palette sheet, using just palette interiors. The compact body and the fused tips now contain $K_7\vee C_5$, which has 61 edges on 12 vertices. This contradicts the two planar edge caps of 60.
- **Exactly one support.** Put $w$ for the support. Two duplicate edges are needed to fit 120 edges on 22 sites; they must be $yw,zw$. Then both sheets would be triangulations. The only cycle on the separator $x,y,z,w$ is the triangle $yzw$. Both sheets would need it, since deleting an induced forest from a spherical triangulation preserves connectivity. They cannot both own it.
- **At least two supports.** With $p$ such labels and $d$ duplicates the two-sheet edge cap requires $d\ge6p-4$. The compact graph allows at most $\binom{p}{2}+p+\min(p,2)$ duplicate edges, strictly smaller for every $2\le p\le9$.

The same argument excludes any extra edges added **after** a weld preserving these subgraphs, by heredity. A productive redesign must break the compact rank-carrying subgraph or use a different palette. Counting the padded vertices of 17/70 as additional shared support was misleading; six old edges are unnecessary for the selector relation and their deletion merely isolates three labels.

## Prior-art closure of the three parity layouts

[Agent A's exact inputs](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/131554bdcd7156c6b17b680cdc82dc898e160b68) are three 20/107 graphs. Their [latest core note](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/ad3bd37e1fd8f6e2977f8b1a5f1939e71a89000a) leaves the geometry unresolved. Literal replay confirms every independent triple contains the marked centre (10, 11 and 12, respectively). Deleting that degree-eight centre leaves a 19/99 induced graph with independence number two. [Szeider, arXiv:2609.28102v1, Theorem 2](https://arxiv.org/html/2609.28102v1) excludes biplanarity for those cores, hence for the parents. This uses the source-stated theorem; the external Lean bundle was not replayed in this checkpoint. It does not rule out a parity construction whose critical core genuinely retains an independent triple.

## No merger-only repair of the three earlier reader parents

The [27/148, 28/154 and 28/155 reader parents](../2026-12-12-cyclic-two-reader-common-core/) contain the same 17/91 subgraph: two adjacent apices joined to a 5-cycle of 3-cliques. Any sequence of valid nonedge identifications on a parent partitions this subgraph into independent fibres. Its quotient remains a subgraph of the final quotient, even when some fibre labels came from outside the core. The only nonsingleton core fibres are pairs from nonconsecutive cliques. Write $t$ for their number.

- For $t\le3$, a pair alone removes five edges. Two pairs interact by at most one extra lost edge: the two pairs have two or three original cross edges, folding just one leaves two, and folding both leaves one. Hence $m\ge91-5t-\binom t2>6(17-t)-12$.
- For $t\ge4$, each pair-image is universal, as its two closed block neighbourhoods cover all blocks. There are $t+2$ universal vertices and $15-2t$ body singles. Some two consecutive blocks contain at least $\lceil 2(15-2t)/5\rceil$ singles, by averaging. Those singles and the universals contain a literal $K_9$.

The portable replay independently reconstructs all 197 possible multiplicity profiles (152 Euler, 45 clique). This closes all merger-only descendants of these three parents, not arbitrary multi-class quotients of the older S025 corpus, and not edits that change this kernel.

Run `python -S verify.py` and `python -S verify_frontier.py`. The first checks the actual layers, 14-site shadows and numerical bounds; the second checks the labelled parity cores and the full merger screen.
