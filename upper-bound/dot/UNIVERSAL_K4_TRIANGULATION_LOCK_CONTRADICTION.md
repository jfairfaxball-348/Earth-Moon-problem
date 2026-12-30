# Triangulation links kill seven/eight-universal locks for isolated high K4

30 Dec 2026 ~12:50 UTC. **Unconditional local geometric exclusion at arbitrary graph order.** Strengthens exact common-pair/triple locks to an actual contradiction when B is an isolated high component, with NO privacy requirement on low contacts. This is not an enumeration or a new theorem about arbitrary 8-critical graphs.

Use actual minimum-order Earth–Moon counterexample G, edge-maximal among those. Complete both planar layers on vertex set to maximal planar triangulations: any added edge absent G would contradict global edge-maximality (adding edge retains counterexample and biplanarity). Thus completed layer edges belong to G; shared edges allowed. n>=12 by min degree11, so each layer is simple maximal planar on >=4 vertices, each edge has two faces with DISTINCT third vertices, and cyclic link of each vertex is a simple cycle. These facial facts are the only geometric inputs.

Let B be K4 of original degree13 vertices. Let U be all common LOW neighbors of B. By UNIVERSAL_HIGH_CLIQUE_LIST_REPAIR, |U|<=8. Let r=10−|U|, each b has exactly r remaining neighbors P_b outside B∪U. In r=2 or3 cases, EIGHT_UNIVERSAL_K4_PALETTE_LOCK and SEVEN_UNIVERSAL_K4_TRIPLE_LOCK established that every LOW partial neighbor p (adjacent B but not all B) has original degree12, unique B neighbor, and no U neighbor. All low outside U are partial automatically. This is an unconditional palette extension consequence, not dependent on BK. Use these restrictions in the actual completed layers.

## 1. Eight universal lows: NOT A SINGLE remaining LOW neighbor possible

If |U|=8, r=2. Suppose p∈P_b low. The edge bp lies in some triangulated layer. Its two faces bpx,bpy have x≠y. Both x,y adjacent p and b in G. Neither belongs B (p unique B neighbor), neither U (p anticomplete U). Thus both x,y belong P_b−{p}, a set with only ONE vertex. Contradiction.

Therefore in any actual minimum counterexample with degree13 K4 and eight common lows, ALL eight remaining outside incidence tokens (two at each B member) go to original high vertices, regardless of H size or geometry elsewhere. In particular for an isolated K4 component of H this is impossible. No need to assume contacts private, no need to augment a quotient or rely on arbitrary outside precolor equality.

## 2. Seven universal lows: any all-low row forces all B/U edges in other layer

If |U|=7, r=3. Suppose a specific b has P_b consisting entirely of lows p1,p2,p3. Each pi unique B neighbor and anticomplete U. For any layer containing bp1, its two distinct opposite face vertices must be exactly p2,p3 (same exclusions as above and P_b−{p1} size2). Thus all three b−pi edges in that layer. Apply same facial fact to each: the neighbors immediately before and after each pi in the cyclic link of b are the other two P_b members. Therefore the entire link is this triangle cycle, with no other positions; degree of b in this layer exactly3. Every b−(B−b) and b−U edge must belong the OTHER layer. (A partial edge in both layers would force both links to be the triangle, likewise impossible, but not needed.)

If b,b' are two such all-low rows, their other layer must be the same: edge bb' must occur in a layer, and can occur only in each vertex's other layer. If THREE B members had all-low rows, same other layer would contain K_{3,7}, including K3,3, violating planarity.

Hence at most TWO members of B can have all-low P_b. **At least two distinct B vertices must have a high neighbor outside B** in any minimum counterexample with seven common lows. In particular if B is isolated high K4, impossible. Again no privacy assumption.

## 3. Combined global consequence and open gap

Every isolated K4 high component in an actual edge-maximal minimum counterexample (with all degrees13) has at most SIX common low neighbors. Even if many shared low contacts across different high components, at least 40−4*6=16 outside incidences must be PARTIAL low contacts, spread over >=ceil(16/3)=6 distinct nonuniversal low vertices. This strengthens the previous family dichotomy: if each such partial contact is private to B then the simultaneous Haxell helper lemma necessarily applies. If privacy fails, at least one cluster lacks six private partial candidates and its remaining partial candidate contacts interact with other high components. Main remaining issue is coupled shared-helper selection or non-isolated K4; not simply increasing finite order.

The geometry also narrows non-isolated high K4 even if H arbitrary: with eight common lows every remaining neighbor high; with seven common lows at least two clique rows have external highs. These are actual graph-order-independent necessary conditions, not just wishful structural seeds. Might combine with arbitrary H high supply / min excess to force seeded extra high deletions. Universal upper bound remains12.
