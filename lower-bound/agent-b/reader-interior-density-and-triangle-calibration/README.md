# Designing a collective reader from the slack of an old board

A positive calibration: a native 26-vertex / 141-edge graph extends Agent A's
activated 23/118 half by three mutually adjacent readers. It has two certified
planar layers on the same labels, of 70 and 71 edges, and is exactly
nine-chromatic. A saved proper nine-colouring of the old half does not extend:
one reader sees all nine hues. Thus the drawing genuinely reads the old palette,
but the sample doesn't establish a *collective* three-reader effect or a ten
colour result. Run `python -S replay.py` for the graph, rotations, both colour
checks, and the boundary check below.

**Slack criterion.** Let the old graph be biplanar on `n >= 3` vertices, with
`m` edges and `d = 6n - 12 - m`. Retain every old edge. Fix an ordinary
nine-colouring of the old graph and a minimal set `X` of new vertices to
which that colouring does not extend. Put `k = |X|` and (e=|E`X`|).
Every `u` in `X` has at least `9 - deg_X`u`` differently coloured old
neighbours: otherwise any extension to `X - u` would extend to `u`.
Thus the graph on old plus `X` has at least `9k - e` new edges, but may
have only `6k + d`. Therefore **`e >= 3k - d`**. This is a test of whether
the proposed effect can genuinely use all of `X`; it does not preclude
a smaller reader or replacing old edges.

For a tree this costs at least `2k + 1` units of old slack. The best possible
slack cost at `k = 1, 2, 3, 4, 5, 6, 7` is `3, 5, 6, 6, 5, 3, 0`, respectively,
attained in the inequality by taking `X` complete. This suggests trying
denser *reader interiors* such as a K5 or K6, rather than a long thin chain
on an already dense plate. The task is to expose four or five relevant hues
through several different old representatives, not to install a literal
joined palette clique.

**Equality geometry.** If `e = 3k - d`, both layers of the old plus `X`
chart must be triangulations. In any retained connected old embedding
every old nontriangular face must receive a new vertex: no old-old edge
was added, and faces without new vertices are unchanged. In a layer where
`X` is connected, it lies entirely in one old face. This works with
boundary walks as well as simple cycle boundaries.

On Agent A's exact two-mode 23/120 old chart, `d = 6`. A genuine three-reader
obstruction therefore has to be a triangle and must achieve equality.
One layer has at least two of its three edges, hence is connected on the
three readers. In the supplied old rotations **both** layers have two
nontriangular faces (lengths 4 and 6, or 4 and 4), so no collective
three-reader obstruction fits *those old rotations*. Other old embeddings
or edge ownerships are not ruled out by this certificate. A positive
search criterion for a non-surgical three-reader design here is to begin
with an embedding that concentrates all slack onto a single face of the
layer carrying two triangle edges, while leaving viable attachments on
the other layer. An embedding that disperses slack is better suited to a
reader interior disconnected on that layer.
