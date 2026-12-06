# A threaded wheel needs at least four essential spokes

A full clique expansion of a subdivided wheel cannot
give a biplanar graph requiring ten colours unless its
nine-colour terminal problem has at least four essential
spokes. Here a spoke is essential when its interval
of possible terminal overlap is smaller than the full
overlap interval permitted by its two bank sizes.
An empty spoke interval would itself be a path
obstruction, already excluded by biplanarity.

Delete the internal banks of each loose spoke, leaving
the hub and rim. The surviving graph admits a proper
nine-colouring if and only if the original does: any
pair of palettes on the loose terminals extends along
the corresponding spoke. The retained graph is a
subgraph of the original, so it must also be biplanar.

With at most two retained spokes the quotient is
series–parallel. With exactly three, the hub and their
three attachment vertices are the four branches of
a K₄ subdivision. Its six threads are the three
spokes and three rim arcs. These cases fail by the
[series–parallel result](../2026-12-06-series-parallel-palette-paths/README.md)
and the [complete K₄-subdivision
audit](../2026-12-06-bounded-k4-palette-census/README.md).

A further necessary condition applies when four or
more essential spokes remain. Every rim path between
successive essential attachment points must itself
have a nontrivial terminal interval. If one is loose,
delete that rim path after removing loose spokes.
The surviving rim is now a path. It and its remaining
spokes are subdivisions of a subgraph of a fan, hence
series–parallel. A proper nine-colouring extends
first over the missing rim arc, then over the discarded
spokes. Again this excludes a witness.

The example archive checks fresh exact-ten abstract
threaded wheels. Each passed initial geometry gates
but has exactly three essential spokes and therefore
cannot be biplanar. It includes the literal ten palettes
and the exact hub overlap constraints excluding nine.

Run `python3 verify.py controls.json.gz` for the
standard-library replay. The argument does not exclude
wheels with four or more essential spokes and all
essential rim arcs, nor partially joined banks.
