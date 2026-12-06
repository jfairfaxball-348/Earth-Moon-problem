# Local geometry checkpoint: the 177-edge exact-ten trim

**The graph is still open; this is not a 10-colour biplanar witness or
a proof of nonbiplanarity.** It is the unique minimal exact-ten subgraph
of the padded parent described in the [criticality checkpoint](../2026-12-05-unique-trim-core/README.md).

The two possible page-deficit splits are (0,3) and (1,2). The names in
this table are fill patterns modulo automorphisms of this graph.
All cases were examined by the two necessary local screens.

| Fill mode | Orbit scopes | Inherited bans | Local link exclusions | Still open after these screens |
| --- | ---: | ---: | ---: | ---: |
| (0,3) | 72,101 | 4,809 | 15,426 | 51,866 |
| (1,2) | 213,307 | 14,306 | 58,550 | 140,451 |

Together the screens exclude **93,091 of 285,408** orbit scopes. They
count 3,595,332 labelled fillings in (0,3) and 15,748,195 in (1,2).
They do not settle the remaining **192,317** scopes. Each count is
specific to the named graph.

The 73,976 local exclusions use a necessary condition
on a maximal planar page: the neighbours of each vertex have a cyclic
ordering along selected triangles. For a prescribed fill, enumerate
admissible neighbour sets using subset Hamiltonian-cycle testing in the
available link graph (including the fills); this relaxes the as-yet
unknown side assignments of the link edges. An empty domain, including
one reached after assigning a mandatory original-edge page and
propagating forced assignments, is a contradiction. A surviving domain
says nothing about global planarity. Filled copies of original edges
force opposite-page assignment of the original. Inherited exclusions
use only the eight previously certified impossible missing-edge fills.

To replay, build the deck from the
[open-frontier enumerator](../2026-12-05-open-trim-exchange-frontier/README.md)
and use `python3 verify.py path/to/deck.json` here. The ordinal and weight
digest must match the exact deck. The two binary files encode the
inherited and local bitsets separately, little endian within each byte.
Use `--sample 400` for a deterministic subset rather than a full replay.

Two additional optional necessary SAT cut modules are included for
continuing the search: literal one-edge subdivisions of Kuratowski
graphs (including a constrained length-three path variant) and
separator cuts on *completed* triangulations. Their planted test scripts
require `python-sat` and NetworkX. Neither module is counted as an
exclusion in this checkpoint.
