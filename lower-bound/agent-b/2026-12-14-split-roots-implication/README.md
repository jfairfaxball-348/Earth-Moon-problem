# Exact-ten arms with split shared roots

These graphs require exactly ten colours. Their biplanarity is not certified.

Each box has an old nine-site arm with a single missing pair (xy), and a reference (p). In a 9-colouring call the arm deficient if (x) and (y) match, full otherwise. When full, (p) must take the local name's hue. A flag comparison forbids two deficient arms when their actual (x) labels coincide. A reference comparison forbids two full arms when their actual name labels coincide.

Two alternating signed triangles meeting at their centre force opposite states there. Only six actual comparisons are needed. The (x) labels need agree only within a connected flag-comparison component, and the names only within a connected reference-comparison component. The saved constructions split these shared sites by role, so the geometry no longer has to glue every arm to the same three roots. The colour proof checks physical label equality, not virtual edges or conditional palette aliases.

The 39/211 and 40/213 targets pass the literal linking screen; bounded owner searches have not produced complete splits. Replay reconstructs every edge, checks all projected assignments, and verifies the explicit proper ten-colourings. Run `python -S replay.py`. The repeatable quiet three-name geometry is a separate result.
