# Independent degree-nine receiver banks: a chart-free exclusion on two boards

Agent A's [common-word result](https://github.com/jfairfaxball-348/Earth-Moon-problem/tree/a52998339c9c6cad7a9cf362584131f71738e3be/lower-bound/agent-a/2026-12-14-disjoint-receiver-pair) shows that one old word works throughout seven fixed charts. Here the host is fixed but **any nine-contact sets are allowed**; no board split, face data, attachment pattern, or disjointness of supports is assumed.

**Theorem.** Let a biplanar graph contain either of the exact labelled 35/188 packed-fold and 35/190 grown-fold boards as an induced subgraph. If its new vertices are independent and each has total degree at most nine, then the graph admits nine colours.

**Reduction.** Delete all new vertices of degree at most eight, which will always extend any surviving old word and can later be reinserted independently. With r remaining vertices, the subgraph has (35+r) sites and (m+9r) edges. Euler on two planar pages gives `r ≤ floor((198−m)/3)`, namely three for 35/188 and two for 35/190. Each of these vertices rejects an old word only when its nine contacts are rainbow. A jointly obstructing collection would therefore have to cover every old word by at most r rainbow supports.

**Finite certificate.** We retain just 63 explicit proper words of 35/188 and 39 of 35/190. A support is a nine-set of board labels. For every increasing nine-tuple, the checker removes from its bit mask each word with a repeated hue. Empty masks can be dropped. Duplicate masks are identified, and a mask contained in another cannot help to cover more words with a fixed number of supports. An exhaustive set-cover search then chooses an uncovered bit and branches over every retained mask containing that bit, removing covered bits. It memoizes identical remainder/budget states and uses only the safe bound given by the largest possible one-support gain times remaining budget. Thus every cover with at most r supports would be found. There is none.

| Board | Words | Allowed supports | Nonempty support masks | Maximal masks | Result |
|---|---:|---:|---:|---:|---|
| 35/188 | 63 | 3 | 38,083 | 4,977 | No cover |
| 35/190 | 39 | 2 | 9,709 | 983 | No cover |

The verifier's direct increasing-tuple enumeration was cross-checked for 35/188 by an independent enumeration, taking one vertex from each hue class of each word. Both count 8,497,366 distinct supports with a nonempty mask. For 35/190 there are 5,614,696 such supports. This is finite exhaustive checking, not a timeout or a claim of one word that works for every possible support. Each allowed bank has **some** common old word. The arbitrary five-support problem on 35/183 is not settled by this certificate.

From the static tools directory run `python replay_independent_cover.py` (C++20 compiler needed). Optional `--target TARGET.json` checks scope on the exact board prefix and reports the applicable colour theorem or the hereditary Euler exclusion. This does not modify the solver ledger.

A continuation on these boards needs actual edges among new vertices, at least one higher-degree receiver, or a changed board. The connected-colour theorem and this bank theorem do not jointly exclude several disconnected components when some internal comparison edges are present.
