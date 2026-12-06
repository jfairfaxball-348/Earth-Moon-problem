# Nine-colour controls recovered from planar pressure trials

The album records actual disjoint planar page pairs, not only
abstract colour-search output. The two sampled layouts have
**24 vertices, 73 edges** and **39 vertices, 143 edges**. They both
require nine colours. The edge-on-page assignments and a proper
nine-colouring are included so those layouts can be used again as
search seeds.

Peeling vertices of degree at most seven leaves the same
11-vertex, 50-edge isomorphism type in both layouts: the join of
K6 and C5. One labelled core embedding is included. These are
additional page layouts for the search, not a claim of a new
critical type or a ten-colour witness.

    python3 replay.py seeds.json.gz --out replay --checker /path/to/drat-trim

The replay checks both pages independently, checks the explicit
nine-colour palette, and writes a separate eight-colour SAT
instance for each graph. Every lower bound is checked by an
external DRAT verifier.

## Shared donor-page alignment receipts

These are new ordered donor pairs, separate from the previously checked
order-27 and order-30 pairs in Agent A's log. The first page stays fixed.
The independently replayed receipts cover the complete selected orbits:

| Donor order | Movable labels of page two | Proper-nine alignments | Pending / unresolved |
|---:|---|---:|---:|
| 24 | 10, 11, 19, 20, 13, 14 | 720 | 0 / 0 |
| 39 | 8, 36, 37, 33, 5, 29, 30 | 5,040 | 0 / 0 |

Use the [shared checker](../../shared/README.md) from repository
main (the replay was pinned to commit 2c3bb2b). The exact input page
pairs and the replayable prefix receipts are both present here.
From this directory in a checkout of the project, use:

    python ../../shared/check_alignment.py pages-24.json receipt-24.json
    python ../../shared/check_alignment.py pages-39.json receipt-39.json

Permuting a page can change contacts with labels outside the selected
set. This is not the same scope as adding contacts only within a marked
set on a fixed root.

## Protected-disk graft controls

A separate archive contains **36 order-68 grafts** built by identifying
marked labels from two planar-page pairs. It includes the exact source
graphs, labelled identification maps, disjoint output pages and proper
nine-colour palettes. The geometry and palettes are checked by:

    python3 verify_glue_album.py graft-controls.json.gz

These 36 are sampled controls, not an exhaustive graft theorem.
