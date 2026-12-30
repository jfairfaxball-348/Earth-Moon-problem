# Partial-port Gallai bad-palette capacity and annihilation channels

30 Dec 2026. **Unconditional arbitrary Gallai-tree size theorem**, extending HIGH_HUB_GALLAI_ROOT_CONES from a hub touching every vertex to an arbitrary port subset. Applied to ANNIHILATION_BATCH_BYPASS §7's two-cluster channels. No finite graph-order search.

## 1. General partial-port bad colors

Let K be any connected Gallai tree (blocks cliques or odd cycles), P nonempty subset of its vertices, augmented lists size>=d_K(v)+1 at ports P and >=d_K otherwise. Call label c BAD if removing c from every P list leaves K uncolorable. Standard Gallai degree-list bad-assignment characterization: at failure lists all tight; each block B receives a palette of size beta_B=|B|−1 for clique, 2 for odd cycle, and lists at vertices are disjoint unions of palettes of incident blocks. Singleton K handled directly (one port, at most one bad label). Thus in original augmented lists every bad label occurs on EVERY port, exact size d_K+1 there, exact d_K elsewhere.

Write M for matrix of block incidence rows (row B = indicator of its vertex set). Rows are independent, by pruning an endblock and its private vertex. For each label d, its vertex presence vector in a bad assignment is sum of incidence rows of the blocks carrying d; those blocks vertex-disjoint because palettes disjoint at cutvertices. This carrying-block set is unique by row independence.

Suppose at least TWO bad labels. Fix any bad label c, compare bad assignments after deleting c versus deleting some other bad label d. The presence vectors of c differ by precisely 1_P. Therefore there is a UNIQUE signed vector gamma on blocks, entries in {-1,0,1}, with

    M^T gamma = indicator(P).

This gamma independent of c and d, by uniqueness. For any positive block (gamma_B=1), every bad label c belongs to its palette in the assignment removing any DIFFERENT bad label, and not when c removed; for negative block gamma_B=−1 reverse. Hence with t bad labels,

    t <= 1 + min_{B:gamma_B=1} beta_B.                  (PB)

At least one positive block exists as 1_P nonempty nonnegative. Equivalently if some block-zero weight p has sum_P p_v !=0, there can be at most one bad label. (This is immediate by evaluating p on 1_P.) When P=whole K, this recovers the whole-block partition upper bound in HIGH_HUB_GALLAI_ROOT_CONES, while here gamma can have negative entries, and contact support arbitrary.

Tree K (all edge blocks): beta_B=1, so AT MOST TWO common bad labels for ANY partial port set. If >=2, P must be balanced across tree bipartition (alternating block-zero vector). Thus no odd-size port set can support two bad labels.

## 2. Small PORT counts, not small graph order

For P of size2, if two bad labels, the nonzero-block support of gamma must be a path of EDGE blocks (bridges) of odd length between the two ports, with alternating +1,−1 starting/ending +1. For P size4 and >=3 bad labels, gamma support is either a SINGLE K4 block (P all four vertices), or TWO triangle blocks joined by one K2 bridge (their two private vertices each comprise P), coefficients +1,−1,+1.

Proof of both using block-incidence forest: form support incidence graph of nonzero blocks and vertices contained in at least two nonzero blocks. This is a forest since block-cut incidence is a tree; shared vertices nodes have degree>=2. A vertex in just one nonzero block has incidence sum gamma_B, so must be in P with value+1 (no negative block can have private vertex relative to support). A leaf block therefore positive, commits its |B|−1 nonshared private vertices to P. An isolated nonzero block positive, commits all its vertices. Every nontrivial support component has at least2 leaf blocks.

If |P|=2, either single K2 block, or two leaf blocks each consume exactly one port and no other private positions anywhere. Forest then a single path, all internal support blocks have precisely2 shared vertices and no private => edge blocks; at each shared vertex sum must0 (no more ports), so signs alternate, ends positive. Thus edge path odd. Outside zero blocks may attach freely, but nonzero support path connects precisely two ports using bridges.

