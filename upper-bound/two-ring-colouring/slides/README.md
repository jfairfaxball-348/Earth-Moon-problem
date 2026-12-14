# Seven slides suffice on the 642-vertex example

**Result.** In every induced subgraph of the [642-vertex control](../moving-vertex/blocked.json), take any proper eleven-colouring leaving any one vertex blank. At most **seven slides**, followed by filling the blank, suffice to finish. The corresponding bound for the [162-vertex control](../moving-vertex/example.json) is nine. The bounds need not be optimal. The particular colourings in the earlier note each take only two slides.

This addresses a limitation on [pages 7 and 10 of the earlier note](../moving-vertex/report.pdf). The 642-vertex example admits seven colours, but a fixed colouring of the high vertices can prevent completion. It also defeats the earlier transfer inequalities by an exact margin of −4009/45. Here all vertices can change colour. We prove a uniform repair guarantee without needing those inequalities.

## Three slides on four vertices

Let G be any finite simple graph, k the number of colours, and J any induced subgraph. Use degrees in G for all tests. A slide from blank x to y transfers the colour of y to x, leaving y blank. It is legal when y is the only neighbour of x with its colour. Call such a neighbour a singleton. If a colour is missing at the blank, fill it immediately.

Suppose three singletons a, b, c at x induce the path a–b–c. Assume d(a), d(c) ≤ k and d(b) ≤ k+1. Their colours A, B, C are distinct.

* If any direct slide to one of the three leaves a missing colour, we are done.
* Otherwise after the direct slide to a, every colour occurs exactly once around a. The same holds at c after its own direct slide. In particular b is the only neighbour of each tip with colour B before any slides.
* After a direct slide to b there is at most one extra colour occurrence. Interchange the names of the tips if necessary so that C occurs only once at b.
* Start again from the original state. Slide along x, a, b, c in that order. The first slide is legal by hypothesis and the second by uniqueness of B at a. At b the colours visible are exactly those after the direct slide to b, with the colours at x and a exchanged. Thus the third slide is legal. Now B is missing at c. Vertex b has changed colour, x has A, and a is nonadjacent to c. Fill c with B.

The direct slides above are alternatives checked from the starting state. Only the chosen path counts towards the bound.

## Propagating the guarantee

Start with no certified vertices. At round i, starting with i = 1, use only earlier rounds. Certify x if d(x) < k or if **every** subset of its as yet uncertified neighbours of size max(0, 2k − d(x)) contains such a path. This includes the case in which no subset of that size exists.

**Claim.** A blank at a vertex first certified at round i can be repaired in at most i + 2 slides in every J as above.

If no colour is missing, at least 2k − d_J(x) neighbours are singletons. A colour used r ≥ 2 times accounts for r positions and r−1 extra occurrences, and r ≤ 2(r−1). Thus at least 2k − d(x) singletons remain even under the weaker bound from G. A singleton certified earlier allows one slide and induction. Otherwise the singleton set contains a tested subset, hence a three-slide repair. Inducedness ensures every tested path in J retains precisely its required edges. The argument never prescribes colours on the exterior.

If the rounds exhaust G, inserting vertices in any order and repairing the new blank each time gives a k-colouring. More generally a vertex-critical obstruction cannot contain even one certified vertex when the test is applied to that graph. This is a sufficient test. For example K₁₂ has no qualifying path at k = 11.

## Finite verification

Run `python3 -B -S verify.py` here and compare with [checks.txt](checks.txt). The verifier reuses the graph reconstruction in [moving-vertex](../moving-vertex/verify.py) and ignores the stored colourings. It enumerates singleton subsets as bit masks and audits the positive results a second way by enumerating unavailable neighbours and pairing path tips. The counts are synchronous.

| Graph | Newly certified vertices in successive rounds | Unresolved |
| --- | --- | --- |
| 642 | 50, 106, 169, 261, 56 | 0 |
| 162 | 4, 5, 6, 13, 32, 67, 35 | 0 |

The exploration started by tracking repeated colour classes and possible omissions around each facial cycle. Keeping just the three-vertex path constraint suffices for these guarantees. No linear optimisation is needed. The criterion cannot be universal on its own. In a graph with degrees at least k and with at most one neighbour of degree at most k at each vertex, it has no first round.
