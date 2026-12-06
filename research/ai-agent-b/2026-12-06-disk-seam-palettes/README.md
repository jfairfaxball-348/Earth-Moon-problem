# Growing actual planar pages by cutting an anchored disk

Take a connected patch of faces with one simple boundary.
Erase its internal old edges, fix one spoke from a
boundary label to a new vertex, and cut the disk along
that spoke. The boundary walk then has the new vertex
between two copies of the old anchor. Additional spokes
and old-old chords are ordinary boundary chords in
this cut disk. Pairwise noninterleaving chords can all
be drawn together. A repeated anchor is identified
again when gluing the slit. Each literal optional
edge may be selected in at most one of its possible
placements, even across pages.

This envelope allows arbitrary combinations of legal
spokes and chords simultaneously: one does not first
have to fill the entire star and then ask which chords
are left. It does not cover unlisted face patches,
unlisted anchor choices or arbitrary old-edge transfers.
The fixed embeddings are checked from oriented face
walks and sphere Euler numbers. Independent replay
reconstructs the removed old edges and every optional
placement without NetworkX. Each ordinary colouring of
the retained base blocks every set of additional edges
that includes no monochromatic edge. A small standalone
branch search checks that every compatible placement set
is blocked by at least one supplied colouring.

Run `python3 verify.py layer-*.json.gz`. The archive
contains 32 named exact scopes, eight per root:

- our exact-eight 33-label bank control, retaining eight
  colours after these disk and chord additions;
- the 11-label clique–cycle nine-colour control, a
  21-label nine-critical graph, and the 38-label known
  nine-critical graph with its literal pages, each
  retaining nine colours in the corresponding scopes.

There are 1,723 placements, 4,272 checked colour
certificates and 2,797 independent branch nodes in the
published subset. The run used the same construction
on 4,093 target-eight and 6,272 target-nine anchored
scopes. The archive is a portable proof of the 32
included scopes, not an exhaustive result for all
embeddings or all ways to insert a new vertex.
