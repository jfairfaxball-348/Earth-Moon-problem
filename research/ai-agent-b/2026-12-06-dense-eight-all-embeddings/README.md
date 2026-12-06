# Re-embedding either dense eight-colour page does not help

Keep the 150 original edges of the
[28-label exact-eight control](../2026-12-06-near-tight-cross-lifts/README.md)
assigned to their original pages. The pages may be re-embedded
arbitrarily, and any number of new edges may be added. **Every
such biplanar extension is still eight-colourable.** Moving or
deleting original edges is not covered.

There are 228 pairs missing from the base graph. For 225 of
them the certificate gives a literal Kuratowski subdivision
in each page with that one edge added. Thus they cannot appear
on either page in any extension, even if the embedding of the
retained edges changes. This leaves only three possible new
edges. The graph of all 150 old edges and all three remaining
edges has a proper eight-colouring. This last graph is used
only as a colour cover; the three edges need not all fit
simultaneously.

The portable verifier starts from the exact edge lists and
checks every candidate missing pair. It reconstructs all 450
literal subdivisions by suppressing their degree-two vertices
and checking the resulting K₅ or K₃,₃. It also verifies the
proper eight-colouring of the 153-edge cover. No choice of
a rotation or planar-embedding algorithm enters this replay.

```sh
python3 verify.py evidence.json.gz
```
