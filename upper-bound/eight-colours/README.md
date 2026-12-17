# Exchanges with an eight-colourable set

Research drafts, 16–17 December 2026. The results have no order
restriction. The unrestricted Earth–Moon interval remains 9–12.
The arguments need independent mathematical review.

Run `python -B -S replay.py` here with standard Python and assertions
enabled to compare all the finite checks with their recorded output.
This includes verification of the positive example's two planar
embeddings. The [replay](replay.py) does not verify the proofs.

## Main results

* [Weighted selection](WEIGHTS.md) gives a sufficient condition
  for eleven colours. In a graph of maximum degree at most
  thirteen with no nine-clique, take a set containing every
  degree-thirteen vertex and a degree-twelve vertex of each
  four-clique on vertices of degree at least twelve. The set
  may induce [a matching with isolates](DISJOINT.md) or
  [a star with isolates](SPARSE.md), of arbitrary size.
  The argument uses [random colouring and local extension](INDEPENDENT.md).
* [A Dirac bound on reachable omissions](REACHABLE.md) works in
  every palette of size at least three. Counting sites above
  the palette size, with extra contributions from only the two
  largest degrees, gives a lower bound and an equality case.
  There is no maximum degree hypothesis.
* [Eight reachable omissions](EIGHT.md) gives a condition inside a
  nine-chromatic graph with no nine-clique. If every reachable
  omission has degree at most nine, at least eight of degree nine
  are reachable from each starting colouring. In the maximum-set
  application the ambient graph may have arbitrarily large degrees.
  An ordinary four-clique in the complement then forces a
  [separate ordinary triangle](SLOTS.md). Under twelve-criticality
  there are at least three distinct reachable omissions away from
  the original triangle. The [equality case](EQUALITY.md)
  requires seven of the eight to form a clique. A
  [30-vertex biplanar example](ATTAINMENT.md) attains eight
  from every possible omission and colouring.
* [Three reachable triangle components](CLASSES.md) concerns a
  vertex-critical twelve-chromatic graph without a nine-clique
  and with maximum degree twelve. In any partition into three
  colours, eight colours and one omission minimising the edges
  on the three-colour side, that side must have at least three
  triangle components. At a further minimum, reachable degree-nine
  omissions on the other side see at least three of the triangles.
  Repeated exchanges preserve the sets of common neighbours
  together with their triangles.
