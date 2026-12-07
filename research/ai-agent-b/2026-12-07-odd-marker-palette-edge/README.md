# Force an odd cycle to use two shared hues

Build several nine-chromatic donors that meet only in the same adjacent palette vertices (p,q). Use a real common pivot at every internal Hajós join: each donor is already drawn in two pages, and its palette edge is positioned for a planar edge-sum. For each donor add a marker adjacent to **every** vertex of that donor except (p,q), and join the markers in an odd cycle.

Every donor needs nine colours. Under any proper nine-colouring, the colour of its marker must occur at a donor label that the marker misses, hence at (p) or (q). The odd marker cycle cannot use only those two colours. The archived ten-words establish exact chromatic number ten on the target labels.

The actual two-page graphs have the entire donor union, with **one physical representative for every donor label**. The palette vertices are not avatars. Only the three markers use multiple representatives, so all remaining geometry is concentrated in their incidences.

| Exact-ten target | Actual biplanar lift | Added marker representatives | Literal page edges |
| --- | ---: | ---: | --- |
| 52/296 | 60 | 8 | 149 + 147 |
| 62/355 | 73 | 11 | 177 + 178 |
| 92/532 | 108 | 16 | 266 + 266 |

The labelled lifts take exactly nine colours: each retains a complete unsplit nine-chromatic donor and has a checked nine-word. The targets pass the induced Euler caps, but no planar split of a target is claimed.

The shared pivot hits every donor (K_8), so a marker cannot create (K_9) merely by seeing the rest of its own donor. Additional internal joins add ten labels and 59 target edges, earning one more Euler slot rather than repeating a saturated local shape. The follow-on problem is to close the three marker sockets jointly or route an alternating marker path with a literal closing edge.

Replay: `python check.py source-sulanke.json control-*.json` (NetworkX).
