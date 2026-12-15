# Exhaustion and replay of the two-plus-two case

This is the finite part of the [five-join theorem for this split](README.md). All indices are zero-based. An overlap row is a representative after the stated reductions, not a count of all labellings or all construction histories.

## Arm generation

Use the **left** side of the [earlier one-plus-two enumeration](../2026-12-13-hajos-four/README.md#complete-enumeration) on both sides. [arms.cpp](arms.cpp) runs the original generator directly. At each full two-join node a shorter constructible subgraph would contradict substitution. The one-join prefix is therefore $F_t$ for $0\le t\le7$, with missing marks $01,02$ and bridge $12$. Write the full projection as
$$
 A=(F_t-xb)\cup(Y-xc)\cup\{bc\}.
$$
Here $Y$ is a ten-clique. In particular $b$ is absent from $Y$ and $xc$ is absent from $F_t$, since otherwise a full child survives. Try both directions of every cut in the prefix, every permitted $c$ including a fresh site and every reuse subset for the other eight sites. Mark an oriented edge $ra$ and a different unordered edge $e=pq$ of $A$. Both nine-cliques of $Y-xc$ must be hit and the prefix must lose at least two edges. Fresh labels are consecutive. The inherited twin reductions fix one member at a time for individual labels and use counts per class for subsets.

The old tests include Euler, nine-cliques, [split terminals](../../agent-b/2026-12-10-split-terminal-square/README.md), the [seven-clique with three common neighbours](../../../upper-bound/agent-4/SMALL_BIPLANAR_OBSTRUCTIONS_AND_FIRST_STAGE.md), [frame intersections](../2026-12-13-hajos-four/STARS.md), seal intersections, [exterior identifications](../2026-12-13-hajos-four/README.md#reduction-and-a-further-use-of-sealing) and shorter subgraphs. The counts again run from 730,642 after the initial hit and nine-clique tests to 347,868, 30,322, 26,001 and finally **11,190**. All have order at most 24 and deficit at most eight, checked at runtime.

Each line gives graph6 of the arm followed by $r,a,p,q,t,x,b,c$ and the site mask of $Y$. [check.py](check.py) independently recomputes every such graph and both levels of its full projection. In [match.cpp](match.cpp), colour refinement gives tentative orders for both orientations of $e$. Coalesce equal strings of the entire reordered adjacency graph and the four marked positions. Every skip also checks the full bijection, all adjacencies and the marked sites, allowing only reversal of $e$. This leaves 3,412 representatives. No completeness of the refinement as an isomorphism test is needed. A different witness for an identical marked arm suffices. The new witness still constructs that full parent, and any substitution or restored mark detected in it would still give a shorter subgraph.

## Matching

For arms of orders $n_L,n_R$ and deficits $d_L,d_R$, choose equal-size overlap subsets of size $k$ containing the root and both ends of $e$. The order of the final graph is $N=n_L+n_R-k$. The common seal gives $4\le k\le24$, so $N\le44$. The inherited support tests require four selected sites from each seal of $e$ and three from each seal of the mark when its tail is off $e$. The latter ensures the bridge will survive. Order the arms by decreasing deficit, breaking ties by index. Equal indices permit all subset pairs. The tails are distinguished from all free twins.

If $l,j$ count the induced arm edges on the two subsets, a biplanar union needs at least
$$
M=6k-12-d_L-d_R
$$
duplicate edges, by subtracting the Euler budgets. Thus $l,j\ge M$. The array indexed by the nonnegative part of $6k-12-l-d_L$ enforces this when choosing the opposite deficit, and likewise on the right. Increment $M$ if both tails are private, since the bridge then costs one. If $b$ right edges have no left counterpart, duplicates number $j-b$ and there are $l-j+b$ unpaired left edges. The union and the two induced arm budgets imply
$$
 b\le\min(j-M,\ d_L,\ j-l+d_R).
$$
Charge each discrepancy when its second endpoint is mapped. The excess of one remaining neighbour count over the other is a lower bound on additional discrepancies at a candidate pair.

Before matching, a forbidden-pair mask records the seals, older marks and any single addition already violating the Euler or local obstruction tests on the arm. The latter are monotone obstructions to any containing split. The primary traversal also uses the eight-site rule for two frames on $e$. Match roots and try both directions of $e$, including coincidences with a root or tail. At the bridge check both possible restorations and reject coincident tails. **When the bridge is $e$ omit it from the split graph**, bypassing the two one-edge addition tests for that bridge. At completion fill all private sites with fresh labels, recompute the simple union, restore $e$ for the shorter-subgraph test, and check all required seals again in the split graph. A one-join subgraph in the full graph can be detected from two incident gaps, each with an eight-clique of common neighbours, and adjacent opposite tips.

The unmarked vertices in a twin class can be transposed without changing the marked graph. To match subsets, send each free source class to target classes in sorted order, using the next free member in each. Any bijection is equivalent to one of these by sorting the images inside each source class and permuting the unused target labels. This covers all matrices of class counts. Auxiliary structures may move under these permutations. Every resulting labelling must still be biplanar if the starting labelling was, and must pass the substitution tests for the fixed witness.

[The reverse traversal](audit.hpp) enumerates omissions from high labels, checks the actual transpositions, exchanges source and target, assigns classes in decreasing degree order and takes the largest free target labels. It checks the bridge late, uses the weaker discrepancy bounds in each direction separately, and omits the explicit eight-site pretest. Both paths share arm generation and the final predicate. A third pass also disables the one-edge lookahead. [wide.py](wide.py) changes only the inherited adjacency capacity in a private translation unit, from 40 sites to 48.

| Milestone | Primary | Reverse | Reverse without lookahead |
| --- | ---: | ---: | ---: |
| Candidate subset pairs | 7,995,718 | 7,995,718 | 7,995,718 |
| Root and endpoint assignments passing initial tests | 9,257,218 | 10,300,155 | 10,309,641 |
| Completed maps before final tests | 199,906 | 400,789 | 538,240 |
| Within all three edge budgets | 165,477 | 170,932 | 241,852 |
| Through local filters | 57,788 | 57,788 | 57,788 |
| Through exterior tests | 5,843 | 5,843 | 5,843 |

[coverage.csv](coverage.csv) includes both main traversals for all 735 cells $4\le k\le24,10\le N\le44$, including zeros. Residual counts for increasing $k$ are 0, 44, 14, 0, 54, 595, 1029, 1701, 1272, 340, 117, 76, 74, 267, 133, 74, 26, 17, 8, 2, 0. Residual orders range from 17 to 39. [rows.txt](rows.txt) gives graph6 of $G$, both indices into the original arm list, $k$ and the full label map of the second arm. There are **11** bridge deletions in each traversal.

## Verification

[replay.py](replay.py) reconstructs both full children and the final graph, checks edge differences, and lifts every twin-quotient isomorphism to a checked bijection on the original vertices. [audit.py](audit.py) separately uses full-graph VF2++ with degree and rank in each twin class as labels. These ranks are permissible because an isomorphism can be composed with transpositions in the target to match ranks. The checker compares every neighbourhood and requires exactly the same first representatives as the certificate replay. It also finds a separate full marked isomorphism for every one of the 7,778 arm skips recorded by the reverse matcher, ranking twins only within identical marked roles. Both traversals give the same multiset of order, overlap and unmarked graph type. The reverse pass without lookahead gave byte-identical output to ordinary reverse. The local solver ledger check covered 1,469 entries and 423 queue inputs of eligible order and edge count. No isomorphic input was found there. The ledger is not needed for the theorem.

The 2,416 first representatives in [methods.csv](methods.csv) give proof choices. Every hint is checked. For the 52 old types verify an actual permutation to a [four-join residual](../2026-12-14-hajos-overlap/residuals.txt) already excluded by that theorem. The 649 structural cases are 598 [frame deficits](../2026-12-13-hajos-leaf/DEFICIT.md), seven [locked contacts at deficit two](../2026-12-13-hajos-four/CONTACTS.md), 32 exterior completions, one common-neighbour bound, four face counts and seven [double separations](DOUBLE.md). For the latter the checker verifies 9,642 distinct [subdivision certificates](subdivisions.json.gz) including the failed completions, hinge additions and all gluing tests. A mask uses bit $b(b-1)/2+a$ for $a<b$. Suppression must leave the full simple $K_5$ or $K_{3,3}$.

| Necessary formula | Types | Traces |
| --- | ---: | ---: |
| Exterior cuts | 657 | 657 |
| Cuts and triangular faces | 1,012 | 1,012 |
| Connectivity after a pair is removed | 5 | 5 |
| Neighbour connectivity | 31 | 31 |
| Two designated quadrilaterals | 1 | 1 |
| Four contacts at deficit three | 8 | 16 |
| Four bridges on row 2380 | 1 | 3 |
| Total | 1,715 | 1,725 |

Every formula starts with a Boolean variable for each edge in sorted order. The [earlier cut clauses](../2026-12-13-hajos-parents/README.md#necessary-formulas) separately disconnect the tips of every recorded seal after deleting its internal support on each layer. At deficit zero every layer triangulates. At deficit one one layer lacks one edge of a triangulation. Thus all edges need two triangular face incidences except up to four edges missing one each around a quadrilateral on one layer. Every missing incidence at a vertex needs another there. Minimum layer degrees are three and at least two respectively. A selected triangle must be monochromatic. Layer exchange can fix a first edge when no other orientation is prescribed. Lexicographic ordering of colours to fixed neighbours of free twins can always be achieved by permuting the twins. The conditions used for the extra constraints hold for every biplanar split, including after such a permutation.

[Connectivity clauses](constraints.py) use successive elimination. A new fill edge must already have existed or run through the eliminated vertex. At removal every vertex except the last needs an exit. A connected graph admits these choices by performing all possible fills. At deficit zero we use 3-connectivity for pairs of the three highest-degree sites. For a link, active vertices are the neighbours **on the tested layer**. A base edge requires both endpoints active and the edge on that layer. An active site needs an exit only if another active site remains. Even at deficit one the cyclic link in a completing triangulation loses at most one vertex or one edge and stays connected. The hint specifies how many sites to test.

[The face and four-bridge arguments](GEOMETRY.md) explain the last special formulas. For ordinary locked contacts [contacts.py](contacts.py) relabels the frame, checks the lock and uses the [four-contact equality](../2026-12-13-hajos-four/CONTACTS.md) and [negative exterior connectivity](../2026-12-13-hajos-leaf/DEFICIT.md#an-extra-constraint-when-there-is-a-locked-bridge). Positive is the bridge layer. Try both possible tips, exempting their respective contact triangles from the face counts and colour agreement. Check separation on positive and connectivity after removing any one contact on either layer. The cone lemma is replayed. No common rotation is imposed anywhere.

The six proof archives are grouped by the thousands digit of the representative row. Each stores the SHA-256 of regenerated DIMACS and a DRAT trace. The inherited [proof checker](../2026-12-13-hajos-four/proofs.py) requires an exact digest match, the final empty clause, a verified drat-trim result and equality of the expected and supplied proof keys. A time limit, a satisfying assignment to a relaxation or an unchecked refutation proves nothing. Exploratory limits were superseded by these structural exclusions and checked proofs.

## Replay

Use C++20, Python with NetworkX, and [drat-trim](https://github.com/marijnheule/drat-trim). Keep assertions enabled. The local runs used GCC 15.2, Python 3.14.4, NetworkX 3.7 and drat-trim at `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`. No SAT solver is needed to verify the archives. From this directory in a POSIX shell with DRAT_TRIM set to the executable path, run

```sh
set -eu
work=$(mktemp -d)
python3 wide.py "$work/wide.hpp"
g++ -std=c++20 -O3 arms.cpp -o "$work/arms"
g++ -std=c++20 -O3 -iquote "$work" match.cpp -o "$work/run"
g++ -std=c++20 -O3 -iquote "$work" -DAUDIT match.cpp -o "$work/reverse"
"$work/arms" > "$work/data"
"$work/run" > "$work/rows" 2> "$work/rc"
cmp rows.txt "$work/rows"
"$work/reverse" > "$work/reversed" 2> "$work/revc"
python3 audit.py "$work/data" "$work/reversed" "$work/rc" "$work/revc"
python3 replay.py "$DRAT_TRIM" "$work/data"
python3 ../2026-12-14-hajos-overlap/certify.py "$DRAT_TRIM"
```

For the additional audit compile the reverse matcher with `-DSIMPLE` too and compare its stdout with the reverse output. The arm generator, forward matcher and this additional audit passed with `-fsanitize=undefined -fno-sanitize-recover`. The local builds added `-march=native`. The optional `--queue` argument on audit.py takes the local solver queue with extra inputs. Use `--block 0` through `--block 5` on replay.py to check individual archives. The separate generation options `double.py --generate` and `replay.py --generate` replace the corresponding archives. The latter uses PySAT Glucose4 (tested with python-sat 1.9.dev24) with a 250,000 conflict limit per job. A failed generation is UNKNOWN. The NetworkX hash warning for the old triangulation generator has no bearing on the explicit permutation checks.
