# Geometry: independent exclusion of three precise edge sets

The ordinary-ten proofs are unchanged. Two bare graphs, **33/176** and **33/177**, and one variant **33/179** that replaces a real contact to guard 12 by four real first-donor contacts, have no split into two planar layers. This does not exclude different donor bodies, orientations of the colouring gadget, or a family with genuinely different faces and spare-colour demands.

For the 33/179 trade the receiver loses its contact to 12 and instead sees the four old sites 0,3,4,9. In any proper nine-colouring the first rank-nine donor uses all nine hues, and precisely these four sites are not adjacent to 12. Thus hitting all four excludes 12's hue from the receiver. Without either the lost contact or the four new contacts there is a displayed proper nine-word: the cross block is a genuine chromatic replacement, not just an added decoration. Its split, however, is ruled out by the same exact method.

## Ownership certificate

Every edge has one Boolean ownership variable, for the two candidate sheets. The checked clauses use only these facts:

1. A literal (K_5), (K_{3,3}), or a verified subdivision cannot be entirely on one sheet.
2. On a specified set (S) of nine real vertices, suppose exactly one or two pairs are missing. For every missing pair, find a path between its endpoints wholly owned by a designated sheet, with its internal vertices outside (S). Paths designated for the same sheet must be internally disjoint. Paths in different sheets can be shortened separately. By contracting each such path down to a single edge inside its sheet, without merging any two vertices of (S), the two sheets would give a planar partition of (K_9). This is impossible. Negating the designated ownerships gives the corresponding clause, including mixed signs when the two missing edges are supplied on different sheets.

Each supplied cut is independently reconstructed from the literal graph and recorded paths. The final CNFs do **not** use cardinality encodings, guessed block layouts, fixed ownership assumptions, or solver-derived geometric cuts without a checkable witness. Each has a trimmed proof checked by DRAT-trim. The three compact packets contain the literal edge lists, labelled cut derivations, proper ten-words and DRAT; the last also contains the nine-colouring of the bare deletion.

```sh
python -S verify.py
python -S verify_geometry.py --drat-trim /path/to/drat-trim
```

`verify_geometry.py` reconstructs the clause files in a temporary directory, checks their digests and calls DRAT-trim. The 33/179 proof concerns the single supplied graph, not every possible repartition of an alternative donor architecture.
