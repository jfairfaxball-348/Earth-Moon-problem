# Protected tips: exact mate reduction and unequal native supports

Let P be a clique of r protected tips in a graph, and H the graph after deleting P. For each tip p suppose its non-neighbours S(p) in H form a clique. The colour class of p in any colouring can then contain at most one old vertex, its mate, from S(p). The tips have distinct colours and their old mates are distinct. Conversely any such choice of mates can be made into r distinct colour classes, and all other vertices can be coloured separately. Thus

`chi(G) = r + min_M chi(H - R(M))`,

where M ranges over matchings of the bipartite graph with left side P and edges from p to S(p), and R(M) is the set of matched old vertices. It suffices to consider maximum matchings: augmenting a matching keeps every already matched old vertex matched, and deleting more old vertices cannot increase their chromatic number. This argument uses no geometric assumption. It separates the exact chromatic test from building the two actual layers.

For two adjacent tips whose edge is held from the start, allowing the tips to share a colour after deleting that edge uses one class. This class may contain a single old mate in the intersection of their non-neighbour cliques, or none. A proper nine-word of this kind is kept in both controls.

## Two live native geometries, not ten-colour witnesses

- **Equal support:** two 75-edge triangulations on 27 sites, both tips missing the same genuine six-clique. Exactly 14 of the 15 unordered maximum-matching mate pairs can occur in a 9-colouring. The pair {2,4} is forbidden because deleting it from the old body leaves the literal K8 on 3,5,6,7,11,14,23,25. All permitted modes were independently checked by exact residual seven-colouring.
- **Unequal support:** two 75-edge triangulations on 27 sites, with non-neighbour cliques {2,3,4,5,6,7} and {2,3,4,5,6,8}. All 21 unordered mate pairs currently permit seven colours in the residual old body. This is a physically drawn starting geometry with distinct entrances, not an improvement in the chromatic lower bound.

A literal K8 avoiding a proposed mate pair is one easy geometric-colour certificate against that mode. It does not forbid other choices. The next positive test is to co-draw more than one blocking pocket or use a clique-free eight-colour obstruction in the residual, not to count individual missing edges. Larger orders and different support sizes are allowed by the reduction.

Run `python replay.py` with the standard library. This checks both actual rotation systems, the two words, and the entire exact mate profile for both graphs.
