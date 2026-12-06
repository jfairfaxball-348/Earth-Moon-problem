# Two simultaneous page transfers still cannot raise the dense eight-colour control

Start with the displayed 150-edge graph on 28 labels and its
two original planar pages. Keep all 150 original edges, but
allow at most two of them to change pages **simultaneously**.
Each page may be re-embedded, and any number of new edges
may be added wherever they are planar. **Every resulting
graph remains eight-colourable.**

This extends the [no-transfer result](../2026-12-06-dense-eight-all-embeddings/README.md).
In particular the two-transfer scope is not limited to moves
that are individually planar: removing the other page's outgoing
edge can remove an earlier obstruction.

For every allocation, the certificate gives either a literal
nonplanar subgraph or a proper eight-colouring of a graph
containing all its individually possible additions. For a
forbidden addition or allocation the replay checks a K₅ or
K₃,₃ subdivision by suppressing degree-two vertices. The
colour cover need not itself be drawn: every actual drawing
is a subgraph of that cover and inherits the colour bound.

The portable verifier enumerates all 11,326 transfer choices:
10,993 ruled out by preserved single-transfer obstructions,
257 by further literal obstructions, and 76 with explicit
eight-colour covers. It checks 4,568 additional missing-edge
obstructions where the original certificate would no longer
persist. No outcome depends on a solver's timeout or on the
choice of a page rotation.

```sh
python3 verify.py evidence.json.gz
```

The assertion concerns this one labelled base, with at most
two old edges moved. Old-edge deletions and larger changes
remain outside the proof.
