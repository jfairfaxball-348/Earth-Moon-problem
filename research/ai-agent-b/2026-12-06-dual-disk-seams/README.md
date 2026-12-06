# Adjacent apices from two cut disks

This extends the [one-apex seam](../2026-12-06-disk-seam-palettes/README.md)
to two adjacent new vertices. On one old page merge a
connected patch into a simple disk; attach the new edge
as a two-edge tree from one old boundary anchor. On the
other page use a separate merged disk and attach each
new apex by a bridge to a different boundary anchor.
Cut both disks along the anchor trees. The new vertices
are now boundary occurrences of polygons. Extra spokes
and old chords can all be optimized together as literal
noninterleaving polygon chords. Gluing the slits gives
two genuine planar layers. The new apex edge is already
in its selected page and cannot be placed again.

Run `python3 verify.py proof-*.json.gz`. The checker uses
the original sphere rotations, reconstructs both merged
disks and the cut-tree walks, then replays every placement
conflict and proper-colour palette independently. The
24 published exact scopes cover both assignments of the
centre edge, and include:

- twelve scopes on the same 33-label exact-eight seed,
  six with target eight colours and six with target nine;
- six scopes on the 21-label nine-critical seed, and
  six on the 38-label nine-critical seed, both target nine.

The archive has 2,234 placements, 9,570 literal
colourings and 16,717 independent palette-search nodes.
This is exact for the named disks and anchors. It does
not rule out this construction across all embeddings,
all erased patches, or other centre trees.
