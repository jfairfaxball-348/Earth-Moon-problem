# Mounted paired-palette gates on quiet roots

The four biplanar graphs here mount literal two-pair NAND receivers on existing bodies. The single-receiver examples have 37/179 and 45/213 vertices/edges. Both 77/363 examples simultaneously mount two receivers. They came from standard 29-, 37-, and 61-vertex doubly-quiet rank-nine donors; gate growth uses actual root pairs often disconnected on both pages, and seeks old colourings with two same-colour pairs whose light ends are adjacent. It checks the entire resulting planar page, not only local faces. Every graph still admits nine colours.

For a receiver (R=K_8), each vertex contacts one member of each of ((x,a),(y,b)), and the incidence types include all-heavy and both single flips. A literal (ab) edge makes the light hues distinct. If both pairs match in nine colours, every vertex of the eight-clique loses the same two colours. Conversely, as a receiver by itself it does not forbid any other admissible port colouring: each list has at least seven colours, and Hall could fail only if all lists are the same seven-set; the single flips then force both pair equalities.

The first receiver does not consume every useful mounting root: both larger certificates place another full receiver while preserving the first. The smaller chart is a useful compact control. The next test is to enumerate feasible clauses on a single body, check if their conjunction can even exclude all nine-colourings, then require simultaneous planarity only where that joint obstruction survives. A set of blocked sample words is not a lower-bound certificate.

Run `python verify.py` in this directory. It checks both planar rotations, the literal interface, and an explicit proper nine-colouring.
