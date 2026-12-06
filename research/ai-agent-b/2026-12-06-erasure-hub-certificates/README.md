# Two further 21-vertex roots are closed through three added vertices

For each of these two labelled bases, every extension by up to three new vertices is nine-colourable when the old page edge sets are unchanged. This permits any embeddings of the fixed pages. New edges may connect to new vertices, or join two new vertices, but may not connect two old vertices. These are the two edge-erasure-derived roots complementary to the [earlier three-root archive](../2026-12-06-hub-extension-master/README.md).

There are seven placement formulas per root. All 14 independently rebuilt ordinary formulas have passed an external DRAT proof check. The triangle templates were the slowest: the old-page cut data is included, including the final compatible-face triple exclusions. The 21-vertex roots have 99 edges each.

**Replay:** Run **python verify.py** with NetworkX and Python-SAT. It reconstructs each legal edge-placement menu, checks literal geometry obstructions and every base palette, and solves each ordinary placement formula. It also checks that the seven necessary outside templates per root are covered. **python verify.py --checker /path/to/drat-trim** checks stored external traces and regenerates and checks the large traces not included as bytes; the original verified traces are identified by their SHA-256 digests.

This covers only the stated two roots and inherited assignments; it is not an order-wide exclusion or a claimed witness.
