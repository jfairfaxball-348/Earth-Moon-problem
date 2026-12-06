# Every completion of the fixed 104-cross-edge split is eight-colourable

Fix the two oriented quadrangulations in the
[104-cross-edge construction](../2026-12-06-quad-cross-sharpness/README.md).
Keep their edges and their embeddings, and add any collection
of legal face diagonals. **Every such completion has a proper
eight-colouring.** This is a statement about this particular
split and these particular rotations, not about other possible
splits of this cross graph or all 104-edge skeletons.

A quadrilateral allows either diagonal, never both in the
same page face. A diagonal supplied by more than one page or
face need be placed only once. There are 104 labelled
placements. For each literal proper eight-colouring of the
base graph add a clause requiring at least one diagonal that
would make that palette invalid. A completion needing more
than eight colours has to satisfy every such clause.

The 185 supplied palettes exclude all possible completions
when combined with the legal-placement clauses. Independent
standard-library replay checks the full spherical rotation,
checks every palette on both base pages, enumerates exactly
the diagonals and their pairwise incompatibilities, then
rejects the resulting 292-clause Boolean system by unit
propagation. No model status or timeout is assumed as evidence.

```sh
python3 verify_quad_completion.py fixed-eight.json
```
