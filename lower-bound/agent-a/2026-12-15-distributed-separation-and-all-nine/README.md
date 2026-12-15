# An actual outlet separation is necessary; all nine seam edges now have a partial drawing

This strengthens [A #1478](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1478) for the same [47/261 candidate](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1476). It does not assert that either the 24/126 group or the full graph has a split.

**Theorem.** Some group page must separate two of its three lane-2 outlets after deleting the common anchor x. Merely detaching a still connected outlet component from x cannot replace that separation. Thus the ten detachment-only rows of [A #1480](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1480) are no longer a separate proof obligation. The 192 canonical separation cases remain.

## Proof

Suppose all three outlets of each group stay connected outside x on both pages. Keep the definitions and face budget of #1478: each group has total deficit six; three independent outputs incident to a face cost at least three units; if x must also meet that face and is nonisolated, the cost is at least five. Every extra page component costs three additional units beyond the face-length excess. Each group's three outputs are independent and miss x. The other group's connected outlet component lies in a single face; if that component touches x, that face must also meet x.

By #1478's rectangle lemma and its two-page attachment argument, some page P must have traffic at all six outlets. Write Q for the other page. At least one comparison lies on Q, since all nine on P would be K3,3. On P each group's three outlets meet one face. An outlet component is *attached* if it has an edge to x.

1. **Both attached on P.** Already excluded by #1478: the cross graph must have eight edges on P, and its K2,2 crosses between the two single-occurrence blocks of the joined face.
2. **Neither attached on P.** Both P-group drawings are disconnected, and each has a face meeting three nonisolated independent outlets. Hence each spends at least 3+3=6 deficit. Both Q-group drawings are triangulations. After removing x they are connected; each is attached to x. No comparison can lie on Q, since a triangular face in either group would have to meet x and an outlet nonadjacent to x.
3. **Exactly one attached on P.** Let A be the detached group and B the attached group. A's P-drawing is disconnected. Its distinguished face meets x and its three nonisolated outlets. If x is nonisolated on that page, the cost is at least 5+3=8, impossible. Therefore x is isolated. A spends exactly six: its two components are the isolated x and a connected graph, with a distinguished face of length exactly six. Its three outlets occur exactly once along that face, since independent outlets cannot occur consecutively and a fourth occurrence would need length at least eight.

   A's Q-drawing is therefore a triangulation. B's Q-outlet component cannot attach to x, since a Q comparison would require a face of A's triangulation meeting x and an outlet. Thus B's Q-drawing is disconnected and has deficit at least three. B's P-face meets three outlets, so it too costs at least three; both deficits are exactly three. Hence B's Q-drawing is a triangulation on 23 sites plus isolated x, and B's P-drawing is connected with a distinguished face of length exactly six. Its three outlets also occur exactly once.

   There is at most one active outlet of A on Q, as the detached component of B lies in one triangular face of A and the outlets are independent. There is at most one active outlet of B on Q by the same face argument, using A minus x and the triangular boundaries of B's 23-site triangulation. Thus Q contains just one comparison and P contains eight.

   Now discard A's isolated x from A's P-drawing, retaining x in B. The group drawings on P are disjoint connected subgraphs. Each has all three comparison endpoints occurring once on the boundary of its distinguished face. One can draw a triangle between each group's three outlets along a thin collar of its boundary, taking the three successive boundary arcs between outlets. The comparison edges meet the collar only at their outlet occurrences, so none crosses those new triangle edges. Equivalently, take regular-neighbourhood boundary contours on the two disjoint connected subgraphs and follow the free segments between their marked outlet occurrences. Consequently the eight cross edges and the two triangles alone would form a simple planar graph on six vertices with fourteen edges. It has at most twelve. Contradiction.

## Constructive check and next step

The saved **247-edge [127+120]** partial drawing carries **all nine** cross comparisons, in a 3+6 assignment, for the first time on this candidate. Its 14 omissions are all inside the groups. Group-local edge counts are 62+56 and 62+58. On page 1 the first group's three outlets separate into three components outside x; on page 0 the second group's outlets separate as 2+1. This is geometric access, not a count-based claim of being near a full split. The next geometry obligation remains a *complete* 24/126 group with authentic outlet separation.

Run python replay-seam.py path/to/PR-1476/distributed-47.json (standard library) to check the unchanged graph and word, all nine comparisons, both partial rotations and both outlet separations.
