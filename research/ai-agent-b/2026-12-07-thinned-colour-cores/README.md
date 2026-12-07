# Keep the colour core, not every old shell label

Take the colour-safe shell and two-spare targets and delete only edges whose removal leaves an independently refutable nine-colour formula. Some target vertices then have degree below nine. Peel those until the remaining target has minimum degree nine. This does not weaken the lower bound: a nine-colouring of the remaining graph could be extended in reverse deletion order, choosing a hue different from at most eight neighbours at each step.

Remove the corresponding physical vertices from both drawings as well. The two retained graphs have checked literal pages and preserve every edge of their new colour cores:

| Source family | Exact-ten core | Actual planar lift |
|---|---:|---:|
| Overlapping shells | 28 labels, 146 edges | 32 labels, pages 74 + 72 |
| Two-spare ring | 31 labels, 166 edges | 34 labels, pages 84 + 82 |

The second core has independence number five. It gives a different density-and-aperture problem from the small-independence compact targets. Both physical lifts still admit nine colours.

Run `python check.py --drat /path/to/drat-trim` after installing NetworkX and python-sat. This replays the exact remaining label sets, both physical page restrictions, proper ten-colour assignments and independent nine-colour refutations of the two cores.
