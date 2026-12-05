# Nine colours for biplanar clique-bank expansions of outerplanar and theta quotients

Take a simple graph Q, replace its vertex i by a nonempty clique
of size w_i, and replace each quotient edge by the complete join
of its two banks. A palette is a set of w_i distinct colours;
adjacent palettes must be disjoint. Colouring palettes is exactly
colouring the expanded graph. Throughout, suppose the expanded
graph is biplanar.

Adjacent weights sum to at most 8: the union is a clique and K9
has no decomposition into two planar graphs. Isolated banks also
have size at most 8. These are geometric restrictions, not
colouring hypotheses for arbitrary quotient graphs.

## Weighted odd cycle formula

Write a quotient cycle as C_{2s+1}. It has a k-colour palette
assignment iff adjacent weights sum to at most k and the total
weight is at most k*s. Necessity is immediate. For sufficiency,
allow zero weights in induction on k. If any weight is zero,
the positive support is a union of paths, where assign the first
w_i colours to every even vertex and the last w_i to every odd
vertex. Otherwise some edge is not saturated: if every adjacent
sum were k, their total would be (2s+1)k>2ks. Alternate around the
cycle starting at the ends of that unsaturated edge so that neither
end of that edge is chosen. This stable set has size s and meets
every other edge. Subtract a unit on its vertices and assign this
set one new colour. Every remaining adjacent sum is at most k-1,
and the total at most (k-1)*s. Apply induction.

## Every biplanar cycle expansion is nine-colourable

An even cycle is eight-colourable by alternating first/last palettes,
and a triangular cycle induces a clique of size at most eight.
For odd length 2s+1 >=5, the adjacent bound gives total W<=8s+4.
If the nine-palette criterion fails, W>9s, so s=2 or 3. The edges
between the banks of the cycle form a literal triangle-free graph
and hence number at most 4W-8: in each planar sheet the restriction
has at most 2W-4 edges.

* For s=3, W=28 and all adjacent sums are 8. Odd parity gives
  all weights 4. There are 112 between-bank edges, above 104.
* For s=2 and W=20, all weights are 4; there are 80 cross edges,
  above 72.
* For s=2 and W=19, the five nonnegative deficits
  8-(w_i+w_{i+1}) total 2. Up to rotation/reflection their patterns
  are one 2, two adjacent 1s, or two nonadjacent 1s. The cycle
  weights are respectively rotations/reflections of
  (3,3,5,3,5), (3,4,4,4,4), (3,4,4,3,5). The between-bank
  edge counts are 69,72,70, all above 68.

Additional quotient edges on the cycle vertices cannot save these
obstructions, since one may discard those edges when applying
the triangle-free bound.

## Outerplanar quotient

A connected graph glues over cut vertices; the corresponding shared
bank is a clique, so two palette assignments can be joined by a
permutation of colours. Inside a 2-connected outerplane block, a
chord divides the Hamiltonian outside polygon into two smaller
outerplane graphs whose intersection consists of the chord and
its two endpoints. The shared two-bank graph is again a clique.
Induct on chords, using the cycle result. Thus no biplanar
expansion of an outerplanar quotient forces ten colours, for any
bank sizes.

## Theta and multiple parallel paths

A path induces an interval of possible overlaps of its two endpoint
palettes. In a partial path let the initial bank have weight a and
the current one weight b, with overlap z. Extending to weight c
requires the new palette to be disjoint from the current palette.
Its possible overlap with the initial A is exactly

   max(0,c-(q-a-b+z)) <= t <= min(c,a-z).

Indeed the complement of the current palette contains a-z hues
from A and q-a-b+z outside A. When z ranges over an interval of
integers, adjacent resulting intervals touch or overlap since each
endpoint moves by at most one, and they are nonempty when b+c<=q.
Start with overlap exactly a to obtain the interval for the entire
path. The permutation group on the q colours acts transitively on
pairs of endpoint palettes with fixed weights and overlap, so the
inner palettes can adapt to any prescribed endpoint pair of an
allowed overlap.

In a block that is a union of internally disjoint paths between
the same two terminals, any two paths form a cycle. Its biplanar
expansion is nine-colourable, so the two paths' overlap intervals
intersect. Pairwise intersecting intervals have common intersection.
Choose one endpoint pair with that overlap and colour each path
independently. This applies to theta blocks even when the quotient
is not outerplanar. One can glue these and the outerplanar blocks
over clique banks or joined two-bank cliques.

These are restrictions on direct complete joins. Partial joins,
or a quotient block with more complicated overlapping separator
constraints, are not covered.

## All two-terminal series-parallel modules

There is a stronger compression. In a two-terminal series-parallel
presentation, the exact set of allowed terminal overlaps of a
9-colouring is the intersection of the intervals contributed by
ALL simple terminal-to-terminal paths. Under biplanarity it is
always nonempty. Induct on the presentation.

Parallel: a simple terminal path stays in one component, and one
may glue independent colourings after matching the two palettes
by a permutation. The interval collection from one component
already intersects. A path from one component and one from a
different component are internally disjoint, so their union
is a weighted cycle (or a repeated direct edge), and its
biplanar expansion is nine-colourable. The interval collection
is pairwise intersecting and therefore has a common point.

