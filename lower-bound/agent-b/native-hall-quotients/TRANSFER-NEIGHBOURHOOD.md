# Exact local docking check by obstruction branching

If a current page is nonplanar, take a Kuratowski subdivision entirely
inside it. Every planar partition reachable by transfers must move at
least one edge of that subdivision away from the page. Branch on those
edges, rather than branching on every edge of the graph.

More precisely, along the search use each transferred edge at most once.
Given a target partition within the radius, follow only edges on which
the current state still differs from that target. The target cannot
leave the subdivision intact, so at least one available branch continues
toward it, and the Hamming distance to the target decreases by one.
This proves completeness within the transfer radius. Marked fixed
edges cannot be moved. A final split is checked directly on the
same labels; a negative answer outside the radius is not implied.

On B #1428's critical-donor path, restoring comparison **37–38** fails
in either page after **every set of at most two transfers** from the
archived path partition. This includes donor edges and receiver taps.
The failure is scoped to neighbourhoods of that drawing, not to the
40/220 graph in all drawings. Co-designing the comparison triangle
and tap rows remains open.

Replay (NetworkX):

```sh
python replay-transfer-neighbourhood.py critical-bridge-subdivision.json 37 38 2
```

Independent A #1429 cross-replay at
`9b5fb6ccd79bbeb98dd28ed89369ce8dd0a4c54c`: its **34/176 [90+86]**
fan triangle really does close with one spoke transfer. NetworkX
checked both literal pages and K8 exclusion independently; A's
Python checker independently replayed the 875 refined whole-graph
nine-words and all three kinds of Hall failure. This positive
completion on the fan is a comparison control, not a completion of
the different critical-donor construction.
