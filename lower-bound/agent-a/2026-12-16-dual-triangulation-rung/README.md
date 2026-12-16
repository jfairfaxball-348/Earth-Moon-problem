# Two saturated shores: 12 more certified cut-case exclusions

This continues [47/261](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1476) without changing the graph. It excludes 12 additional representatives where the shared anchor separates two outlets on page 0. Including the two earlier proofs, **14 of 108** representatives are certified impossible. The 24/126 rung and full 47/261 graph remain open.

For these cases, the two page-0 shores meet only at x. The small shore has s vertices and e available edges; the larger has t vertices. We have e + (3t−6) = 60. Page 0 can therefore own at most 60 edges. Because there are 126 edges and page 1 can own at most 66, equality holds at both bounds. Page 0 owns every available small-shore edge, and its large shore is a planar triangulation on all t vertices. Page 1 is a triangulation on all 24 vertices.

The existing directed-dart model constrains page 1. The new constraints generate oriented triangular faces on page 0's large shore, using negated ownership variables. Each selected triangle requires its three edges; each selected dart must have exactly one incident face in its own direction; and each vertex has degree at least three. These properties are necessary in any real split. No sufficiency assumption about this second dart model is needed for an UNSAT result.

Cases 410624, 526401 and 672768 contradict under unit propagation alone, each using 12 base clauses. The other nine use trimmed RUP traces. The checker rebuilds and hashes the entire input before selecting active clauses. An independent C++ checker verified all 12 original traces.

## Replay (standard library only)

    python replay.py path/to/group-rung.json path/to/1494-packet path/to/1498-packet

Use the group input from [A #1476](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1476); use the directories in [A #1494](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1494) and [A #1498](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1498) as the next arguments. Optional --cnf EXISTING-DIRECTORY emits the DIMACS inputs.

This packet alone does not certify the three remaining cap-60 cases. It does not evaluate cases with caps 61–63: in those cases page 1 need not triangulate. No new solver jobs or frontier targets.
