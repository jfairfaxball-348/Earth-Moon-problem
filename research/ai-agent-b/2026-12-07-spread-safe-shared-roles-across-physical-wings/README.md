# Spread the three safe shared labels across actual Q wings

The new graph has **425 vertices, 2,527 edges and exactly ten
colours**. It uses a native 20-label five-bank frame with **77
edges (41+36)** and a literal **85/409** exact-nine donor. The
two shared outputs and borrowed right label lie in three
separated K8-free additions. A single private reserve per row
hits every donor K8. Four extra actual reserve spokes in the
frame supply the missing triangle support; a two-spoke neutral
repair also removes the old weak Ore bridge in the donor.

The nine-colour argument still uses the actual K5 and K8:
they share at least four hues, only one can be borrowed, and
the true reserve excludes the other matching right hue in
each row. At least three distinct hues must therefore occur
at the two common outputs. The supplied ten-word is checked.

The exact graph has no weak edge, no detected induced Euler
violation, and no disjoint seven/eight two-wing obstruction
at any nonedge. Those are necessary tests, not a planar
partition. The whole graph currently has **no verified
two-layer split**; do not report a witness.

In smaller prototypes, simply appending more Q wings did not
repair an already overfull induced prefix with all three shared
roles concentrated there. Choosing them in well-separated actual
wings matters. Run `python check.py` with NetworkX. If desired,
compile the [accelerated induced-Euler screen](../2026-12-07-shrink-the-long-switches-to-one-real-guard/induced-euler.cpp)
and pass its executable as the first argument.
