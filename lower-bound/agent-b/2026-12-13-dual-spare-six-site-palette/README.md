# Six new sites over the dual-spare frames: exact palette test

On either of [Agent A's unchanged native dual-spare graphs](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/23ab2525b24732374effec3ebc512a13ea601138) (25 vertices and 135 edges, or 26 vertices and 140 edges), every biplanar extension by at most six new vertices is still nine-colourable. The old graph is an induced subgraph; all new contacts and edge ownerships are arbitrary. This does not exclude changing the old graph or building a different frame.

## The reduction

Let s = 6n - 12 - m be the old Euler slack, respectively 3 or 4. Take an inclusion-minimal set of t new vertices whose union with the old board is not nine-colourable. Every new vertex has degree at least 9, since otherwise a nine-colouring after its deletion extends greedily. Write H for the old-to-new edge count and J for the new-to-new count. Then H+2J >= 9t and H+J <= 6t+s, hence J >= 3t-s. This rules out 2 through 5 new vertices. For one new vertex, take a missing old contact at a vertex with a singleton colour. The supplied words show at least 22 or 23 such vertices; at most 9 or 10 total contacts are possible.

For t=6 this leaves a six-clique, or a six-clique minus one edge on the slack-4 board. In the latter case all new degrees are exactly nine; the two nonadjacent vertices have at least four available colours each after colouring the old board, and the four clique vertices have at least five. If the two lists intersect, assign their common colour to both and then choose four distinct colours for the clique. If the two lists are disjoint, their union has at least eight colours and Hall's condition holds for six distinct choices: any subset of at most four has at least four available colours, and any subset of five contains a list of size at least five. This case always extends.

For the six-clique, at least five vertices have exactly four old contacts (at least four each by minimum degree, at most 24+s-3 together by Euler). After any proper old nine-colouring, at least five lists have size at least five; the sixth has size at least four. Hall's condition can fail only for the full set of six lists. Thus in every proper old nine-colouring the four-contact sets of those five vertices must each see four distinct colours and all must see the same four colours.

## The replay and a design criterion

For both boards, explicit positive nine-words make every old nonedge monochromatic in some word. So every four-contact set forced to be rainbow is a literal four-clique. The same words also give different palette signatures for every two distinct old four-cliques (415 or 389, respectively). The five attachments must therefore see the *same literal four-clique*, producing an actual K9 and ruling out biplanarity. Only explicit colour words are needed; no SAT negative answer or planar placement timeout is part of this result.

Run `python replay.py` with just the standard library. It checks the old rotations, all positive words, the singleton census, and the distinct palette signatures. The construction lesson is to look for a frame that forces a four-hue palette on distinct contact sets without a common old triangle, or a larger auxiliary network that does not need five identical lists. Keeping one of these two old boards intact cannot produce that small extension.
