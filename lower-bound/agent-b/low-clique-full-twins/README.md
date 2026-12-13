# Two universal twins over a low-clique alpha-two body

Consider a finite simple body D with independence number at most two, clique number at most six, and at least fifteen vertices. Add two distinct, nonadjacent vertices, both adjacent to all of D. This full-twin construction cannot be biplanar.

## The only candidate

Let n be the order of D and H its complement. The graph H is triangle-free and no independent set exceeds six. A vertex's neighbours in H form an independent set, so its degree is at most six and H has at most 3n edges. Therefore D has at least n(n−7)/2 edges. Biplanarity after adding the two twins would require at most 4n edges in D, by the Euler cap on n+2 labels minus the twins' 2n new edges. Thus n is at most fifteen. Equality forces n=15, 60 edges in D, and a six-regular H.

The graph H cannot be bipartite, since one side would have at least eight vertices. Let C be a shortest odd cycle, of length ℓ≥5. It has no chord. An outside vertex sees at most two sites on C: otherwise the cyclic gaps between successive neighbours are each at least two, and an odd gap is at most ℓ−4 and gives a shorter odd cycle through that outside vertex. Counting edges from C to the outside yields 4ℓ ≤ 2(15−ℓ), so ℓ=5, with exactly two neighbours on C for each outside vertex.

Group all vertices by their two neighbours on C; these are the two neighbours of one of its five cycle sites. Two groups can share edges only if their cycle sites are consecutive, since all other pairs of groups have a common cycle neighbour. Six-regularity requires the sum of the two adjacent group sizes at each group to be at least six. Adding all five inequalities gives equality, hence all five sizes are three and every consecutive join is complete. The complement D is therefore a cycle of five three-cliques with complete joins between consecutive cliques, up to relabelling.

## Checked geometry

The unique two-twin graph has 17 vertices and 90 edges. Both sheets of any split must be triangulations. The constructive model enforces both planar edge caps, minimum degree three, and actual triangular face incidence (each owned edge needs exactly two facial sides). It also forbids monochrome literal K5 and K3,3 subgraphs. Symmetry is safe: swap sheets so the first twin has at least eight spokes in sheet zero; sort the two apex-incidence bits within each old three-clique; and rotate the old cycle so its first cluster has a maximum count of the first twin's sheet-zero spokes. None of these conditions assumes a particular relative embedding.

Run `python verify_compact.py --checker /path/to/drat-trim` with PySAT. It regenerates the Boolean proof and runs the independent checker. The full trace was independently verified before recording this result; it is not checked in.

The low-clique assumption matters. The result does not exclude a genuinely different graph with unequal native supports.
