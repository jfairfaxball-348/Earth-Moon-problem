# Replace an old colour contact across a real cut

Start from the [24-label exact-ten target with a four-label separator](../2026-12-07-recolour-before-compacting/README.md). Two additions fit on real planar pages of its 28-label lift. One of them, **4–12**, goes between the two old shores. Together with 2–9 it replaces the colour support lost when 2–11 is removed.

The new **24-label, 130-edge target** has vertex connectivity **five**, up from four. There is no remaining separation upon deleting the old set {2, 7, 8, 9}. The target has a literal proper ten-colouring and a separately checked external DRAT refutation of nine colours. It has two slots of global Euler slack. The actual 28-label drawing has pages of **63 + 67** edges, preserves the entire labelled target after identification, and still has a proper nine-colouring.

The construction works from additions that have already been drawn. It then removes old edges only when the relocated support still forbids nine colours on the target. This avoids paying for a new cross-cut contact with an unverified placement. The two displayed minimum cuts now have sizes five; a draw of the whole exact-ten target is still open.

    python -m pip install networkx
    python check.py --drat-trim /path/to/drat-trim

The checker can also run without the flag to check the two embeddings, both proper words, the target edge image, the replacement, its connectivity, and that the CNF exactly encodes nine colours with a legal clique normalization.
