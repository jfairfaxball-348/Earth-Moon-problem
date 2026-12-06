# Two 12-label compact donors cannot force ten, in any embeddings

Take two vertex-disjoint copies of the [12-label nine-colour control](../2026-12-06-compact-nine-colour-control/README.md), with no changes inside either copy, and add arbitrary edges between them. If the result is biplanar it is nine-colourable. Unlike the [11-label annular audit](../2026-12-06-double-compact-annular/README.md), this does not fix rotations or use any planarity decomposition of the old edges.

In each copy call the distinguished labels $a=10$, $b=11$, $c=0$. The old bank omits $ab$ and the old join omits $ac$. There are five **ordinary** nine-colourings: pair $a,b$ in the bank, and choose any one of the five rim vertices as the singleton of a three-colouring of the cycle. All other bank vertices are singletons. There is also a **switched** nine-colouring: make the bank use distinct colours and pair $a,c$, using the ordinary rim colouring that had $c$ as singleton. Thus every colour class in every palette used below has size at most two.

Give each vertex weight equal to the number of cross edges incident to it. In each copy the total weight is the cross-edge count $m\le14$, since the whole graph has order 24 and 118 old edges. Each vertex has weight at most seven: that vertex together with the other 12-label copy has at most 66 edges, 59 of them fixed.

Two palettes can be matched globally if their colour classes admit a perfect matching in which matched classes have no cross edge. A Hall obstruction requires a fully blocked rectangle of size $s$ by $10-s$. Distinct entries require distinct cross edges. Since $m\le14$, a failure must therefore be a whole blocked row or column. Call a palette **safe** if all its classes have weight at most eight: it cannot block a whole row on its side.

## When a copy can be made safe

If $w(a)+w(b)\le8$, choose an ordinary palette with no heavy rim pair (a pair of weight at least nine). Any two heavy pairs must intersect, since their total weight would otherwise exceed 14. The possible rim pairs are the nonedges of a pentagon and form a triangle-free graph; a set of pairwise intersecting edges in that graph has a common vertex. Choosing that vertex as the rim singleton avoids every heavy pair. If $w(a)+w(b)\ge9$ but $w(a)+w(c)\le8$, the switched palette is safe: every other class is a singleton or avoids the heavy pair $a,b$ and has weight at most five.

Say the copy is **heavy** if both special pairs have weight at least nine. Its triple $a,b,c$ has weight at least $18-w(a)\ge11$. In an ordinary palette the only heavy class can be $a,b$, and in the switched palette the only heavy class can be $a,c$. If neither copy is heavy, choose two safe palettes and match them.

If both copies are heavy, each triple leaves at most three cross edges going to vertices outside it on that side. In any palette, at least six colours are absent from a three-vertex triple, so no class in the opposite copy can see all nine colours. This also allows a matching.

## Exactly one heavy copy

Suppose the left copy is heavy. In any **safe** right palette, failure with both the ordinary and switched left palettes would require $a,b$ and $a,c$ each to see all nine right colours. No right column can fail and these are the only candidate left rows.

If every ordinary right palette is safe, apply the preceding observation to all five. Each of the two left pairs must contact each single rim vertex (it is a singleton in one right palette), all five singleton bank labels, and at least one vertex of the paired bank class. Each pair thus needs at least 11 incident cross edges. Together they need at least $22-w(a)\ge15$, impossible.

Otherwise some ordinary right palette has a heavy class $U$. It is a pair, since individual vertex weights are at most seven. Its weight at least nine and the left triple's weight at least 11 force at least six edges between $U$ and that triple, as $m\le14$. All six possible edges are therefore present. Choose any safe right palette, which exists because the right copy is not heavy. The two vertices of $U$ have different colours in that palette (together they weigh at least nine). Each of the left pairs already sends four edges to those two colours, duplicating two contacts. To see all nine colours, each would again need at least 11 cross edges. The same 15-edge contradiction finishes the proof.

This excludes every cross-edge pattern between these two disjoint induced controls that can be biplanar. It does not cover overlapping controls, donors with internal deletions, or a different pair of roots.
