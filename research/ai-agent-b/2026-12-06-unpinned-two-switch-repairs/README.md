# No unpinned two-edge repair on two old roots

For the labelled roots root-02 and root-03, replace at most two old edges by an equal number of different old edges, then add a universal apex. **There is no ten-colour witness anywhere in these two repair scopes.** There is no fixed old nine-colour palette, restriction on page reassignment, or sampling of the replacement edges.

Indeed any biplanar cone here is saturated and must be five-connected; its old graph must be four-connected. Each original root has a labelled two-vertex cut whose deletion separates the named old sides. One added edge, or two added edges of which only one crosses those sides outside the old cut, cannot repair four-connectivity: deleting the cut and the endpoint of the sole crossing edge still disconnects the old graph. Thus both old substitutions must add edges across the named bipartition, and our variable set includes every such edge. It also includes every possible retained old edge, with all possible pairs of old deletions.

The two ordinary SAT formulas require exact old edge count, two substitutions, the minimum old degree five forced by two triangulated pages, and cuts implied by four-connectivity. Each additional palette clause says the selected old edges must violate a particular assigned eight-colouring. Any non-eight-colourable graph satisfies all of these clauses, regardless of how the palettes were found. The complete two formulas are refuted: root-02 uses 1,204 palettes and 26 cut clauses, and root-03 uses 1,359 palettes and 21 cut clauses. Thus each potential repaired old graph meeting the necessary geometry conditions is still eight-colourable and its cone is at most nine-colourable.

The evidence records no unresolved geometry or colour probes in either completed scope. It does not cover three substitutions, other roots, or additions other than a universal apex.

Replay with Python 3, networkx, python-sat, and an external drat-trim executable:

    python verify.py --drat-trim /path/to/drat-trim
