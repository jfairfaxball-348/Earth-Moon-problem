# Design the actual cap cuts before choosing the colour repairs

The [original 96/553 with all six tip-pair branches](../2026-12-08-build-roomier-split-branches-on-the-real-starter/README.md) is nonbiplanar, although it is exactly ten-chromatic and passes the hereditary Euler screen. The proof identifies which frame assumption to change. It is not an exclusion of the individually drawn starters or genuine branch prefixes.

## Native geometry on the redesigned cap

A true **12/57 on 27+30** has only the four old holes **2–3, 3–7, 3–8, 3–9**. Each pair is disconnected in the first cap page after the original $p=0,q=1$ are removed. Both roots are still universal to the cap. Three other **12/57 on 27+30** original-label alternatives also give four real holes each and preserve the two-root routing condition as well. These holes include old clique–rim adjacencies, not just pairs among an independent uniform tip set.

The same receipt includes the **12/46** with two tips genuinely quiet after the pole exits, the **12/51** with one quiet tip, and two native **18/83** loose Ore cartridges with a real designated body overlap. A loose cartridge leaves the shared root/terminal edges to the future cap. These results supply original-label components and a constructive way to choose interfaces; they are not whole ten-colour witnesses.

## The uniform shared-root obstruction

For any pair $x,y$ of original tips, use its branch's $K_7$ $J$, drawn on original labels. The pole $p$ sees $J,x,y$, and every $j\in J$ sees at least one of $x,y$. If both pages of the cap have $x$-to-$y$ paths avoiding $p$ and the actual shared body label $q$, each path is internally disjoint from $J$. Contract them to identify the tips, on each page separately. The union then contains a $K_9$ on the seven clique labels, $p$ and the common tip. This is impossible. For 96/553, the supplied checker even identifies a private $J$ avoiding $q$ in each branch.

Thus after deleting $p,q$, every pair of tips must differ in page component in at least one sheet. Give each vertex its pair of page-component labels. The $k$ tips have distinct profiles, and the $10-k$ nonroot, nontip vertices (the core) each see every tip in the original cap. The row-plus-column cross of each core profile therefore covers all tip profiles.

- If all tips are in one row, they have distinct columns. Every core vertex must be in that row and has at least $k-1$ tip edges forced onto that sheet. The same holds with row and column interchanged. For $k=4,5,6$ the resulting bipartite subgraph on ten labels has at least 18, 20 or 20 edges, above the planar limit 16.
- Otherwise there is only one possible cross centre: two crosses with different row and column share at most two profiles, and two sharing a row or column would force all tips onto that line. So all core vertices share the centre. Any three tips on one arm force a same-page $K_{3,3}$. For $k=6$ there are at least five arm tips and this is unavoidable.
- Two tips on each arm force two page-wise $K_{2,10-k}$ subgraphs. In an embedding of $K_{2,c}$ every face is a quadrilateral and includes two core vertices, so an external vertex can see at most two core vertices on that page. The pole cannot then see all $c=5$ or (6) core labels using both pages.
- The only case left is $k=4$, with a centre tip and arms of sizes two and one. Each of $p,q$ and the centre tip sees all six core labels in this cap. The thick arm forces $K_{2,6}$, putting at most two core contacts per external vertex there. The thin sheet then has all six contacts of its arm tip and at least four each from $p,q$, and the centre tip. This is a bipartite subgraph with at least 18 edges on ten labels, again impossible.

The positive response is to **let actual page cuts choose the missing edges of the old $K_7\vee C_5$**. Do not restrict the holes to the pairs among a uniform tip set; delete some tip–core edges as well, exactly where the native routing asks for it. The rank argument still works when every original hole has its corresponding inequality receiver. Different shared body labels from pair to pair are another route outside the theorem.

```sh
python frame_screen.py
python -m pip install networkx
python check.py
```
