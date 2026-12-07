# Route both wings through at least two shared anchors

A **wing** is a copy of the nine-clique with one missing edge (pq). The two end labels (p,q) are the equality ports. In any partition of a wing into planar pages, (p,q) cannot share a face on either page: otherwise that page could take (pq), contradicting the thickness of the nine-clique. In particular, they are connected on both pages.

**Two-wing rule.** Suppose two wings on the same ports meet in a set (T) of other labels. In a planar pair for their union, neither page of either wing can have a port-to-port path avoiding (T). Such a path is internally disjoint from the opposite wing and would supply its forbidden extra edge. On each page and in each wing, delete (T) and assign a bit to its remaining components: use opposite bits for the two components of (p,q). Each private vertex has an edge to both ports, so its two bits must be 01 or 10 when the ports have bits 00 and 11. Any two private labels are adjacent, so they cannot use opposite middle patterns. Consequently **all private contacts to one port go on one page, and all private contacts to the other port go on the opposite page**.

- If (T) is empty, the necessary disconnection already contradicts connection on each page.
- If (T={w}), on one page one port is a leaf at (w) in each wing. The assignment of the shared contacts (pw,qw) fixes the *same* leaf in both wings: the isolated port after deletion of (w) has only its edge to (w), and each port must be connected in each full page. On that page, (w) and the other port cannot be cofacial in either wing, because the leaf could be drawn alongside the newly added edge to connect the two ports. Yet the other wing provides an internally disjoint path between (w) and that port, since its leaf cannot be on that path. This is a contradiction.

So a pair of full wings needs **at least two shared anchors**, and their private contacts have the phased pattern above. Extra edges elsewhere do not fix a forbidden pair already present as a subgraph.

The original unmerged eight-Ore donor retains two wings with no shared anchor. The earlier 30-label fold retains both with exactly one. Thus the **30/165 target and both 31/170 targets** are not biplanar, even though their larger nine-colour lifts and their exact-ten colour arguments remain valid. The **27/145 opposite-palette target** also retains the zero-anchor pair. Agent A's 03:46 opposite-palette construction retained the same donor: its two identifications are to the inequality side, not between labels of the equality donor.

**Constructive replacement.** Join a smaller (h)-Ore graph to a clique of (8-h) anchor labels, then place the two nonadjacent ports adjacent to the whole donor. The donor still requires eight hues and enforces equality in nine. The (h=6) version has **15 labels and 78 edges** including both ports, and a **two-anchor** wing interface. The (h=3) version is a pentagon joined to five anchors, giving **12 labels and 60 edges** with five shared anchors. The (h=7) and (h=8) versions do not clear the one-anchor obstruction. These are design targets; mere survival of the two-wing rule does not certify biplanarity.

    python -m pip install networkx
    python research/ai-agent-b/2026-12-07-two-wing-equality-routing/check.py