* The latter proof uses [the initial partition](TRIANGLES.md#1-four-interchangeable-omissions),
  [two-clique colouring](PAIRS.md), [low components](BLOCKS.md),
  [the overlap lemma](OVERLAP.md) and [a matching argument](MATCHINGS.md)
  with two numerical cross-checks. An earlier route through the
  [two-triangle case](TWO.md) and [replacement count](MINIMUM.md)
  uses [moves](MOVES.md), [successive choices](DIRECTIONS.md)
  and boundary classifications for [up to five](FIVE.md) and
  [six](SIX.md) sites.
* [Allowing degree excess](EXCESS.md) proves the two-triangle
  conclusion for an edge minimum on the three-colour side even
  with up to two vertices of degree thirteen or one of degree
  fourteen, all remaining degrees at most twelve.

## Maximising the eight-colourable set

Let $G$ be a finite simple graph with no $K_9$. This includes biplanar graphs
by the [classical thickness result](https://jgaa.info/index.php/jgaa/article/view/paper582).
Call a vertex ordinary when its degree in $G$ is at most twelve. Choose
$B\subseteq V(G)$ by these priorities, writing $R=G-B$.

1. Maximise $|B|$ subject to $G[B]$ being eight-colourable.
2. Minimise $e(G[B])$.
3. Minimise the number of vertices of degree at least thirteen in $B$.
4. Minimise the number of all-ordinary copies of $K_4$ in $R$.

Fix **any** eight-colouring of $B$. An incidence $xy$ with $x\in R$
and $y\in B$ is single if no other neighbour of $x$ in $B$ has the
colour of $y$. Write $d_B(v)=|N(v)\cap B|$, also for $v\in B$.

**Proposition.** Every vertex of $R$ has at least nine neighbours in
$B$. Suppose $R$ contains an ordinary $K_4$. Starting with any such
component one can make a sequence of exchanges preserving all four
priorities and reach an ordinary $K_4$ with **at least two distinct
single incidences** $xy$ from the clique with $d_B(y)=7$. Both
refer to the same final set $B$ and colouring. The sequence has length
at most the original number of ordinary triangle components of $R$.

In fact the [count](COUNT.md) below gives an aggregate bound over
reachable triangles. Its point is that a sequence of exchanges at
$d_B(y)=8$ cannot by itself account for all the single incidences.
The proof includes moves that return to a previously visited component.

## Consequence for eleven colours

If $G$ needs more than eleven colours, $R$ needs at least four. In a
vertex-minimal induced subgraph $J$ of $R$ needing four, either

* $J$ has a vertex of degree at least thirteen in $G$, with
  $3\le d_J(v)\le d_G(v)-9$ at every vertex of $J$, or
* $J$ is an ordinary $K_4$ and the proposition applies.

Indeed minimum degree is at least three. With only ordinary vertices
the maximum degree is at most three, so Brooks' theorem gives the
clique. In particular the second outcome is compulsory under
$\Delta(G)\le12$. Every vertex of that clique has degree twelve
in $G$ and no further neighbours in $R$.

This is a restriction on colourings of induced subgraphs. The two
incidences need not have different endpoints in $B$. For each one,
[following the omitted vertex](BOUNDARY.md) reaches at least five
degree-twelve choices including the initial vertex, unless a specific
$K_8$ with four paired attachments occurs. These conditions do not
imply a contradiction. The choice of the eight-colourable set is
also substantial. A random or inclusion-maximal partial colouring
does not meet the hypotheses.

## A second argument using all reachable omissions

For vertex-critical twelve-chromatic graphs of maximum degree twelve
without a nine-clique, [the five-choices argument](ESCAPE.md) gives
**at least five** reachable omitted vertices that miss part of a
specified triangle. This number applies at every starting four-clique,
for every initial colouring. The argument uses a separate
[exclusion of eight- and seven-cliques sharing four vertices](OVERLAP.md).
That exclusion needs the degree bound only on those cliques.

The second application in [section 4](ESCAPE.md#4-consequences-for-the-choice-of-partition)
uses a partition with three colours, eight colours and one omitted
vertex. It has different priorities from those above. If no further
isolated triangle is reached then [at least fifteen omissions](FOUR.md)
are reachable on the eight-colour side. The later [two-triangle theorem](TRIANGLES.md)
excludes the one-triangle hypothesis of [the earlier return
argument](RETURNS.md). Repeated visits remain possible.

Run `python -B -S palettes.py` in this directory to check the disjoint
palette case of the overlap lemma. The [output](palettes.txt)
reports at least 45 successful choices out of 150 for each assignment
of missing pairs. The other arguments are mathematical drafts and
have not been independently reviewed.

## Proof of the nine-neighbour property

The following argument also works for $t\ge3$ instead of eight if
$K_{t+1}$ is excluded. Only priorities 1 and 2 are needed.
Every exterior vertex sees all $t$ colours, by maximal size. Suppose
$x$ sees exactly $t$ vertices of $B$. Put $H=G[B\cup\{x\}]$. Each
neighbour $y$ of $x$ in $H$ can replace $x$ as the omitted vertex,
by giving $x$ the old colour of $y$. Then

$$
 e(H-y)-e(H-x)=d_H(x)-d_H(y)\ge0
$$

by priority 2. The new omitted vertex sees at least $t$ colours by
priority 1, so $d_H(y)=t$. This retains both priorities and moves
the omission along any path of the component of $x$ in the **fixed**
graph $H$. The component is $t$-regular. Brooks' theorem colours it
with $t$ colours since $t\ge3$ and $K_{t+1}$ is absent. The rest of
$H$ is already coloured, contradicting priority 1.

For the related minimum-partition approach see
[Cranston and Rabern, Lemma 4](https://arxiv.org/pdf/1305.3526).
Here the optimisation is over one induced colourable set. In particular
the complement is allowed to have several obstructions.

## What one exchange guarantees

Let $T$ be an ordinary four-clique of $R$ and $x\in T$. Then $d_B(x)=9$.
Exactly seven incidences are single. The two others have the same
colour and will be called repeated. For any single $xy$ let
$B'=B-y+x$, giving $x$ the old colour of $y$. As above,

$$
  0\le e(G[B'])-e(G[B])=9-(1+d_B(y)).
$$

Since $y$ outside $B'$ must see all eight colours, $d_B(y)$ is seven
or eight. At seven the edge count increases by one. The set $B'$ then
need not satisfy priority 2, so the nine-neighbour property cannot
be applied to it. In this case the seven neighbours of $y$ in the
old $B$ have exactly the seven colours other than its own.

At eight, priorities 1 and 2 persist. Priority 3 ensures that $y$
is ordinary, since $x$ is ordinary. The new complement has lost $T$.
By priority 4 it must gain an ordinary four-clique through $y$.
There are at most three available neighbours of $y$ there, so this
clique is unique and is a component. In particular $y$ has total
degree twelve. All priorities persist.

The new clique uses either $T-x$ or a different ordinary triangle
component $F$ of the old $R$. This follows because $T-x$ was isolated
after deleting $x$, and the new clique is isolated. In the first
case $y$ sees all of $T$. In the second it sees only $x$ in $T$,
and its remaining neighbours in $R$ are precisely $F$.

Continue with the [count of distinct exchanges](COUNT.md).
