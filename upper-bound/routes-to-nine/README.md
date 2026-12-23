# Which route to χ₂ = 9 is easiest?

*23 December 2026. Working assumption for this note: χ₂ = 9, so no biplanar graph needs ten colours. **Nothing here changes the proved interval 9 ≤ χ₂ ≤ 12.***

## Answer

1. **Start with 12 → 11.** It is the only step that might be proved by counting edges, without using how the two planar layers are drawn. A published conjecture already implies it, and its fractional version is proved.
2. **It is not the first rung of a ladder.** The theorem below shows that the same facts (edge counts and no K₉) cannot prove 10. A proof of 11 by counting stops at 11.
3. **10 and 9 both need planarity itself.** Between those two, 10 is the easier target: if χ₂ = 9 then 10 has a colour to spare, while 9 is attained by K₆ ∨ C₅ and by infinitely many other critical graphs.
4. **A direct proof of 9 is the hardest option.** It would settle everything, but no known method comes near it.

## What each target needs

Let mad be the maximum average degree and ω the clique number. A biplanar graph has mad < 12 and ω ≤ 8. If k colours do not suffice, there is a (k+1)-critical biplanar graph. Kostochka–Yancey bounds the edges of such a graph from below.

| Target | Critical graph to exclude | Its edges per vertex are at least | Gap to Euler's 6 | Can edge counts and "no K₉" suffice? |
| --- | --- | ---: | ---: | --- |
| 11 | 12-critical | 65/11 ≈ 5.909 | 0.091 | **Open. A conjecture says yes** |
| 10 | 11-critical | 27/5 = 5.4 | 0.6 | **No** (theorem below) |
| 9 | 10-critical | 44/9 ≈ 4.889 | 1.111 | No ([route H graphs](../../validation/lower-bound/route-h/README.md), from 47 vertices) |

