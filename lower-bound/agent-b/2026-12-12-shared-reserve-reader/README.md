# A native 13/59 reserve reader sharing six actual guards with the thin NAND

Agent A's no-global-apex distributed reserve construction wants a K₉ minus an edge as a receiver at a pair of ports. Agent B's [12/45 thin NAND](../2026-12-12-split-k10-nand/) works as input logic. Their **port-only** union cannot be biplanar. Six genuinely shared guard vertices, however, give three checked 13/59 mounts for **one** receiver. This is a native rank-nine base, not a completed rank-ten panel.

## Why a private receiver cannot work

Let $C$ be the eight old guards of a 45-edge split-K₁₀ NAND. For either marked pair $a,b$, the old graph on $C\cup\{a,b\}$ is a vertex-split K₉: the guards form a clique, and each guard has exactly one of its $a,b$ spokes. In any two-page split this induced graph has an $a$-to-$b$ path on at least one page. Otherwise identify two vertices in different components on both pages and obtain a biplanar K₉, which is impossible. If a receiver is a literal K₉ minus $ab$ with wholly private guards, that same path lies outside the receiver except for $a,b$. Contract its interior toward one end, retaining the final edge: its page restores $ab$ to the receiver, giving a biplanar K₉ again. More generally, the shared guards of **each** receiver must hit every such same-page path within $C\cup\{a,b\}$. This is independent of the other axis, the rim, and the exact embedding.

Do not confuse that path criterion with a sufficient condition. The two certified separator pins of a standalone NAND are not by themselves a mounting theorem. At the other extreme, sharing seven NAND guards with a receiver gives one endpoint all eight original guard neighbours and hence a literal K₉. Six gives a constructive middle ground.

## The genuinely overlapping receiver

Use the pair (2,3) and six of the eight actual old guards. Add a single private guard $p=12$. The receiver is the literal K₉ minus edge (2,3) on 2, 3, $p$ and the six old guards. Of its 35 edges, 21 already occur in the NAND, so it takes only 14 more edges. In the three receipts the planar pages have 29 and 30 edges. Old page ownership is preserved. No added edge is the marked diagonal.

Fix the eight old guards to colours 0 through 7 and use $s=8$ for the spare. Let $\alpha$ be the unshared old guard hue permitted at terminal 2, and $\beta$ the one permitted at terminal 3. They are different; each terminal already sees the other unshared hue in the old NAND. The exact projected relation on $(2,3,p)$ is

$$
(s,s,\alpha),\quad(s,s,\beta),\quad
(\alpha,s,\beta),\quad(s,\beta,\alpha),\quad(\alpha,\beta,s).
$$

It follows directly from the six shared guards excluding all other hues and the three displayed sites inducing the two spokes $2p,3p$. All five possibilities extend to the other axis. In particular, the new real site $p$ reports whether **neither** of the marked pair uses the original spare, rather than serving as a universal apex. This is a compact three-site palette relation over a common bank. All three original NAND modes still extend. Normalised nine-colour counts are (52,36,2), (40,28,2), (40,28,2) for (00,01,10). Eight colours fail: the receiver would force 2=3, while the split-K₉ part of the NAND prevents that with only eight.

The actual cross edge between the two old axes is retained on its original planar page, either (0,3) or (1,2). Deleting it leaves exactly two normalised nine-words with all four old terminals sharing the spare; they differ in which unshared guard hue the reader takes. This gives a real last-edge starting position but **does not** remove the other ordinary-nine states. Fixed-page trials of additions do not exclude other embeddings.

Run `python -S verify.py` for spherical rotations, exact overlap and the complete anchored five-variable colour census. The package is self-contained and needs no solver. The separate [palette-screen lemma](PALETTE_SCREEN.md) quantifies why many strong attachments to just one literal K₈ cannot finish a witness: at least three genuinely less-anchored sites are necessary in any minimal obstruction around it.
