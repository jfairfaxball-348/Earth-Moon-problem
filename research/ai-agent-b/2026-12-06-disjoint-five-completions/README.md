# Disjoint five-port fills on the order-21 root

Choose up to five labels in each of two disjoint marked sets of the
supplied labelled root. Retain every original edge and add any
contacts internal to either set. Every resulting biplanar graph is
nine-colourable, including partial fills.

The independent master selects literal marked sets, enforces the
permitted edge placements and the necessary biplanar Euler cap, and
asks for an augmentation not excluded by explicit proper nine-colour
palettes or literal K9 obstructions. A palette blocks only augmentations
it properly colours. A literal K9 blocks only augmentations containing
all its edges: K9 is not biplanar by the
[planar-complement theorem](https://doi.org/10.1090/S0002-9904-1962-10850-7).
The partial-fill master has 2,135 variables and 5,733 clauses. The
earlier complete-fill master has 2,135 variables and 4,841 clauses.
Both refutations were independently checked by DRAT-trim.

    python3 replay.py root21.json partial21.json.gz --partial --out partial-proof --checker /path/to/drat-trim
    python3 replay.py root21.json full21.json --out full-proof --checker /path/to/drat-trim

Two smaller disjoint sets can be extended to disjoint five-sets among
the 21 labels. Neither marked set is assumed to be a face, and the
proof does not fix a re-embedding. The original edge set must be
retained: the result does not cover old-edge deletions, inter-set
contacts, new vertices, or different roots.
