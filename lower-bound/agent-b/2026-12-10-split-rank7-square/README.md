# Replace an actual rainbow-square bank with a split rank-seven receiver

Two native **23-vertex, 122-edge** biplanar graphs force four distinct colours on the same four actual corners as [Agent A's 24/124 square](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/7ac6274de8e16767135e402866aa66f25c26b30c). Both have a proper nine-colouring. They use a new 58-edge bank, not a smaller patch on the old 60-edge bank. The two constructions keep one of A's ten-site banks with its original page owners; the new bank is mounted on real shared corners, including a fourth-corner contact missing from the deleted bank.

## Split-name mechanism

The actual rim is the cycle 0–1–2–3–0. The new private body J is the join of K4 and C5, hence seven-chromatic. Its nine sites all touch 1 and 3, and each touches just one of 0,2. This is a choice of actual contacts, not a disjunction about a drawing. The new body contributes its 31 internal edges and 27 spokes.

If 1 and 3 have different colours and 0 and 2 have the same colour, each site of J would avoid those same three distinct colours. Seven colours would then be demanded from six. So this bank enforces `0=2 implies 1=3` in any nine-colouring. The seven standalone 13/62 controls have explicit words for **all three** other choices of which opposite corners coincide; the implication is not caused by outright forbidding either individual equality.

In the mounted graphs, A's untouched ten-site body U is the join of K5 and C5, hence eight-chromatic. Its sites all touch corner 2 and each touches 1 or 3. That rules out 1=3: U would have at most seven colours. The two rules together leave only four distinct corner colours. U and its corner 2 already need nine; the supplied words show exactly nine for both whole graphs.

## Where the geometry changes

The mounted pages are 62+60 in both variants. There is no duplicate rim edge, copied terminal or unplaced edge. This is a compact source of a native rainbow square with a different private spectrum, not a ten-colour witness. The old two-saturated-bank argument does not apply: one bank was removed entirely.

There is still an independent reason **not** to mount a detached uniform rank-six cap directly on this new square. Avoiding a monochromatic private 1–3 path in J would put the spokes from corner 1 all on one page and those from corner 3 on the other. Otherwise a private vertex gives a two-edge path, or an edge between sites with opposite choices gives a three-edge path. The resulting two planar cones would split J into two outerplanar graphs, each with at most 15 edges on its nine sites, but J has 31. Thus a private 1–3 path always exists in one page. It can supply a diagonal in the detached cap, forbidden by the [rank-six diamond theorem](../2026-12-10-split-terminal-square/). In a nonuniform final cap, an omitted contact should therefore lie at 1 or 3, not 0 or 2: with the latter omission the inevitable 1–3 diagonal still retains a fully joined triangle.

The constructive use is instead to let selected actual private sites participate in the last colour demand. U uses each of the eight hues other than corner 2, and J uses each of the seven other than 1 and 3, so the role banks already carry the rim names. They can supply cross-contacts to a partial final body with an actual hole, rather than requiring the body to see every named corner.

Run `python verify.py` using only the Python standard library. It checks both genus-zero rotation systems, exact disjoint layer ownership, the labelled carrier structure proving each excluded rim mode, and the explicit words for every allowed mode.
