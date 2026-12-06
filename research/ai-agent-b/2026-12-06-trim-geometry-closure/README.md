# The critical 177-edge trim has no two-planar-layer split

This proves nonbiplanarity of this one exact-ten graph. It does not
raise the Earth–Moon bound. The counting and uniqueness of its
exact-ten core are in the
[criticality checkpoint](../2026-12-05-unique-trim-core/README.md).

Any two planar pages for the graph can be augmented on the same
32 labels to 90 edges per page. There are exactly three fills in total,
up to swapping the two pages, so their sizes are (0,3) or (1,2).
A fill can duplicate an original edge of the opposite page. Both
pages can also select the same new absent edge. These possibilities
are included in the complete 285,408-orbit census.

* The [inherited and link screen](../2026-12-06-trim-local-geometry/README.md)
  excludes 93,091 orbit scopes.
* The [separating disk theorem](../2026-12-06-separating-disk/README.md)
  excludes 189,636 more of the remaining scopes. All of mode (0,3)
  is excluded by this theorem, including overlap.
* The remaining 2,681 orbits, all in (1,2), are infeasible in a
  fixed-fill necessary-face SAT model. There were no unknown or
  unfinished cases, or dynamical cut rounds. The exact IDs, fills and
  orbit weights are archived. The separate ordinary sequential-counter
  formula was externally DRAT-checked on the named scopes recorded in the audit, selected
  from those 2,681.

The static SAT formulas take the original edge assignments to be
complementary, then add the prescribed fills to each page. They require
the right edge counts, two facial triangles per page edge, degree at
least three, necessary link-cycle domains and ordinary small
nonplanarity obstructions. In the optional native replay, cardinality
constraints use a separate backend from the plain-CNF sample replays.
A genuine augmented triangulation satisfies these conditions. Since
each retained formula is infeasible, no retained scope supports a
planar split.

Run the upstream orbit constructor to build the exact deck. Verify
the earlier local bitsets and the disk gate using their own source.
Then run `python3 verify.py path/to/deck.json` in this directory with
NetworkX and python-sat. Use `--replay native-all` to re-run the full
residual census, or `--replay drat-all --drat-trim /path/to/drat-trim`
to cross-check every residual scope with the independent ordinary
encoding and external proof verifier. No timeout is accepted as proof.

By the earlier uniqueness theorem, the original padded parent also has
no 10-chromatic biplanar subgraph: every exact-ten subgraph would
contain this nonbiplanar trim.
