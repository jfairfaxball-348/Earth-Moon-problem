# Native unordered palette comparisons with an actual last edge

The [crossed layouts](../2026-12-12-crossed-palette-seam/) reject one
specified pairing. This construction compares **whole unordered
palettes in a single shell**. Both versions have actual planar layers
and exact chromatic number eight:

* **14/66:** two marked pairs with two common actual anchor sites;
  each pair together with the anchors forms a literal (K_4).
  Five unequal palette states, up to renaming, extend under nine
  colours. Neither ordering of the equal pair extends.
* **15/67:** two marked triples with one common actual anchor;
  each triple together with that anchor forms a literal (K_4).
  Unequal triples with every possible intersection size (0, 1, 2)
  extend under nine colours. All six bijections of equal triples
  are excluded by the same private shell.

In both versions the private graph is (K_3\vee C_5). Each private
site reads **all** the common anchors and **all** the marks of just
one of the two old frames. Each role has a real private hub. If the
two old palettes agree as sets, every private site avoids the same
four hues, leaving five for a six-chromatic graph. If the palettes
are unequal, use an available colour exclusive to each role on a
hub of that role; use a common available colour on the third hub.
Every rim site still has at least three available colours, and the
cycle is 3-choosable. This proves both directions of the projected
constraint, regardless of permutations within the two old palettes.

The certificates contain genuine held pentagon edges. Removing
the held edge allows every ordering of the equal palette, with
the two held endpoints equal. The comparator itself is not a
nine- or ten-colour witness. Its role is to replace a collection of
ordered vetoes with a single symmetric comparison that is already
geometrically drawn. Unknown: whether either comparator can be
mounted together with other successful palette modules without
reintroducing a dense shared boundary. Bounded fixed-template
grafting on the two-hub Sulanke pair did not give such a mount;
that is not a general exclusion.

Replay both packages with `python -S verify.py` and
`python -S verify_triples.py`.