If |P|=4 and >=3 bad labels, PB requires positive blocks palette size>=2, hence |B|>=3. Single isolated positive block consumes ≥3 ports, cannot coexist with any other support comp (needs ≥3 or≥4), so if only isolated block then uses all4 =K4. Nontrivial support component has >=2 leaf positive blocks each committing ≥2 ports. Thus exactly two leaves, K3 each, all four ports used by their private vertices; no other support component and internal support incidence nodes form path. Every internal block has 2 shared vertices, no private. Hence it must K2 and NEGATIVE (positive requires size>=3). No two successive negative blocks (shared vertex sum−2 invalid). Cannot have zero internal block (two positives sharing vertex would sum2). Therefore precisely one negative K2 between the positive triangles. This proves claimed forms, regardless of arbitrarily many other zero-coefficient blocks in K.

For |P|=3 and >=3 bad labels, only possible support single K3; for |P|=2 and >=3 impossible by same leaf count. These are NECESSARY patterns, not assertion every list assignment there actually supports t bad labels.

## 3. Apply to two-cluster annihilation channels

At the affine-annihilation gate u, eligible u-neighbors form clique clusters unless diamond bypass works. ANNIHILATION_BATCH_BYPASS §7 shows any eligible exterior component K contacting TWO distinct clusters has exactly two terminal vertices a,b (one per cluster, nonadjacent), each with one or two K-neighbors, no K vertex meeting both. K Gallai. Fix exterior around K+a+b in H−u: terminal lists sizes≥1+their K contacts, union ≤3 labels, so intersection nonempty. Every common label c assigned to BOTH a,b must fail to color K (otherwise duplicate at u). Its port set P is union of terminal K-neighbor sets, each port one extra list color before terminals, and these common labels are BAD as above.

If K an ordinary tree:
* two terminal contacts each (|P|4): sizes≥3 each, union<=3 => THREE common bad labels, impossible by PB.
* one terminal has two, other one (|P|3): >=2 common bad labels, impossible by parity.
Thus **each terminal has exactly ONE K contact**, arbitrary tree size. If there are two common bad labels, unique path between these two contacted K vertices is odd (support path above); adding the terminal spokes gives odd path between terminals. If unique common bad label only, this parity conclusion does not follow, though alternate even-cycle bypass may still prevent preservation stall.

For arbitrary Gallai K with two K contacts at both terminals (|P|4), all 3 palette labels are bad. Hence nonzero block-support of port indicator MUST be K4 or two triangles joined by bridge in the precise signed pattern of §2. This constrains an arbitrarily large Gallai connector to contain specific compact separators at its contacts, instead of classifying the entire graph order. A triple port case with >=2 bad labels has gamma span restriction; if >=3 then K3 support.

The potential global payoff is a tight packing of paired channels between u-neighbor clique clusters, using parity and actual list palettes rather than arbitrary noncofacial paths. Need show such channel structure cannot shield all first-annihilation configurations in a two-page critical graph. No proof yet. Universal bound remains12.

## Independent validation

[verify_partial_port_bad_palette.js](verify_partial_port_bad_palette.js) and [partial_port_bad_palette_audit.json](partial_port_bad_palette_audit.json) use direct proper list-coloring DFS after deleting each color at P, and independent ternary incidence solution search for gamma. 72,000 local random exact augmented-list assignments on 12 fixed Gallai shapes, 312 assignments with >=2 actual bad colors, all satisfy signed span and palette capacity. Constructive sharp examples independently checked: odd 3-edge bridge path with endpoint ports has 2 bad colors; K4 all ports has4; two triangles joined by negative bridge with four private ports has3; latter gamma=(1,-1,1). The small-port classification is analytical on arbitrary block-incidence trees; not inferred from samples.
