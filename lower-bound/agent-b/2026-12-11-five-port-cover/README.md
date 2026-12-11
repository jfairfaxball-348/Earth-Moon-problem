# Five ports on one old donor, with real internal comparisons

This grows the [one-body virtual square](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/931) without mounting another donor. A third port can read the six-site side of the old neighbourhood split. The result is a native **16/78** graph (39+39). Each of the three ports on that side differs from each of the two on the opposite side: equality across the split would remove a colour from the old nine-chromatic body. All ten equality partitions within the two sides occur.

Real edges now give two useful native upgrades:

- **16/80 (41+39):** one edge within each part, so the four marked endpoints must have four different colours. The fifth port remains available as a reader.
- **16/81 (41+40):** a real two-edge path on the three-port side and a real edge on the two-port side. Under nine colours, the five ports use either four or five colours, according as the ends of that path agree or differ. Each possibility has an explicit proper colouring.

These are genuine three- and four-colour boundary constraints, not independent virtual edges that still have to be placed. The third literal edge that would make a triangle on the three-port side is not a viable closure: those ports all see an actual six-clique, so that triangle would create a literal K9. The remaining equality is a target for a different conditional reader or a genuine overlapping mount.

Replay all rotations and boundary words with `python -S verify.py`.
