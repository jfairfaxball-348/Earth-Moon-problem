# A new preprint would close Δ = 12

*22 December 2026. **Conditional.** Everything here depends on a preprint submitted on 20 December 2026, which nobody has refereed. We read its proof once and tested parts of it by computer, and found no error. That is not enough to treat it as proved. Until it has been reviewed, Δ = 12 stays open in this repository, and lone K₈s stay on the [list of open cases](README.md#summary).*

*23 December 2026: the owner has chosen to proceed as if the preprint is correct. The [current target](../NEXT_TARGET.md) is set on that basis, and results that use it stay labelled conditional.*

## The preprint

Hongyang Wang, *A proof of the Borodin–Kostochka conjecture*, [arXiv:2612.33470v1](https://arxiv.org/abs/2612.33470v1), submitted 20 December 2026 ([SRC-0075](../../catalogue/SOURCES.md)). It claims, for every graph G with Δ(G) ≥ 9, that χ(G) ≤ max{ω(G), Δ(G) − 1}.

The core of the proof is the case Δ = 9:

> **(BK9)** Every graph with Δ ≤ 9 and ω ≤ 8 is 8-colourable.

The paper says that ChatGPT helped with two steps, the common upper bound in Lemma 3.4 and the charging argument in Lemma 8.4.

## What it would give here

**Proposition.** Assume (BK9). Then for every j ≥ 0, a biplanar graph with maximum degree at most 9 + j is (8 + j)-colourable.

*Proof.* A biplanar graph has ω ≤ 8, because K₉ is not biplanar. Induct on j. The case j = 0 is (BK9). For j ≥ 1, take a maximal independent set I. Every vertex outside I has a neighbour in I, so G − I is a biplanar graph with maximum degree at most 9 + j − 1. Colour it with 8 + j − 1 colours and give I one more. ∎

So, if (BK9) holds:

| A biplanar graph with χ equal to | must have Δ at least |
| --- | --- |
| 9 | 10 |
| 10 | 11 |
| 11 | 12 |
| 12 | 13 |

- **Δ = 12 closes completely**, lone K₈s included. A biplanar graph that needs twelve colours would have a vertex of degree 13 or more.
- **The bounds do not change:** 9 ≤ χ₂ ≤ 12. The 24 or more low vertices of a 12-critical biplanar graph do not stop other vertices from having degree 13 or more, and nothing here deals with those.
- A 10-chromatic biplanar graph with Δ = 10 would not exist. [Agent 4's hitting-set route](../agent-4/RESIDUAL_K7_FOREST.md) aims at the same statement.

## What we checked by hand

One agent read the whole paper once and re-derived every step of the degree-nine case, that is, Sections 2 to 8 with the final proof. No gap was found. That is one reading by one reader. It is not a referee's report, and nothing has been formalised.

*Not checked:*
- the proof of the Kostochka–Yancey density theorem that the paper relies on ([arXiv:1408.0846](https://arxiv.org/abs/1408.0846), a published result). We confirmed only that the paper quotes its statement and its constant y₅ = 4 correctly;
- the reduction from Δ ≥ 10 to Δ = 9. The proposition above does not need it.

*A sanity check.* The statement fails at Δ = 8: Catlin's graph, C₅ with every vertex replaced by a triangle, has Δ = 8, ω = 6 and χ = 8. So the proof must use Δ = 9 somewhere. It does so at once, in Lemma 2.3: two vertices with lists of at least five of the eight colours share two colours. At Δ = 8 the lists would have four of seven colours, which guarantees only one.

## What we checked by computer

These test finite statements inside the proof. They cannot confirm the proof as a whole.

| Statement | Test | Result |
| --- | --- | --- |
| 5-Ore graphs with Δ ≤ 5 whose high graph is a union of cliques (Lemma 6.3) | complete, all orders | the paper's list is exact: 1, 3 and 3 graphs at orders 9, 13 and 17, and none larger |
| List-colouring claims (Lemmas 2.1, 2.7 and 6.5) | complete, by SAT | hold |
| Packings of four-cliques (Lemma 3.1), and the bounds behind Lemma 3.4 | 4,000 random graphs, 1,323 five-cliques | hold |
| Statements about 5-critical graphs with Δ ≤ 5 (equation 2; Lemmas 3.10, 6.1, 6.2, 8.1 and 8.2) | every such graph with at most 13 vertices | hold, but there are few such graphs (next table) |
| The same statements | 28 graphs with at most 22 vertices, built by Ore compositions; four of them are also in the previous row | hold |

In the third row, the upper bound in Lemma 3.4 is one of the two steps where the author used ChatGPT. The other one, Lemma 8.4, is about a whole sequence of exchanges, so it was only checked by hand.

All connected graphs with every degree 4 or 5:

| Vertices | Graphs | 5-critical |
| --- | --- | --- |
| 7 | 10 | 0 |
| 8 | 70 | 0 |
| 9 | 634 | 5 |
| 10 | 9,637 | 1 |
| 11 | 187,986 | 0 |
| 12 | 4,455,824 | 0 |
| 13 | 120,527,362 | 130 |

Lemma 8.2 has strong hypotheses, and only 4 of these 136 graphs meet them. That is why larger graphs were built as well: all 28 of those meet them, and 16 have a two-vertex high component, which the lemma's first option needs.

*Controls.*
- With no upper limit on the degree, the same filter finds 1, 0, 1, 2 and 21 5-critical graphs on 5 to 9 vertices.
- Lemma 8.2 needs the density bound. Without it the statement is false: one of the 5-Ore graphs on 17 vertices is a counterexample, and the search finds it.

*A direct attempt to refute the conjecture.* `check_bk.py stored` takes the graphs stored in this repository and colours those with Δ ≥ 9 with max{ω, Δ − 1} colours. It covered about 8,700 graphs and found no counterexample. This is weak evidence, because a greedy colouring is already enough for all but a handful of them.

## Replay

- `.venv/bin/python upper-bound/delta-twelve/check_bk.py all` runs the first three rows in about three minutes.
- `.venv/bin/python upper-bound/delta-twelve/check_bk.py stored` runs the attempted refutation in 20 seconds.
- [bk_critical5.cpp](bk_critical5.cpp) tests the 5-critical graphs. It reads graph6 lines, either from nauty's `geng -q -c -d4 -D5 N` or, for the larger graphs, from `check_bk.py grow` (35 seconds). Order 13 took under three minutes on four cores, split with geng's `r/4` option.
