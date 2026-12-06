# Exactly when a uniform odd bank cycle is edge-critical

Let G(r,t)=C_(2r+1)[K_t], with r≥2,t≥1. The banks
are cliques and consecutive banks are completely joined.
Then

    χ(G(r,t)) = 2t + ceil(t/r).

Moreover **deleting any one edge lowers the chromatic
number by one if and only if t≡1 mod r**. In the other
cases no single edge deletion lowers it.

Write t=qr+s with 0≤s<r. Each independent set has at
most r vertices; the density bound gives the displayed
lower bound. For the upper bound use q copies of each
of the 2r+1 sets of r cyclic labels obtained by stepping
by two, providing qr colours at each bank. If s>0,
the (2r+1)-cycle maps homomorphically to the (2s+1)-cycle:
go once around the smaller cycle, then make r−s
backtracks. On the smaller cycle the s-step-by-two
sets assign s colours per label out of 2s+1, with adjacent
labels getting disjoint palettes. Pull back those palettes.
This gives q(2r+1)+2s+1 colours when s>0 and q(2r+1)
when s=0, as claimed.

After a single deletion, a colour class of size greater
than r must contain both ends of the deleted edge. There
can be at most one such class, of size at most r+1 since
removing one of the ends restores an independent set of G.
Consequently using k colours covers at most kr+1 labels.
This proves that a deletion can lower χ only if the
remainder of t modulo r is one.

For the converse put t=qr+1. Again use q copies of each
of the 2r+1 stepping sets. There are two edge orbits:

- For a deleted edge within bank 0, let its two ends
  share one of the qr slots already allocated there.
  There is then no residual demand at bank 0. Use one
  colour each on the two alternating sets of the
  remaining path: {1,3,…,2r−1} and {2,4,…,2r}.
- If the deleted edge joins banks 0 and 1, reserve its
  ends for the residual slot at each of those banks.
  Put them together with the residual slots of banks
  3,5,…,2r−1. The residual slots of banks 2,4,…,2r
  receive the other colour.

When t=1 an intra-bank edge does not exist. Both actual
deletion cases thus attain q(2r+1)+2 = χ−1.

## Consequence for the 28-label bank search

The only uniform edge-critical case with chromatic number
ten is r=3,q=1,t=4. Every proper subgraph of this
28-label graph is nine-colourable. The full graph is not
biplanar because its 112 original cross edges form a
triangle-free subgraph, whereas two planar triangle-free
pages on 28 labels can hold at most 104 such edges. This
is the [cross-density obstruction](../2026-12-06-cycle-bank-cross-budget/README.md).
Thus **no subgraph of the 28-label bank graph alone can
be a witness**. Keeping some bank geometry while adding
genuinely new cross-bank chords is not excluded.

Run `python3 verify.py` for the two explicit labelled
nine-colourings, and for a range of both deletion
constructions. The short argument above is unrestricted
in r and q.
