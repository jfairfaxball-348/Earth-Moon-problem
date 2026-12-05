# Universal-clique joins of subdivided (K_4) rims

This entry studies the complete join of a nonempty vertex clique
and the direct clique-bank expansion of a single subdivided
(K_4). Rim banks are nonempty; edges between adjacent rim banks
are complete and there are no other rim edges. The subdivision
paths are not restricted to a fixed length in the claim.

**Every remaining case reduces to three ordinary graphs.**
An apex clique of size at least two cannot yield a biplanar
graph requiring ten colours in this family. With an apex clique
of size one, the only geometries left open in this checkpoint
are the earlier 24-vertex lead 0 and the two labelled
26-vertex, 142-edge graphs K0 and K5 in the archive.
No Earth–Moon witness is claimed.

Follow-on: the [exhaustive two-fill checkpoint](../2026-12-05-apex-k4-two-fill/README.md) rules out K0 and K5, leaving only lead 0 in this family.

## Finite reduction

Let (a) be the apex size and (q=9-a) the number of available
rim colours. Adjacent rim banks have total size at most (8-a),
since a biplanar graph contains no (K_9). Thus (age7) is
impossible for any of these rims. For (1le ale6), use the
[apex series–parallel argument](../2026-12-05-apex-series-parallel/README.md)
on any rim obtained by breaking one of the six threads, or
by deleting a branch bank. This gives two reductions:

1. If an internal or branch bank and all its rim neighbours
   have total size at most (q), first colour the remainder
   and then greedily restore that bank.
2. Track the possible palette intersection of two thread
   endpoints by the elementary path interval recurrence.
   The finite recurrence reaches the full endpoint interval
   at length (q-1) and is stationary there, for every
   allowed weight and apex size. Any thread whose interval is
   already full can be broken while colouring the rest and
   restored afterwards.

For the remaining six bounded threads, the replay checks
each profile of endpoint intersection intervals and whether
the threads are direct edges. The four-terminal check is
integral: it enumerates actual subsets of the (q)-colour
palette, not a relaxation. Permutation of the four branch
labels lets us use nondecreasing branch weights.

There are 165,920 tested profiles. Of these, 153,065 admit
a rim colouring with (q) colours. A profile that does not is
screened by clique and Euler bounds. Concretely, for a fixed
branch subset the code minimizes the graph's Euler slack over
selected internal banks of each thread by a two-state dynamic
program. It first uses the worst cost across the entire profile
and then checks any remaining literal thread choices. A
triangle-free check discards all within-bank edges and deletes
enough direct branch joins to break every remaining quotient
triangle. The palette bound for rim cycles is applied with
the apex present, even if other rim edges are discarded.

## Literal frontier

63 labelled shapes reached the final graph screening. Two
contain a literal (K_9), one with apex size one and one with
apex size two. The other 61 shapes, all with one universal
vertex, give exactly **19** isomorphism classes. Of these:

- 13 have explicit triangle-free subgraphs violating (mle4n-8).
- One more is a saturated 26-vertex, 144-edge graph. Its
  necessary two-triangulation face model is infeasible.
- Two duplicate earlier [one-fill exclusions](../2026-12-05-one-fill/README.md).
- Three have open geometry. The archive includes the labelled
  edges and a proper ten-colouring for each class.

The scope is only direct complete joins on subdivided (K_4)
rims. Partial joins, other rims and arbitrary graphs with
universal vertices are not covered.

## Replay

Run the following from this directory:

```sh
python3 -m pip install networkx python-sat
g++ -O3 -std=c++17 palette_patterns.cpp -o palette_patterns
python3 profile_engine.py --binary ./palette_patterns --out replay --seconds 180
python3 verify_frontier.py replay/status.json frontier.json.gz
```

The first replay phase recreates the full finite catalogue
and the second compares every shape against the labelled
frontier and checks the fresh geometry certificates. The two
prior one-fill matches can be replayed in the sibling checkpoint.

Follow-on: the [final one-red/two-blue checkpoint](../2026-12-05-apex-k4-one-two-fill/README.md) closes the remaining mode and completes the exclusion for this construction family.
