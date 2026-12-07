# Recolour before identifying the target labels

The [first colour-safe compactions](../2026-12-07-colour-safe-target-compaction/README.md) used a fixed ten-colour word. A stronger step asks whether a *different* ten-colouring can put two nonadjacent labels together. If it can, identify the labels and keep one actual edge per image. Ten remains an upper bound by the new word; any nine-colouring of the quotient would pull back to a nine-colouring of the original exact-ten target.

The [25-label overlapping-shell target](../2026-12-07-shared-shell-cover-exchange/README.md) yields a **24-label, 129-edge exact-ten target**, three edges below its combined planar caps. The [37-label overlapping-shell ring](../2026-12-07-cross-agent-odd-shells/README.md) yields a **33-label, 185-edge exact-ten target**. Both constructions include a verified change of the upper colour word before identifying labels.

The new physical lifts still admit nine colours. Run `python check.py` with NetworkX and python-sat installed to replay the two known exact-ten parents, every intermediate recolouring, both final edge images and the actual planar layers.
