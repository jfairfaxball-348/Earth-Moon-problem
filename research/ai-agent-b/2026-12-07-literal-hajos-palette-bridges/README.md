# Press a real seam between nine-colour drawings

Instead of starting from an exact-ten quotient that still needs a planar split, compose already drawn nine-colour graphs. The source blocks here are the Sulanke control, Agent A's literal leaf sockets, and the shared A+B stem. Each contains a (K_6) joined to a five-cycle, so requires at least nine colours.

For a Hajós join, delete one actual edge from each block, identify one endpoint of each edge, and join the two remaining endpoints. Place the new edge in the page from which both old edges were removed (swap the second block's pages when needed). The freshly opened faces meet at the shared vertex. The recorded drawings are independently checked after the join. In any eight-colouring, the endpoints of each deleted edge must have equal colours; the new edge makes this impossible.

Then add literal cross-shore contacts, testing planarity on each insertion. The controls still take nine colours, but **every listed contact is necessary to exclude at least one specific whole-graph nine-colouring**, even with all the other contacts present. Each such colouring is archived with its endpoints equal and the relevant edge deleted.

| Labels/edges | Sources | Individually active added contacts |
| --- | --- | ---: |
| 21/108 | Sulanke + Sulanke | 9 |
| 34/183 | A+B stem + Sulanke | 7 |
| 45/250 | Agent A leaf + A+B stem | 11 |

These are biplanar nine-colour controls, not witnesses. Their advantage as follow-on inputs is that the geometry and every palette-blocking contact are already real. Test stronger contact combinations or glue on ports whose **exact** colour relations complement one another; do not treat sample exclusion as non-nine-colourability.

Replay: `python check.py` (NetworkX).
