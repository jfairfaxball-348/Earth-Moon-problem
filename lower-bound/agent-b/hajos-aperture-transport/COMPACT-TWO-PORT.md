# A compact native two-port inequality budget

The linked readers in [A #1469](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1469) do not need the middle tap to rule out both port pairs differing. Give both adjacent readers the same eight contacts: the six guards and the two path endpoints. In a nine-word, if all these taps differ, each reader gets the same singleton list and the comparison is impossible. If either port pair agrees, each reader has at least two choices. Dropping the three interior path sites leaves **K10 with two disjoint edges missing**, whose two nonedges are the ports.

The nine-site restriction of A's omission-7 drawing accommodates the last reader **without changing any old page ownership**. The compact core has **10 sites, 43 edges, pages 21+22** and an explicit eight-word. A class can contain two sites only if those sites are exactly one of the missing pairs. Hence the exact number of required colours with prescribed port equality flags is

```
8 + [first port differs] + [second port differs].
```

This is a native paired inequality budget, not a priority claim about the underlying classical graph. The appended **11/50** chart adds a real seven-tap path endpoint to the six guards and one rim endpoint. It remains eight-chromatic and has precisely the same port relation for eight or nine hues (the new site always has a choice). All returned path-end attachments in the 14 sampled old splits admitted a first end in 142 drawings; none admitted the opposite end as well under those fixed page assignments. This does not decide the full 13-site graph. A third independent missing pair in K11 would give a stronger compact relation, but no split is claimed.

```
python replay-two-port-core.py two-port-core-10.json extended-two-port-core-11.json
```

## Two gates sharing a port need more than one extra shared label

Adding a missing port chord to the compact core gives a literal K9. In each page of any biplanar split, the endpoints of that port are connected: if disconnected, the chord can be added on that page. Thus two gates sharing only one port already conflict by an outside return path.

The same is true when the copies share exactly the two port labels u,v and **one additional label z**. In each page of each gate, every u–v path must go through z, or it restores the port chord inside the other gate. In particular every private site x sends its two edges to u and v to opposite pages. If the private sites were not all oriented the same way, the graph on the seven private sites, which is complete apart from at most one edge, would have an edge across the two orientation classes. In either page that edge connects u to v without z, impossible. Thus one page of each gate has u adjacent to all private sites while v has just its pendant edge v–z; on the other page the roles reverse. The orientations agree between gates, because the shared edges u–z and v–z have single page ownership. In the page with v pendant, the second gate supplies a u–z path with interiors outside the first gate (it cannot use the pendant v). Use that path to add u–z inside the first gate on this page. Its pendant edge v–z may be drawn beside the new edge, allowing u–v to be added without a crossing. This restores K9, a contradiction.

This rules out propagating the compact gate by successively gluing only a common port or a port and a single guard. It does not exclude sharing two or more extra sites. This is a specialization of the forced-pair/exterior-return barrier; it explains why native small gates alone do not yet give a palette circuit.
