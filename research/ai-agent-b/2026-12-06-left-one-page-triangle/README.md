# The left terminal piece also allows one new page triangle

Keep the same 19-label, 95-edge unexposed left piece and ask for a proper nine-colouring with different colours at 7 and 8. Allow arbitrary planar page assignment and re-embedding of the old graph. The sum of the numbers of triangles in the two graphs induced by the new vertices on their respective pages may be **at most one**. There is no bound on the number of new labels. This strengthens the [triangle-free-on-each-page extension](../2026-12-06-left-all-triangle-free-page-growth/README.md).

## At most eight labels, with tight lists

As in the [component-corrected old-face bound](../2026-12-06-left-triangle-free-page-growth/README.md), peel new vertices of degree at most eight. Use r for remaining new labels, e for the sum of their full degree excesses above nine, d for the old page component excess, h for the old nontriangular face count, and c for the sum of the component counts of the new-induced pages. The same proof now gives

    r + max(h,c) + e <= 7 + d + 1.

The e term follows by counting the extra incidences; the additional one on the right allows the one bounded new-only triangle to contribute no face excess. A single triangle can bound at most one bounded face in its disk chart. As before d≤2 and c≥2. The [six-label theorem](../2026-12-06-six-label-unexposed-left/README.md) covers r≤6. At r=8 we must have d=2,c=2,e=0. At r=7,e=1 we must have d=2,c=2. At r=7,e=0 we have either c=2 or d=2,c=3, and d≥1.

A new component uses a single old face on its page. The sum of old face excesses is 7−3d, and there are at most d old isolated labels. The entire old contact pool therefore has at most 3c+7−2d labels. This is at most 12 in all residual cases, and at most nine in the e=1 case.

The literal palette bank includes, for each old label, a different-terminal palette in which that label has a singleton colour class. Thus any proper subset of the old labels omits a common available colour for all new vertices. We also verify that for each old pool of at most nine labels one old palette leaves **two** common colours available. The checker validates all palettes and 1,600 explicit terminal-pair automorphisms, then marks unions of colour classes and takes subset maxima on the 19-label set. It certifies all 92,378 nine-label pools; smaller pools inherit coverage.

    g++ -O3 -std=c++20 reserve.cpp -o /tmp/left-reserves
    python palette_input.py ../2026-12-06-six-label-unexposed-left/evidence.json | /tmp/left-reserves

## No full degree excess

Every new inherited list has size at least its degree in the new union H. By [degree-choosability](https://www.renyi.hu/~p_erdos/1980-07.pdf#page=19), failure requires a Gallai tree, since at least one new page is connected. In any block, a page loses no connection between its block vertices by restricting to the block, if they were connected on that page at all: a path leaving and re-entering at different vertices contradicts the block-cut tree. Over all blocks, the excess page component count adds by gluing at cut vertices. Thus if c=2 every block has two connected page restrictions, requiring at least 2(s−1) edges on s labels. If c=3 exactly one block can instead have one disconnected page with two components; it needs at least 2s−3 edges.

A K6 is impossible: the number of nonmonochromatic triples in any two-edge-colouring is half the sum over vertices of the product of their two colour degrees. On K6 each product is at most six, so at least two of its twenty triples are monochromatic. Hence every two-page-connected Gallai block is K4 or K5. The exceptional block with one extra component can also be K2 or K3, since a larger odd cycle cannot meet 2s−3. Summing block sizes minus one leaves just two blocks: K4 and K4, K4 and K5, or K3 and K5.

Choose an old palette supplying a common reserve colour. At the cut vertex the list size is at least the sum of the two peripheral clique orders. Fixing a colour there can make a peripheral clique of order m fail only if all its old lists are identical exact m-sets containing the chosen colour, by Hall after deletion of that colour. Every nonempty forbidden set thus contains the common reserve. The two forbidden sets overlap, so at least one cut colour remains.

## One unit of full degree excess

Here r=7, both pages are connected, and only one vertex v may have a list one short of its new degree. Use the two common reserves. If H has a cut vertex, both page-connected blocks must have at least four labels; at seven the only form is two K4 blocks meeting at the cut. If v is the cut, its at least five colours beat two forbidden triples that overlap in the two reserves. If v is peripheral with an exact two-list, it has exactly the two reserves. Choose a cut colour outside that pair. Its arm then forbids at most one further colour (only if its other lists both equal that pair plus the forbidden colour). The other arm forbids at most three colours. At most six were counted before overlaps, but that opposite triple, if present, contains the reserve pair, so at most four distinct colours are forbidden. The cut has at least six choices.

If H is 2-connected, H−v is connected. Precolour v with any available colour. The remaining lists meet the degrees in H−v and still have a common colour, since at most one reserve was removed. If H−v is not a Gallai tree it extends by degree-choosability. In a Gallai tree on six labels, the only two-block options are K5 plus a bridge, C5 plus a bridge, or K4 plus K3. A clique or bridge leaf block forbids at most its degree share at the cut, and if it attains that number its forbidden set contains the common colour (the same Hall argument). A C5 leaf block forbids at most two cut colours: a failed choice must propagate a singleton through the other four lists. If two cut choices fail, both propagations force every list along the path to be that same pair, which includes the common colour. Thus with two blocks the cut can be coloured because the full forbidden sets overlap.

Three or more blocks can only be K4 plus two bridges (eight edges), K3 plus K3 plus a bridge (seven edges), K3 plus three bridges (six edges), or a tree. A tree is impossible: H has at least twelve edges from its two connected pages, and v can have at most six. In the three other cases respectively, choose a bridge leaf, any leaf, and any leaf. Each has a noncut vertex u adjacent to v, since H was 2-connected. Their degrees in H are at most 2, 3, and 3 respectively. The degree of v is at least 4, 5, and 6 respectively by subtracting the displayed edge counts from twelve. Thus the list at v is larger than the degree of u in H. If u has more colours than its degree, any precolour at v leaves a strict list at u; otherwise choose a colour outside u's list. A connected graph with degree-sized lists and one strict list colours greedily with that strict vertex last. This finally extends over H−v and all peeled labels.

The result still does not treat unrestricted monochromatic new triangles, exposed terminals, or the whole Earth–Moon conjecture.