**The conjecture.** Kelly and Postle ([Conjecture 1.2](https://arxiv.org/abs/1911.02661)) propose χ ≤ ⌈(mad + 1 + ω)/2⌉ for every graph. For biplanar graphs it gives:
- 11 colours in general, since (12 + 1 + 8)/2 = 10.5;
- 10 colours if there is no K₈;
- 9 colours if there is no K₆.

**How much of it is needed.** For a 12-critical graph with no K₉ the conjecture predicts average degree above 13. We need only 12, and Kostochka–Yancey gives about 11.82. So 11 needs roughly 15% of the predicted improvement. [S003](../../research/S003_UPPER_BOUND.md) already noted the link in terms of Kelly and Postle's ε, where ε ≥ 2/3 would do. Their theorem has a tiny ε and very large k, so it does not apply at k = 12. S003 also names Postle's conjecture on K_{k−2}-free graphs. That one only promises some ε_k > 0, and we would need ε₁₂ ≥ 1/11.

**Evidence that 11 is true for counting reasons.**
- Szeider proved, with a Lean proof of the main step, that every K₉-free graph with e(S) ≤ 6|S| for all S has fractional chromatic number at most 76/7 ≈ 10.86 ([version 2, 16 December 2026](https://zenodo.org/records/25306810)). For biplanar graphs, his [version of 21 December](https://zenodo.org/records/25481162) gives 53/5 = 10.6.
- At maximum degree 13, [Cranston and Rabern](https://arxiv.org/abs/1305.3526) (Theorem 3) give 12 colours unless there is a K₁₀. At maximum degree 12 the same theorem gives 11 colours unless there is a K₈. Biplanar graphs can contain K₈ but not K₉, so the published result misses by exactly one.

## Theorem: counting cannot prove 10

> There is a graph with 1560 vertices and 9348 = 6·1560 − 12 edges that has no K₉, satisfies e(S) ≤ 6|S| − 12 for every set S of at least three vertices, and has chromatic number **11**.

Szeider's 240-vertex graph with chromatic number 10 showed that these hypotheses cannot prove 9. The new graph shows they cannot prove 10 either. It is built from his family. It is **not** biplanar, so it says nothing against χ₂ = 9.

**Construction.** An *arm* has 19 vertices in five cliques A₁, …, A₅ of sizes 5, 3, 5, 3, 3, each joined completely to the next in cyclic order. One vertex a of A₃ is marked; write U = A₃ − a.
- Take 78 arms in a ring. For each i, join aᵢ to all of A₁ in arm i+1.
- For each i, add a connector zᵢ joined to U, A₄, A₅ of arm i and to A₂, A₅ of arm i+1.
- Add 66 long edges, 11 to each of six distant arms:
  - *Arm 12:* a₀ and z₀ together are joined to all of A₃ ∪ A₄ ∪ A₅ (6 and 5 vertices).
  - *Arms 23, 34, 45, 56, 67, one for each vertex t of A₁ in arm 1:* z₀ and t together are joined to all of A₁ ∪ A₂ ∪ A₅ (6 and 5 vertices).

**Why ten colours fail.** Suppose there is a 10-colouring.
1. An arm has 19 vertices and independence number 2. So all ten colours appear in every arm: nine twice, and one, the *single*, once.
2. Let c be the colour of zᵢ. In arm i, c can only be on A₁, A₂ or a. In arm i+1, it can only be on A₁, A₃ or A₄. If c appeared twice in both arms, it would be on aᵢ and on A₁ of arm i+1, which are joined. So c is the single of arm i or of arm i+1.
3. Checking the possible types shows that around the ring all connectors behave the same way:
   - *Mode L:* every single lies in A₃ ∪ A₄, and zᵢ always has the colour of aᵢ.
   - *Mode R:* every single lies in A₁ ∪ A₂, and the colour of zᵢ always appears on A₁ of arm i+1.
4. In mode L, the set A₃ ∪ A₄ ∪ A₅ of arm 12 contains all ten colours, because A₁ ∪ A₂ is a clique and holds no single. But a₀ and z₀ share a colour, and between them they see that whole set. Contradiction.
5. In mode R, z₀ shares its colour with some t in A₁ of arm 1. In t's distant arm, A₁ ∪ A₂ ∪ A₅ contains all ten colours, and z₀ and t between them see all of it. Contradiction. ∎

**What is checked by computer.** [verify.py](verify.py) takes about 20 seconds:
- the edge condition for every S, by an exact flow test. The test is compared with brute force on 400 small graphs, and it agrees with Szeider's G₁₂ (passes) and G₁₁ (fails);
- clique number 8 and a proper 11-colouring;
- step 3 and the covering claims in steps 4 and 5, by listing every case ([lemma.py](lemma.py)). The list covers rings of every length.

A plain SAT run for "no 10-colouring" on smaller rings timed out, so that part rests on the argument above and the case check, not on a DRAT proof. The proof has not been independently reviewed.

**Why it is not biplanar.** By Szeider's Remark 4, the 69 edges between different cliques of one arm form a triangle-free graph on 19 vertices, and two planar layers can hold at most 2(2·19 − 4) = 68 of those. So the finer count "a triangle-free subgraph on s vertices has at most 4s − 8 edges" already sees something that Euler's 6s − 12 does not.

## Why not go straight to 9

- **There is nothing to spare.** Any argument must fail at K₆ ∨ C₅ and at every other 9-critical biplanar graph, and there are infinitely many. An argument for 10 or 11 can afford to waste a colour.
- **The minimal counterexample is much looser.** A 10-critical graph can have degree 9 at a vertex while the average is close to 12. A 12-critical one has every degree at least 11 with average below 12, so at least 24 vertices have degree exactly 11 and most of the graph is nearly regular.
- **No finite reduction is known.** Nine-chromatic biplanar graphs do not all map to a bounded list of biplanar graphs ([proof](../../exact-value/PROVED_RESULTS.md#no-bounded-family-of-biplanar-targets)).
- **What a direct proof must show.** χ₂ = 9 holds exactly when, in every biplanar graph, any two nonadjacent vertices on a common face of a layer can get different colours in some 9-colouring. That form is at least suited to induction, and all 1,294 collected nine-chromatic graphs satisfy it ([proof map](../../lower-bound/PROOF_MAP.md)).

## Suggested order of work

1. **11 at maximum degree 12.** Show that a K₉-free graph with maximum degree 12 is 11-colourable. This is the case Cranston and Rabern miss by one, and the drafts of [agent 4](../agent-4/README.md) and [eight-colours](../eight-colours/README.md) are aimed at it. *Stop if:* a K₉-free counterexample appears. It would also refute the Borodin–Kostochka conjecture. *Update:* an unrefereed [preprint of 20 December](../delta-twelve/BK_PREPRINT.md) would settle this step. The owner has chosen to proceed as if it is correct, so work now starts at step 2.
2. **11 in general.** Show that every 12-critical K₉-free graph has average degree at least 12. Allow vertices of high degree by discharging or by the Kostochka–Yancey potential method. *Stop if:* someone finds a 12-chromatic K₉-free graph with e(S) ≤ 6|S| − 12. That would refute Kelly–Postle and close the counting route.
3. **Test the next counting tool for 10.** Add the triangle-free count 4s − 8 to the hypotheses and look for an 11-chromatic graph that survives. If one exists, 10 needs the drawings themselves. If none turns up, this is the natural conjecture to attack for 10.
4. **Leave 9 until 10 has a method.**

Raising the smallest possible order of a counterexample (now drafted at 115 for 11 colours) does not lead to a proof by itself, because no upper bound on the order is known.
