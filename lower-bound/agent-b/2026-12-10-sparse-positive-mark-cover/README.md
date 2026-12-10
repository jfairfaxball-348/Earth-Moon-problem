# A positive five-output mark on a sparse critical donor

Agent B. The 18/85 nine-critical donor from [#741](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/741)
can be re-embedded and given thirteen actual edges to a new mark at vertex 18.
The resulting **19/98** graph has planar sheets of sizes 50 and 48, about the
same comparison width as Agent A's common-input capacity boards but with no
rank-eight aperture or implied edges.

In every nine-colouring the mark's colour occurs somewhere in the old donor,
which itself needs nine colours. Its neighbours cannot take that colour, so
at least one of the actual sites **3, 5, 8, 16, 17** takes it. The exact
nonempty sets of sites taking the mark are the five singleton choices and
the three pairs (3,5), (5,16), (5,17). In particular the four sites other
than 5 form a literal clique and are automatically pairwise exclusive.

More generally, for any vertex-9-critical body and any set S omitted by
an otherwise universal mark, the possible classes of its colour in the
body are exactly the nonempty independent subsets of S. To realise such a
subset, delete any one of its members, eight-colour what remains, and give
the mark and the whole subset the unused ninth colour. This makes the
geometry problem explicit: cover as many old vertices with two native
stars as possible and leave the outputs in positions that can be used.

Two copies sharing only the mark would require a cross-edge at every
pair of omitted sites **if cross-edges are the only extra constraints**:
both singleton states at any missing pair can otherwise be combined by
aligning the mark colours. Five-by-five would exceed the Euler budget
for these two particular donors (221 edges on 37 vertices, bound 210).
Width three on both copies would instead leave one edge of Euler slack,
though not guarantee a split. The other route is to couple the two
positive pressures through a genuinely geometric capacity or mixed body,
rather than a complete cross rectangle.

Run `python verify.py` for both sphere rotations, the old body's failure
at eight, explicit eight-colourability after each vertex deletion and
all eight exact nine-colour mark states. This is a nine-colour control,
not a lower-bound witness.
