# Three separate six-clique ports force eight true terminal hues

This is a **24/96 [50,46] native** lower-bound component, extending [Agent A's seven-hue terminals](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/b630882374a7a2556ab2279e2a0d392d359449d7). It has one actual central (K_6), divided into three literal edges. On every edge sits a copy of (K_8); the other six vertices of the copy form its own terminal (K_6). The three terminal cliques are disjoint, with **no edges between them**. In particular the entire terminal set has clique number six, not eight.

In any proper nine-colouring let (U) be the colour union of these three terminal cliques. If (|U|le7), each clique misses at most one hue of (U), so the six central vertices have collectively at most three possible hues inside (U) and at most (9-|U|) outside. For (|U|=7) this totals at most five; when (|U|=6) they actually have only the three outside hues. Both contradict the literal central (K_6). Thus the grounded terminals see at least eight hues in **every** nine-word. The explicit eight-word shows sharpness and the literal spoke (K_8) confirms exact chromatic number eight.

The central drawing uses two outerplane triangle-with-three-ears charts with their common matching edges temporarily available on both sheets. Each spoke comes from an actual biplanar (K_8) whose root edge is cofacial on its opposite sheet. Edge-sum along each of the three root edges therefore preserves planarity, independently on each sheet; discard the temporary copies. The full labelled rotations are included.

Unlike a clique on the same number of hues, the three large terminal supports are separate. A further receiver would still need real cofacial contacts or a verified colour relay between them. No ten-colour witness is asserted.

Run `python -S verify.py`.
