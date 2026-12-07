# Four distinct hues on a literal matching

Agent A's 15/76 drawing in the 07:40 shared log has adjacent guards 11 and 12 and adjacent centres 13 and 14. The intact eleven-label donor forces the four terminal hues to be distinct even though the four cross edges are absent.

There are two literal **15/74** drawings: remove either both 8-to-guard edges or both 8-to-centre edges. Each remaining graph has pages **37 + 37** and the inherited proper-nine word. For any guard–centre pair, their combined neighbourhoods still cover every donor label. If they had the same hue, the donor would miss that hue, contradicting its nine-colour floor. The two literal terminal edges force the other two comparisons. These are fully drawn palette modules, with no split labels.

Adding a six-clique joined to all four terminals gives the two exact-ten graphs on **21 vertices and 113 edges** recorded here. Their ten-words are checked; a nine-word would leave only five colours for the six-clique. Both pass the induced Euler bound, but **neither can be drawn in two planar layers**. Any two-sheet split would have a 57-edge triangulated sheet. Deleting the four terminals disconnects the donor and clique. In a planar triangulation, the boundary modulo two of the faces touching one component away from the separator is a nonempty even-degree subgraph of the separator: edges incident with that component cancel, and no face incident with the other component belongs to the set. Thus the separator contains a cycle. Here it is just a matching.

The drawing consequence is constructive: keep the four-hue condition, but replace a direct six-core contact by a donor hue transversal, or give the outer connector a different boundary. A five-clique joined to the four terminals already uses nine hues and leaves room for a sixth vertex to meet those hues by another route.

Replay with NetworkX:

```sh
python audit.py target-21-113-*.json
```