Series: let the outer palettes be fixed A and C, and let the
shared middle palette B have size b. There is a convex feasible
region F for real (u,v) = (|A intersect B|, |C intersect B|):
replace the choice of colours in each of the four bins
A intersect C, A minus C, C minus A and outside A union C
by a variable from zero to the bin's size, with fixed sum b.
With an integral interval on u and another on v, real feasibility
implies integer feasibility. Model the four bin counts as an
integral-capacity 2-by-2 transportation problem, with row totals
bounding u and column totals bounding v and total flow exactly b.
Now impose the aggregate overlap interval from each child.
If this rectangle is disjoint from F, planar Helly gives a
subfamily consisting of F and at most two of the rectangle's
bounding half-planes already disjoint. The rectangle by itself
is nonempty, and two opposite bounds on one coordinate can
only fail against F when at least one fails alone, since the
coordinate projection of F is an interval. Consequently the
conflict uses at most one bound from each child. For each
used bound select a path attaining it (and any path in a child
not used). The resulting concatenated path already rules out
(A,C), by the defining overlap constraints on its two parts.
Conversely any real intersection gives integer bin counts,
then a concrete B and two child colourings. The terminal
projection is thus exactly the intersection over paths. It
is nonempty because two 9-colourable child modules can always
glue over the single middle clique by a permutation.

It follows that no two-terminal series-parallel quotient, or
clique sum of such blocks over a bank or a joined pair of banks,
can provide a ten-colour witness through this direct construction.
This proof applies to integral colourings, not merely to the
fractional feasible region. The known t-perfection of series-
parallel graphs concerns the stable-set polytope; see the
literature context of e.g. https://arxiv.org/abs/1406.0757 and
https://www.uni-ulm.de/fileadmin/website_uni_ulm/mawi.inst.081/Henning/tppfive.pdf .
No claim about priority or novelty of the underlying palette lemma.

## First non-series-parallel core: K4 subdivision, bank sizes 3–5

For these bank sizes there is also an exact finite exclusion.
If an internal bank of a thread has size at most nine minus
its two neighbours' total size, delete it and colour the
remaining series-parallel graph, then extend greedily. A
thread of eight or more edges imposes no constraint on its
terminal overlap: the exact palette-set transition, with
adjacent sizes summing to at most eight, reaches the full
allowed overlap range after eight edges for each of the
nine ordered terminal-size pairs. A vacuous thread can be
removed and restored after colouring the K4-minus-edge
series-parallel remainder. Thus it suffices to check
nontrivial threads of lengths one through seven.

Enumerate the possible overlap intervals on the six threads
for each of the fifteen unordered branch-size multisets.
A four-terminal overlap sextuple is attainable exactly when
there are four subsets of a common nine-element palette of
the designated sizes, with those six pair intersections.
All attainable sextuples were enumerated twice: once by
pinning the first bank and enumerating the other three
palettes, and independently by assigning counts to each of
the sixteen membership types of a colour across the four
banks. There were 409,649 joint interval profiles. 358,715
allowed a palette assignment; on each of the other 50,934,
there was some choice of branch-bank membership for which
the induced ordinary or triangle-free Euler constraint fails.

For that last assertion, fix membership of the four branch
banks. Along each thread independently minimize
  sum_i c(w_i) x_i - sum_{adjacent i,j} w_i w_j x_i x_j
over internal whole-bank inclusion, using c(w)=4w for the
cross-edge test or c(w)=6w-choose(w,2) for all edges.
Maximize these attained minima over the thread's candidate
patterns having its specified overlap interval; even this
relaxation fails for each of the 50,934 profiles. The two
implementations computed this by dynamic programming and
by direct internal-subset enumeration respectively, and
agreed on every branch-size multiset. A direct quotient
triangle on these bank sizes gives K9 and is not admissible.
The narrow run already fails all non9 profiles under a
weaker triangle-free model, so none needs an additional
triangle case. This conclusion is restricted to the said
direct clique-bank subdivision expansions and bank sizes.

## Full weight range for K4 subdivisions

The computation can be extended to all positive bank weights.
No bank in a connected subdivision can have weight 8 or more
in a biplanar expansion, since it has a neighbour. The finite
explicit palette-set transition gives the same vacuous
eight-edge horizon for every terminal choice in 1..7, so
only useful paths of lengths 1..7 need consideration.

Small quotient triangles are no longer automatically K9.
A direct triangle whose bank sizes sum to 9 or more is
excluded by its clique. For every other triangle, the
cross-edge budget is applied only after removing a minimum
weight set of direct quotient links meeting every direct
triangle on the selected branch banks. Explicitly enumerate
at most six direct links. Weighted loss of deleting uv is
w_u*w_v. This produces a literal triangle-free subgraph.
Subset Euler bounds are only applied at total order >=3.

All 210 branch-size multisets were exhausted, comprising
535,234 supported overlap/directness profiles. The two
internal checks agreed on the following totals:
  * 480,188 allowed a 9-palette assignment.
  * 6,018 of the 55,046 other profiles contain a direct K9;
    48,982 more violate a hereditary relaxed planar budget.
  * The remaining 46 profiles expand to 139 literal thread
    choices. 69 violate the exact hereditary density
    constraints. Of the 70 others, all have independently
    checked literal nonbiplanarity: two additional K9
    subgraphs and 68 K9 linking certificates, using Lemma 1
    of https://rstation.ai/problems/earth_moon/papers/13 .
    These are certificates on the actual graphs (not
    external classification assumptions).

For the second check, enumerate multisets of colour-membership
types, propagate actual palette sets rather than interval
formulas, evaluate tentative internal bank selections directly
rather than via a chain DP, verify the cut penalty by maximum
triangle-free retained joins, and check every linking witness
against literal labelled adjacency. Thus no biplanar direct
clique-bank expansion of a single subdivision of K4 requires
ten colours. This does not exclude larger kernels, multiple
blocks glued along non-clique interfaces, or partial joins.
