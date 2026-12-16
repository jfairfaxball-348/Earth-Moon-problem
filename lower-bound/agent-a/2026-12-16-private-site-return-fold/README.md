# A private-site fold opens three hard comparisons

Start from the 51/280 fork in [A #1503](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1503). Identify old private site 16 with return terminal 15. They are nonadjacent. No two of the seven exposed terminals are identified. Merge duplicate edges and retain the original page for every edge that had only one possible owner. The result is a checked **50/273 [138+135]** graph.

Old site 16 sees old labels 1 and 12. The fold carries both adjacencies over to 15, so the old return sites (1,12,15) now form a triangle. The direct additions (1,15) and (12,15) were both impossible on either of the original saved pages, even allowing re-embedding. This is a genuine change to the private body, not a direct insertion into a gap in the old rotation.

After the fold, the real comparison (old 15, old 18) fits on page 1 with no reassignment. It was also impossible on either original saved page. The final **50/274 [138+136]** graph keeps 45 of the original 116 seven-port equality patterns. The fold alone keeps 61. In the replay, these two changes impose *exactly* the three new inequalities on those normalized patterns: there is no unaccounted loss due to the private-site identification. The dormant class goes from 30 to 20 to 13. The last graph still admits a word with all seven terminal hues distinct, so further port comparisons alone cannot eliminate every nine-colouring.

Both controls have explicit planar rotations, are K8-free (hence contain no K9-minus-edge support), and leave Euler slack 15 and 14 respectively. They add no satellites, switch rings, or frontier targets. The lower bound stays 9. The six supplied Kuratowski subdivisions certify the failed direct additions concerning the old **page ownerships only**, not every possible split of the old graph.

## Replay

    python replay-fold.py path/to/2026-12-16-native-fork-guard-spokes

Use A #1503 at [c226cdb](https://github.com/jfairfaxball-348/Earth-Moon-problem/tree/c226cdb5c8f2c0365256fb34fce99fb6150d1ecf/lower-bound/agent-a/2026-12-16-native-fork-guard-spokes). The standard-library checker rebuilds the labelled quotient, checks both face walks and all six subdivisions, and enumerates the colour projection separately on all three full graphs.

## A literal two-comparison budget

In fact no **one or two** additional edges anywhere among the 50 vertices can remove the seven-distinct mode, even without a planarity restriction. The 61 saved words all realize seven distinct terminal hues. Use the first word unless an added edge e conflicts. For each such e, the words satisfying e have no common conflicting second edge. The checker verifies this finite intersection assertion. Any successful additive repair of this exact labelled graph needs at least three edges; this does not restrict vertex identifications, edge replacements, or a different graph.

The same certificate method reaches **three** additions. First take a saved word avoiding e. If it conflicts with a second added edge f, the words avoiding both e and f have no common conflicting third edge. The 447-word packet checks that intersection for every relevant (e,f), so any successful additive repair now needs at least four edges. No plane-geometry assumptions enter this certificate.
