# One high vertex has a joint defect budget across all its low components

In any 12-critical graph, a single high vertex a of degree 12+q cannot support arbitrary difficult interfaces independently. Remove a and any collection of its incident low components; colour the rest with eleven colours. There is a simultaneous budget of **q+1** for all the chosen components. This yields a **2Q** overlap-safe charge for extra contacts into low tree components, and forces a degree-12 vertex to be active at a same-side double contact in at most one low tree component. No universal colouring bound is claimed.

## Joint forbidden-colour accounting

Write C_i for chosen full components of the degree-11 subgraph, S_i=N(a)∩C_i and s_i=|S_i|>0. The components have no edges to each other. After colouring the exterior, let F_i be the set of labels c∈[11] which would make C_i impossible to colour if a took c (without yet checking whether c is available at a). Let R=sum_i s_i. At least R−1−q colours are available at a, since it has 12+q−R exterior neighbours. Every available colour must belong to some F_i, or all C_i can extend independently and G is eleven-colourable.

**Local upper bound:** |F_i|≤s_i. If |F_i|≤1 this is immediate. Otherwise fix α∈F_i. Removing α at S_i leaves an uncolourable degree-list assignment. All its lists are tight, so before assigning a, every vertex in S_i has exactly one extra slot and contains every hue in F_i. For each β∈F_i distinct from α, removing β instead adds α and removes β at exactly S_i on those tight lists. Apply the [unique block switch](../2026-12-09-gallai-block-switch/). The signed support is the same for every β; each positive block must carry all |F_i|−1 alternatives in its old palette. Its order is at least |F_i|. The footprint count 2 per switch component plus sum of (block order−2) shows s_i≥ the order of each switched block, proving the bound.

Consequently, for **every** proper exterior colouring,

```
sum_i (s_i − |F_i|) ≤ q+1.
```

This avoids assuming that the difficult colouring or the repeated colours for one component are compatible with those for another. The upper bounds on each |F_i| are independent of the chosen exterior colouring, so structural defects can be charged simultaneously.

## Equality and structural defects

- For s_i=2, equality |F_i|=2 needs an odd path consisting entirely of bridges of C_i between the two contacts. The block-count formula leaves exactly one component and only size-two blocks. Their signs alternate and both boundary edges are positive, so the path length is odd.
- For s_i≥3, equality |F_i|=s_i requires the footprint to be the vertex set of one **clique block**. Every positive block would have order at least s_i, leaving just one positive block by the footprint formula. A negative block needs distinct positive neighbours at all of its vertices, so there is none. That single block must have palette size s_i−1, i.e. be a clique.
- More generally, for a footprint with s_i≥3 not equal to a clique block, the excess s_i−2 costs at least half as much defect: s_i−2≤2(s_i−|F_i|). This is immediate for |F_i|≤1. Otherwise if there are two positive blocks, the footprint bound gives s_i≥2|F_i|−2. If there is only one positive block, there are no negative blocks, and the footprint must be an odd cycle of size at least five with |F_i|≤3.

Hence a degree-12 site can have at most **one** structurally defective component among those with two or more contacts. This includes every same-side double contact in a low tree. In particular the active sets in the [low-tree exterior capacity argument](../2026-12-09-tree-exterior-capacity/) are pairwise disjoint across all low tree components. A full arbitrary low forest is allowed in the joint defect budget, even where different components have different types.

## Global overlap consequences

For a tree C_i, |F_i|≤2 because a positive bridge has just one palette colour; for odd s_i there cannot be a switch on bridges alone and |F_i|≤1. Thus for any high a,

```
sum over its incident low trees C of (s_C(a)−2)_+ ≤ q+1.
```

At q=0 the [individual switch classification](../2026-12-09-gallai-block-switch/) already says every tree footprint has at most two contacts. Summing only over q>0 now improves the global charge from 6Q to **2Q**. For any collection of low trees of total order l_T and component count c_T,

```
9l_T + 2c_T ≤ 2 sum_C |N_H(C)| + 2Q.
```

For triangle-free Gallai components, |F_i|≤3 since block palettes have size at most two; if |F_i|=3 some positive block is an odd cycle of order at least five, so s_i≥5. Consequently (s_i−2)_+≤(3/2)(s_i−|F_i|) in all cases. Grade-zero high vertices again have s_i≤2 by their individual footprints. The analogous global charge is therefore **3Q**, versus 2Q for trees. Arbitrary reuse of high sites is already included. For unrestricted Gallai components the non-full-clique footprints alone cost at most 2(q+1) per high vertex; the exact full-clique footprints need a separate block charge.

The [finite check](verify.py) replays the local forbidden-set assertions on paths and mixed block trees. The global budget is the proof above, not an extrapolation from these controls.

## Routing through the high vertex is legal if its debt is paid

Now choose G smallest-order among biplanar counterexamples. On deleting R={a}∪(chosen low patches), suppose independent exterior classes can be identified planarly in the two pages, using separate pairwise disjoint branch sets through R on each page, or by an exact planar page quotient. The resulting graph is smaller and has an eleven-colouring, which pulls back to the exterior. Let j count guaranteed colour repetitions among exterior neighbours of a (number of neighbours minus number of colours), and call a component paid if some low vertex there has a repeated colour at two of its neighbours in the exterior. A paid component has F_i empty: even after colouring a with any allowed hue, the repeated colour guarantees a strict list surplus at that low vertex, and greedy spanning-tree extension applies.

The same budget gives the sufficient reduction

```
j + sum over paid C_i of s_i ≥ q+2.
```

The ordinary low-only branch-set operation could not delete a high routing vertex. Here its use is justified by the joint palette budget. The low patches may also be any selected induced connected low sets that are pairwise anticomplete, since there is no need for patch maximality in the list argument.

The [39-vertex control](verify-routing.py) has three isolated degree-11 sites x,y,z all adjacent to a degree-12 hub a. A single exterior pair p,q is routed through z on one page and x,a,y on the other. Identifying it pays all three singleton sites, but **no** nonedge routes through the induced low set on both pages without a. Pendant padding fixes the degrees and the layers are literal; this is a reduction control, not a high-chromatic graph.
