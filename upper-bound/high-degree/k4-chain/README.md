# A smallest counterexample has no chain of four K₄s

*24 December 2026. Hand reduction to three cases, each closed by a computer proof with a stored certificate and a separate checker. It does not use the preprint. **Not independently reviewed.***

Let G be a smallest biplanar graph that needs 12 colours: fewest vertices, then fewest edges.

> **Theorem.** G does not contain four disjoint K₄s A, Q₁, Q₂, B, each joined completely to the next, in which all vertices of Q₁ and Q₂ have degree at most 12.

The degrees of A and B do not matter, and there may be more edges between the four sets.

**Why it matters.** Let A and B be two disjoint K₄s of high vertices with no edges between them. Then each vertex of the K₈ on Q = Q₁ ∪ Q₂ has neighbours of all four colours in every 4-colouring of A ∪ B. So no four independent sets that contain A and B can meet this K₈, and the method of the [main note](../FOUR_HIGH_VERTICES.md) stops. The chain itself is biplanar, so planarity alone does not exclude it. The proof below uses that G is a smallest counterexample.

## 1. The further neighbours

Suppose there is such a chain. By [Proposition 9](../FOUR_HIGH_VERTICES.md#proposition-9), every vertex q of Q has degree 12, so it has exactly one neighbour y(q) outside its own K₈ and the K₄ joined to it. The vertices y(q) with q in Q₁ are a single vertex or pairwise nonadjacent. The same holds for Q₂.

So at most one vertex a₀ of A has neighbours in Q₂, and at most one vertex b₀ of B has neighbours in Q₁. Up to reflection there are three cases:

| Case | Edges |
| --- | --- |
| 00 | every y(q) lies outside the chain |
| 10 | some y(q) with q in Q₂ is a₀; those with q in Q₁ lie outside the chain |
| 11 | some y(q) with q in Q₂ is a₀, and some y(q) with q in Q₁ is b₀ |

In cases 10 and 11 we use one edge of each kind that occurs. We assume nothing about the other further neighbours on that side.

## 2. When a colouring extends to Q

Let φ be a colouring of G − Q with 11 colours. Let α and β be the sets of four colours on A and on B, and let t be the number of colours in α that are not in β.

> **Lemma.** φ extends to Q unless one of these holds:
> - t = 0;
> - t = 1, and all y(q) with q ∈ Q₁ have the colour in β ∖ α, or all y(q) with q ∈ Q₂ have the colour in α ∖ β, or all eight have one colour outside α ∪ β;
> - t = 2, and all y(q) with q ∈ Q₁ have one colour in β ∖ α, and all y(q) with q ∈ Q₂ have one colour in α ∖ β.

*Proof.* Let P(q) be the set of colours on the neighbours of q outside Q. It consists of α or β and at most one more colour. So q has at least six free colours. By Hall's theorem, φ fails to extend only if all eight sets P(q) have four common colours, or seven of them are the same set of five colours.
- The common colours of all eight are those in α ∩ β, together with at most one colour in β ∖ α (if it is the colour of all y(q) with q ∈ Q₁) and at most one in α ∖ β (the same for Q₂), or at most one colour outside α ∪ β. Going through t = 0, …, 4 gives the list.
- If seven of the sets P(q) are the same, then all four with q in Q₁, say, are α plus one colour. This set contains β, so t = 0, or t = 1 and the colour is the one in β ∖ α. ∎

`check_chain.py lemma` confirms this by going through all colours of the eight vertices y(q).

## 3. Contractions

> **Contraction rule.** In each of the two layers separately, choose disjoint connected sets, each consisting of one vertex of A ∪ B and some vertices of Q. Contract each set to its vertex in A ∪ B, and delete the rest of Q. The result G′ is biplanar, has fewer vertices than G and contains G − Q. So it has an 11-colouring φ, which is also a colouring of G − Q. If the extra edges of G′ exclude all the exceptions in the lemma, φ extends to Q, which is a contradiction.

The extra edges are of two kinds. An edge between the set of a ∈ A and the set of b ∈ B joins a and b, so φ(a) ≠ φ(b). An edge from q ∈ Q₂ in the set of a ∈ A to y(q) shows that not all y(q) with q ∈ Q₂ have the colour φ(a). The same holds for Q₁ and B.

So certain edges in layer 1 and certain edges in layer 2 together make a split impossible. We call this a **C cut**. The simplest one: a and a′ are in A, x and x′ in Q₂, and in each layer there are two disjoint paths, a to x and a′ to x′, through Q. We contract each path to its end in A.
- Every edge from x to B lies in one of the layers, so in G′ the vertex a is adjacent to all of B, and so is a′. So φ(a) and φ(a′) are not in β, and t ≥ 2.
- If t = 2, these are the two colours in α ∖ β. In G′ the vertex a is adjacent to y(x), and a′ to y(x′). So the y(q) with q ∈ Q₂ do not all have the colour φ(a), and not all the colour φ(a′).

Some splits allow no such contraction. They are excluded by a second rule.

> **Star rule.** Suppose that in one layer some r ∈ Q₁ is joined to all of A, and that a connected set C ⊆ Q − r is joined to r, to two vertices b₁ and b₂ of B, and to y(q) for some q ∈ Q₁ ∩ C, where y(q) lies outside the chain. Suppose that in the other layer a connected set D ⊆ Q is joined to all of A, to b₁ and to b₂. Then G is not a smallest counterexample.

*Proof.* In the first layer keep only r and C from Q, and keep a tree in C, one edge from r to C, the edges from r to A, the edge from q to y(q), and one edge from C to each of b₁ and b₂. Contract C ∪ {r} to a point z. Around z, the four edges to A follow one another, and then come y(q), b₁ and b₂ in some order.
- Delete z. In the new face we can draw edges from y(q) to b₁ and b₂, and from all of A to one of b₁ and b₂, namely one that is at an end of the three. They do not cross.
- In the other layer, contract D into the other one of b₁ and b₂, and delete the rest of Q.

Now b₁ and b₂ are both adjacent to all of A, and y(q) is adjacent to both. In an 11-colouring of this smaller graph, φ(b₁) and φ(b₂) are not in α, so t ≥ 2. If t = 2, these are the two colours in β ∖ α, and y(q) has neither. So φ extends to Q. ∎

The same rule holds with the roles of A, Q₁ and B, Q₂ exchanged. Its applications are the **S cuts**.

## 4. The computer part

In each case the edges of the chain, together with the further edges that are known, get one variable each: is the edge in layer 1? There are 80 variables in case 00, 77 in case 10 and 74 in case 11. The clauses are:

| Clauses | Reason |
| --- | --- |
| Number of edges | Euler's formula for each layer, on all 16 vertices and on two or three neighbouring K₄s |
| First in its class | Permuting the vertices of a K₄ and swapping the layers give equivalent splits, and so does the reflection in cases 00 and 11. We look for the first split in each class |
| K cuts | Certain edges form a nonplanar graph, so they are not all in one layer |
| C cuts and S cuts | The two rules above |

In all three cases the clauses are contradictory. ∎

| Case | K cuts | C cuts | S cuts | With their images | Solver |
| --- | ---: | ---: | ---: | ---: | ---: |
| 00 | 729 | 878 | 14 | 18,813 | 4 seconds |
| 10 | 1,519 | 994 | 11 | 64,494 | 42 seconds |
| 11 | 2,313 | 878 | 0 | 104,392 | 3 minutes |

[cuts.txt.gz](cuts.txt.gz) lists the cuts, each with the symmetries that are applied to it.

## Check it

```
python3 check_chain.py lemma       # the lemma in section 2: 10 seconds
python3 check_chain.py cuts        # every cut, from its definition: 10 seconds
python3 check_chain.py solve       # the contradiction: 4 minutes
python3 check_chain.py control     # real splits of the chain: 30 seconds
python3 check_chain.py dimacs 00 FILE   # writes the formula of a case, for another solver
```

It needs networkx, numpy and python-sat. `cuts` and `solve` accept a single case, for example `solve 00`.

- The checker shares no code with the program that found the cuts. It rebuilds the formula, tests every cut from its definition, and uses another version of the SAT solver.
- **Control.** [splits.txt](splits.txt) holds 24 real splits of the chain into two planar graphs. Each is replaced by the first split in its class. They must satisfy all clauses except the C and S cuts, and they do. A separate random search finds a contraction, or a use of the star rule, for each of them. We added this control because our first version of the "first in its class" clauses was wrong: it dropped real splits. All results from that version were discarded.
- **The contradictions were checked too.** CaDiCaL 3.0.1 refuted the three formulas written by `dimacs`, and drat-trim verified each refutation (6 seconds, 87 seconds and 7 minutes). The refutations have 4, 21 and 51 MB and are not stored. `solve` itself takes the solver's word.

## What it does not show

- The theorem is about a smallest counterexample, not about biplanar graphs in general. The chain is biplanar.
- It does not settle eight high vertices. In the main note, [Theorem 11](../FOUR_HIGH_VERTICES.md#theorem-11) uses it for two disjoint K₄s with at most one edge between them. There an unknown 8-critical graph remains possible, and the other graphs on eight high vertices are open.
