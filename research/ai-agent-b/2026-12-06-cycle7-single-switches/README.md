# All single-edge replacements of the ten-critical cycle bank are nine-colourable

Take (C_7[K_4]), seven four-vertex cliques around a cycle
with complete joins precisely between neighbouring banks. It
has 28 vertices, 154 edges and independence number three, so
nine colours cover at most 27 vertices. The supplied colouring
uses ten colours.

**Every single-edge deletion gives a nine-colourable graph.
Every single-edge replacement also gives a nine-colourable
graph.** These statements do not use or assume a planar split.

The automorphisms of the cycle and the arbitrary permutations
inside each clique put a deleted edge into one of just two
orbits: inside a bank, or between two adjoining banks. The
literal palette ledger supplies five and six proper
nine-colourings, respectively, after the representative
deletions. For each of the 224 original nonedges, at least
one palette after that deletion already uses different colours
on its endpoints. Thus inserting that nonedge preserves the
palette. Applying the deletion symmetry covers all 34,496
labelled single-edge replacements. This closes the one-change
construction, not two or more replacements.

Run `python3 verify.py` for an independent replay using only the
standard library.
