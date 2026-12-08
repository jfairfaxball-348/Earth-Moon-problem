# Force the ninth body colour by two palette intersections

This gives a constructive ordinary-colour lower bound that does not depend on nearly complete cone gadgets or a bound on the independence number.

Take four clique groups partitioned into two pairs. Join the two pairs completely across but put no edges between the two groups within a pair. For pair (i), add a private body of chromatic number (r_i), with every body vertex adjacent to every vertex of at least one of that pair's groups. In a proper (k)-colouring a colour common to both groups is absent from the whole body, so each pair shares at most (k-r_i) colours. The palette unions of the two pairs are disjoint. If the four groups have total size (s), at least (s-2k+r_1+r_2) colours are therefore necessary. In particular (s+r_1+r_2>3k) obstructs (k) colours. This uses the actual two distinct pair-capacity bounds, not a fixed exterior or an assumed rainbow word.

The labelled **26/142** cone has group weights ((3,2)) and ((4,2)) and two seven-clique bodies. For (k=8), their combined palette demand is at least (11-1-1=9), so the cone requires ten colours. It has no (K_9) and has a literal proper ten-word. Its native **26/125** drawing has **all 25 cone spokes** and planar pages of 62 and 63 edges. The native graph has a (K_8) and a proper eight-word; the 17 missing body contacts are not claimed drawable. The exact target's biplanarity is **UNKNOWN**.

The palette argument only needs the body ranks, not cliques. A constructive next step is to choose unequal donor ranks or replace one clique by a five-bank body, preserving (s+r_1+r_2>24). This builds on the literal five-bank and partial-apex construction without reusing the saturated equality interiors of 37/209. It can be tested independently of the specific 26/142 target.

Replay with `python verify.py` using only the standard library. It checks the exact graph and upper word, the labels and inputs of the palette proof, and the rotations, clique, and eight-word of the physical graph.
