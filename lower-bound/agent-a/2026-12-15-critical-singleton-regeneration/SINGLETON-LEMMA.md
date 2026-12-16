# A shorter proof with a stronger conclusion

For a graph G with marked old vertices B, the following are equivalent for nine-colourings:

- Every vertex v in B can be the **only vertex of one hue in all of G**.
- Every nonempty independent set I contained in B can be **exactly one hue class in all of G**, not just after restriction to B.

The reverse direction uses singletons. For the forward direction choose v in I and a proper colouring in which v is alone in hue h. Recolour the other sites in I to h and leave every other vertex unchanged. No vertex outside I has hue h, and I is independent. This is a sufficient universal replay from only |B| words, regardless of how much the exterior interacts.

The supplementary 37 whole-graph words meet this stronger hypothesis for the same 39/215 graph. Each selected old site is alone in hue 8 even when the two receivers are included. Hence the 19,657 independent old classes all occur in the whole graph with **neither receiver in the designated colour class**. This proof does not require testing all 19,657 lists; the original enumeration remains a separate cross-check and counts the affected classes.

Run `python replay-whole-graph-singletons.py`.
