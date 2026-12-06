# Empty old faces obstruct near-saturated odd-cycle growth

Keep the old 38-label, 193-edge root, page memberships and one of the 163 **fixed sphere rotations** in the [old face atlas](../2026-12-06-exact-two-face-stars/README.md). The [single old nine-palette](../2026-12-06-unbounded-forest-fixed-drawings/README.md) extends to any new unicyclic component whose cycle is even or has odd length at least 11, wherever its vertices occupy faces of this fixed drawing. This includes arbitrary tree branches. On the odd nine-cycle, the bound also rules out 1,314 of the 1,630 combinations of old drawing and the number of cycle edges assigned to page 1. These are counts of edge-count scopes, not counts of labelled graphs.

## The bound

Every new vertex has at least two available colours in the old palette. Colour a tree outward; for a cycle use the standard list-greedy argument when two successive lists differ, alternate an equal two-list on an even cycle, or use three colours when the lists are equal and have at least three choices. A failure on an odd cycle therefore requires the same exact two-list at all its labels. Each cycle label must then have at least seven old contacts. Delete the other new labels and keep just the cycle. If its length is r, its old contacts and cycle edges add at least 8r edges. The two planar capacities increase by only 6r from the old budget; its combined available Euler deficit is thus at most **23−2r**. In particular odd r≥13 is impossible.

Write e for the number of cycle edges on page 1, numbering pages 1 and 2. The new subgraph on page 1 has max(1,r−e) connected components, and page 2 has max(1,e). The maxima count the pure-page cycle as one component. The interior of a connected component of a page's new graph lies in one face of its old drawing. Thus it can occupy at most that many old faces on each page.

An unoccupied old face keeps its boundary walk and contributes its length minus three to the Euler deficit. This is valid for non-simple face walks; boundary length counts darts with multiplicity. If the augmented page is disconnected, first connect its components with added edges within occupied faces. This preserves all unoccupied faces and can only lower the edge deficit. On the resulting connected simple page, the deficit is the sum of the face excesses over length three. Every face has length at least three because the graph contains the connected dense old root page. Consequently, subtracting the largest max(1,r−e) old face excesses on page 1 and the largest max(1,e) on page 2 gives a lower bound for unavoidable deficit.

Among the 163 old drawings every pair has at least 13 nontriangular old faces, and each page has at least five. At r=11, a split cycle can occupy at most eleven old faces in total, leaving deficit at least two where at most one is available. A pure-page cycle occupies only one old face on its edge page, leaving at least four nontriangular faces there. So all eleven-cycle cases close.

| Odd length | Excluded edge-count scopes | Total checked |
| --- | ---: | ---: |
| 3 | 0 | 652 |
| 5 | 0 | 978 |
| 7 | 295 | 1,304 |
| 9 | 1,314 | 1,630 |
| 11 | 1,956 | 1,956 |

For the reference nine-cycle, only e=3,4,5,6 can meet the bound; each is exactly at deficit five. This identifies a saturation condition for further search. No claim is made here about a different induced old rotation, arbitrary page reassignment, or more than one cycle in a connected new component.

    python check.py ../2026-12-06-exact-two-face-stars/certificate.json.gz ../2026-12-06-unbounded-forest-fixed-drawings/palette.json
