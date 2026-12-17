# Shared neighbourhoods and eleven colours through order 111

**Research draft, 16 December 2026.** The proposed result is that every
biplanar graph on at most **111** vertices admits eleven colours. In
particular a graph requiring twelve would have at least **112** vertices.
This extends the [order-105 argument](../deficit/README.md) subject to
review of both the new argument and its cited inputs. The unrestricted
Earth–Moon interval remains **9 to 12**.

The main new observation is a restriction on how pairs of degree-eleven
vertices may use the same degree-twelve neighbours. Four vertices suffice
to force equality between two exterior colour palettes. This prevents
one vertex from paying twice for two different pairs. The argument
does not depend on the number of vertices.

## Reading order

1. [Overlapping diamonds and the counting lemma](COUNT.md) gives the
   four-vertex argument, the weights and the two versions of the count.
   In a 12-critical biplanar graph of any order, write $b$ for the number
   of low roots with at least one neighbour identification for which no
   spanning critical choice exists. We obtain
   $$1000n+3643b\ \ge\ 111432+4406D.$$
   Here $D=6n-12-e(G)$. The [previous bound](../deficit/report.tex)
   was $120n+411b\ge12744+414D$. Neither excludes arbitrary large orders.
2. [Potential estimates and small quotients](LIFTS.md) deals with
   identifications that omit more than the root. It includes an
   order-independent estimate when the complement has at most 20 vertices,
   a lower threshold of 46 for the potential in a one-vertex split, and
   the exclusion of the order-49, potential-78 case.
3. [Comparing the omitted sets](PROOF.md) assembles the proof. The
   comparison allows edges to disappear in an identification. The most
   delicate case has two 50-vertex sets with one vertex in common.
4. [Integer checks](verify.py) and [second calculation](crosscheck.py).
   The files [checks.txt](checks.txt) and [crosscheck.txt](crosscheck.txt)
   record the outputs. Run in this directory with standard Python 3.10+
   and assertions enabled.

~~~sh
python -B -S verify.py
python -B -S crosscheck.py
~~~

The scripts check the finite inequalities and local cases. Mathematical
coverage, the passage from colourings to local restrictions and the imported
lemmas require human review. No priority or formal verification is claimed.

## Inputs and notation

A graph is **12-critical** here if it needs twelve colours and every
proper subgraph takes eleven. We work with finite simple graphs. Write
$\rho(X)=130|V(X)|-22e(X)$ and $\rho_X(S)=\rho(X[S])$. For a
12-critical graph write $L,M,R$ for degrees 11, 12 and at least 13,
and $Q=\sum_{x\in R}(d(x)-12)$. Minimum degree is at least eleven.
A vertex in $L$ is called low. A page means one of the two planar
layers. A lift replaces a merged site by its two original vertices,
keeping one original edge per quotient edge. The split site may have
several available preimages for an edge, but each edge is used only once.

The external inputs are the [nonbiplanarity of $K_9$](https://jgaa.info/index.php/jgaa/article/view/paper582),
Gallai's low-vertex forest theorem (see the [repository discussion](../../../research/S006_CRITICAL_DENSITY.md)),
[Gallai's order and edge bound, Theorem 1](https://kostochk.web.illinois.edu/docs/2016/cca14-y.pdf)
and [Kostochka and Yancey, Corollary 9 and Theorem 10](https://arxiv.org/pdf/1408.0846).
For 12-critical graphs the latter give $\rho\le108$, strengthened to
$\rho\le86$ unless the graph is 12-Ore. The density statements were checked
against the linked texts. An [independent finite check of the clique
exclusion](../../agent-4/SMALL_BIPLANAR_OBSTRUCTIONS_AND_FIRST_STAGE.md)
also lives in the repository.

We use the following results from the earlier drafts, with the original
hypotheses. They are not consequences of the integer checks here.

* [Deficit, pages 2 and 22–24](../deficit/report.tex). For a globally
  minimum-order obstruction, a cut with at least three vertices on each
  side has size $W$ with $W+D\ge21$. The proof completes both layers
  and counts shared crossings with multiplicity.
* [Deficit, pages 9–10 and 20](../deficit/report.tex). For a 12-critical
  graph on at most 88 sites with a biplanar one-vertex split and an
  edge bijection, the potential is at most 78. We also use the
  three-exception exclusion on pages 13–15 for 23 sites, potential 86.
* [Critical cuts, pages 2–5](../critical-cuts/report.tex) gives the
  interior estimate for a vertex-critical biplanar graph of deficit
  at most one. [Through 99, page 2](../through-99/report.tex) gives it
  for potentials 66 through 86 with at most two exceptional sites
  whose deletion leaves a $K_9$-free graph, provided there is no all-low
  $K_{10}$. The term *interior estimate* is defined in [LIFTS.md](LIFTS.md).

The count draws on the [rainbow list argument](../../agent-3/RAINBOW_LOCKS_AND_LOW_CAPACITY.md),
[exterior path argument](../../agent-2/EXTERIOR_PATH_BLOCKERS_AND_CLOSURE_PACKING.md),
[partial-contact bound](../../agent-2/LIGHT_PALETTES_AND_HEAVY_C5.md),
[vertex squeeze](../../vertex-squeeze/PACKING.md) and the protected
pairs in the [deficit note](../deficit/report.tex). Neither the full
order-105 conclusion nor a strict inequality for the overall chromatic
number is assumed.
