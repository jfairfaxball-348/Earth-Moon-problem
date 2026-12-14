# Retire all degree-nine single-cycle exteriors on the two checked bases

The two unchanged old bases in this packet have nine-word witnesses sharing the hue of every old nonedge individually. Moreover, for each seven-clique K and each old vertex v outside K, a proper whole-base nine-word gives v a hue absent from K. In each base there are 20 seven-cliques and 560 clique/outside-site pairs. All are verified by `python replay-palette.py` with 23 and 24 explicit words.

**Theorem.** On either base, attach a single induced cycle as the entire exterior with each new vertex having total degree at most nine. The resulting graph either admits nine colours or contains K9, hence cannot witness ten-colour biplanarity.

**Proof.** A site of total degree below nine, or two nonadjacent old neighbours of one cycle site, gives a nine-word by the rooted list-extension gate. Otherwise every new site has exactly seven old neighbours and they form a clique. After any old word, every cycle site has a list of exactly two available hues. If any two adjacent lists differ, start at one endpoint with a hue absent from the other endpoint's list and greedily run around the cycle in the direction that leaves that other endpoint last. The closing edge is safe and the cycle extends. Even cycles also extend when all lists are identical.

If the seven-clique supports are not all identical, two adjacent supports differ. Choose an outside vertex in one support but not the other, and use the verified old word placing its hue outside the other's palette. Their two lists then differ. Finally, if all supports are the same seven-clique, it and any edge of the new cycle form K9. This does not depend on a page assignment or on the cycle's length.

This is a fixed-base design class exclusion, not a statement about higher-degree cycle sites, arbitrary old bases, or exteriors with more than one component. The next useful design needs higher-degree sites or a different donor whose seven-clique palettes are not separable as above.

**Corollary.** The same exclusion covers every connected tree or unicyclic exterior of total degree at most nine. If it has a leaf, that leaf needs at most eight old contacts; it either has total degree below nine or its eight old contacts fail to be a clique, since both bases are K8-free. Apply the rooted gate. The remaining connected unicyclic case is a single cycle; a one-vertex tree is either covered by the degree gate or has nine contacts, which cannot be a clique either.
