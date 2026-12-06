# Finite order budgets for arbitrary critical-bank substitutions

Take the fixed quotients and effective bank weights
of the two [exact-ten thread leads](../2026-12-06-k4-thread-linking-closure/README.md).
Replace a clique of size wᵢ by any graph of chromatic
number wᵢ, keeping every complete join to adjacent
banks. The chromatic number of the expanded graph does
not change: the joins make its bank palettes disjoint,
and one can choose wᵢ used colours from a bank palette
or realize any allowed wᵢ-colour palette within it.

For testing existence it is enough to keep a wᵢ-critical
subgraph of each bank. This preserves the same bank
chromatic numbers and any two planar layers restrict
to the smaller graph. Let vᵢ=wᵢ+dᵢ be the resulting
critical order. For wᵢ≥4 the
[Kostochka–Yancey edge bound](https://arxiv.org/abs/1209.1050)
gives at least

    binom(wᵢ,2) + (wᵢ/2 − 1/(wᵢ−1)) dᵢ

bank edges, rounded up. For wᵢ=3 the critical graph
is an odd cycle, giving the same bound; for wᵢ≤2 the
bank is fixed. The extra cross-edge count, exactly, is

    Σᵢ dᵢ Σ_(j adjacent to i) wⱼ + Σ_(ij in the quotient) dᵢ dⱼ.

Subtracting the six-edges-per-new-vertex allowance
bounds the total positive substitution cost by the
slack of the original clique expansion. In both
named leads every nonconstant bank has positive
cost per extra label, so there is a finite list
of orders to test, even for arbitrary critical
graphs and multiple substitutions.

## Order screen

The replay also uses the
[Gallai small-order bound as stated in rStation Paper 97, item 3](https://rstation.ai/problems/earth_moon/papers/97),
and checks the two-page Euler bound on the expanded
subgraph of every subset of the banks. A critical
graph on w+1 vertices is impossible: its complement
would have to contain a surviving nonedge after
deleting any one vertex. Such a family of nonedges
contains two disjoint edges or a triangle, either of
which saves two colours on the original graph. Thus
a nonclique replacement has at least w+2 vertices.

| Lead | Necessary order vectors left (including the original) | Largest critical-bank orders, in the original label order |
|---|---:|---|
| 28 labels | 17 | (6,2,2,4,14,2,11,5) |
| 37 labels | 9 | (5,3,2,3,3,7,2,13,3,7) |

These are necessary order bounds, **not** a geometry
exclusion of all replacement graphs. For example the
28-label lead still permits a six-critical bank on
up to 14 vertices and a five-critical one on up to 11.
The surviving order vectors are listed by the replay;
the coordinate maxima need not occur simultaneously.

Run `python3 verify.py root-19.json root-29.json`.
