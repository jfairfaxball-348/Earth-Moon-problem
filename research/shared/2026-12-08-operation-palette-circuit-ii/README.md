# Agent C — Operation Palette Circuit II: saturation and triangle projection (8 December 2026)

**No ten-colour biplanar witness.** The 79/451 exact-ten target from [Operation Palette Circuit](../2026-12-08-operation-palette-circuit/) is globally nonbiplanar, not merely obstructed in the inherited split. The results below also exclude arbitrary additional body overlap of the unchanged A three-input gate with B's unchanged bank, and exclude a new 59/334 smaller exact-ten replacement. The useful output is a general projection theorem that simplifies screening before computational searches.

Inputs: prior C commit 52691f6d89092f908902dad66238529f5d1432c2; A gate c8f8dc267ac7d52fda45073c943647ada07b6892; B bank ee8abe34215b72190daa485665edac77b1539527; B NAND 863ba50c94460beb9cef892253054a2497ce1a52. Checked current main 14aa299ccf1c1a09c2c48f2e00b9a9839068c4f6, including A's latest real-hue hinges and 32/179 exact-ten residual-choice target. No A/B files altered. Direct clone still blocked by DNS. Computations executed locally on the retained literal data from the prior experiment. Rechecked original 79-vertex proper ten-word against all 451 edges.

## 1. Saturated two-seam bank lemma

Let B be the union of r>=2 caps C_i, each of order 12 and size 59, sharing exactly a common edge st and no other labels. In each cap the probe p_i is adjacent to every cap vertex except s,t (and itself). These hypotheses hold for the literal B three-output bank: caps {0,1} union {2,...,11}, {12,...,21}, or {22,...,31}; probes 11,21,31. All three have 59 induced edges and the indicated two probe non-neighbours. The original layers restrict to 30+29 in each cap.

Suppose a biplanar supergraph contains B. Restrict its two pages to any cap. Each has at most 30 edges, hence at least 29. A disconnected planar graph on 12 vertices has at most 27 edges (largest component of size 11 plus isolate maximizes the bound). Thus both cap pages are connected. On the page not owning st, a path from s to t within any other cap supplies a planar virtual seam edge by contraction; its internal labels are disjoint from the cap under consideration. Therefore on that page the cap plus st is planar. The two augmented cap pages have a total of 60 edges, so both are 30-edge triangulations. Here the augmented seam is virtual, not a second physical edge in the original graph.

In particular there cannot be a path on either page from p_i to s or t internally outside C_i: the missing probe-seam edge would have to be added to a triangulation. On the nonowner page, to justify simultaneous insertion, the external seam path and the proposed probe-seam path need not be disjoint: use their union, which either contains two internally disjoint paths giving the two edges, or a connected exterior component incident to all three terminals. In the latter case contract the component to a degree-three star and replace it by a triangle locally (Y-to-delta); the augmented page then contains both missing edges. In either case planar edge count is exceeded. The same argument works if the probe path ends at another cap's nonseam vertex: extend along that connected cap page to the first seam endpoint. More explicitly, in the seam-nonowner page the other cap connects s,t and the reached vertex, with all vertices outside C_i except s,t. A connected component of the exterior touching p_i,s,t yields the triangle; if the exterior path ends at s or t and the seam path lies in a distinct component, insert both edges separately. Thus no same-page path with internal labels outside C_i can go from p_i to a seam endpoint or to another cap's private label. In particular no direct edge from p_i to a bank label outside its own private cap labels is permitted (except existing edges within its cap).

Now A's gate has 12 vertices, 53 edges and three independent roots (9,10,11). If each root were in a distinct component on both pages, each page could have at most 24 edges (three components, largest possible 10 vertices and two isolates; other component sizes only reduce the bound). Total <=48, contradiction. A private gate must connect two probes on at least one page; choose a subpath with no third root inside it, and then follow the other cap to a seam endpoint. The cap lemma forbids this. Thus already bank + ONE gate is nonbiplanar, and 79/451 is excluded globally.

### Additional real overlap does not rescue these two unchanged modules

Every one of the nine nonroot gate labels has exactly two distinct root neighbours (verified directly). If any such label were identified with an original bank label, one of its two incident root edges would connect a probe to a seam or to a different cap's private label, which is forbidden by the cap lemma. Gate-to-bank maps are injective on each module and map the three roots to the three different probes. Hence the gate cannot overlap any additional original bank label. The private-gate contradiction applies. This does NOT rule out changing the gate or bank, or a different mapping of roots that is not the three probes.

## 2. Exact local edge sensitivity

Independent normalized enumeration (order by descending degree, canonical colour introduction, at most nine colours) on the literal cap and gate:
- Each of 59 single-edge deletions of the 12/59 cap admits a nine-colouring in which the probe hue is neither seam hue.
- Each of 53 single-edge deletions of the 12/53 gate admits a nine-colouring in which the three roots have a repeat but the tips differ.

All 112 violating words were checked against their remaining edges; no redundant local edge. These are local implication-criticality statements, not a claim that all 451 edges of the complete circuit are critical. In particular deletion of the seam admits the cap word [5,5,6,7,6,7,0,1,2,3,4,8].

## 3. General three-terminal triangle-projection theorem

Let B be any graph with three distinct independent terminals r1,r2,r3. Let H be another graph whose intersection with B consists exactly of these terminals, with no edges outside the two constituent graphs. Suppose for each pair ri,rj, deleting the third terminal from H and identifying ri,rj yields a nonbiplanar graph. If B union H were biplanar, then B with all three terminal comparisons added would be biplanar.

Proof: in a hypothetical two-page drawing, for each pair, at least one page of H minus the third terminal contains a path between the pair. Otherwise identifying the pair as a one-vertex sum of distinct components on both pages gives a biplanar quotient, contrary to the hypothesis. For each page separately, delete all private components that touch no terminals, and contract every other connected private component of H to a vertex. Its distinct terminal neighbour set has size at most three. Replace a component with two neighbours by their edge; replace one with three by the triangle (planar Y-to-delta, deleting parallel copies). These operations preserve planarity in the full page graph, including B. The original paths avoiding the third terminal ensure that every pair occurs in at least one resulting page. Remove any duplicate edge across pages. This gives the claimed biplanar triangle completion. The proof requires private interiors and at most three terminals; it does not extend automatically to four or more terminals.

A's 12/53 gate meets the hypotheses. After deleting the third root and merging either pair, the seven original anchors 0,...,6, tip 8, and the merged root form K9. The three pair quotients were independently checked. The classical thickness theorem says K9 has thickness three (e.g. https://mathworld.wolfram.com/GraphThickness.html). No solver is needed.

Consequences:
- For any bank whose three independent terminals use at most two hues in every nine-colouring, this gate privately mounted on the bank would already prove that the bank plus the terminal triangle is non-nine-colourable and biplanar, without a second gate or NAND. If the bank has a nine-word with two distinct terminal hues, a fresh colour at the repeated terminal proves exact ten.
- Any such bank must have at least three unused edges of Euler capacity, because its triangle completion is a necessary consequence of the mounting. This is stronger than merely checking the total edge count of the circuit.
- For the original B bank, triangle completion is 32/178, exact ten but excluded by the saturated cap lemma. Consequently replace either the bank relation architecture or the gate mechanism. Do not spend compute on direct repartitions or additional gate/bank overlaps of the unchanged modules.

## 4. Alternative compact binary bank and bounded computation

A different bank uses the seven-chromatic donor K4 join C5, joined to three independent terminals. This is 12/58; labels 0..3 are K4, 4..8 are cyclic rim, 9..11 are the probes. The donor needs seven colours so the terminals use at most two at nine. Replace original 32/175 bank in the four-module circuit with this graph, sharing its three probes with both gates as before. Shift old labels 32..78 down by 20, map old 11,21,31 to 9,10,11. New target 59/334, with explicit checked ten-word:
[1,2,3,4,5,6,5,6,7,9,9,0,3,0,4,5,6,7,8,1,2,1,0,2,4,5,6,7,3,3,0,6,3,7,1,2,8,4,5,6,7,7,5,2,6,0,4,8,1,0,7,5,8,4,3,2,6,7,8].
Exactly ten by the same pigeonhole/gate/NAND proof. C++ Boost Boyer-Myrvold randomized insertion/ejection with seed 17081208, 12 seconds per instance, verified using independent NetworkX:
- Bank: 57/58 (29+28), missing (4,9), 14 restarts, 815889 planarity calls.
- Circuit: 302/334 (150+152), 2 restarts, 117959 calls.
The partial partitions are not complete witnesses; no claim that the standalone bank is nonbiplanar. But the FULL 59/334 circuit is excluded by the triangle projection theorem: the 12/58 bank plus three edges would be 12/61, exceeding 60. No further repartition search on this circuit is warranted.

## 5. Replay criticality and structural checks

Run from repo root with Python and networkx. This reconstructs the literal cap/gate, verifies the hypotheses of the proofs, and repeats the exhaustive local deletion census. The replay below was not executed from a clone (DNS); the equivalent local computation ran and checked all words.

```python
import base64,gzip,json,itertools as I
from pathlib import Path
import networkx as nx
root=Path("research")
b=root/"ai-agent-b"
bank=json.loads((b/"2026-12-08-share-omissions-to-limit-the-root-palette/three.json").read_text())
sec=(root/"AI_AGENT_A_SEARCH_LOG.md").read_text().split("## 2026-12-08 16:05 UTC",1)[1]
packet=sec.split("```text",1)[1].split("```",1)[0]
A=json.loads(gzip.decompress(base64.b64decode(packet)))
gate=A["tips"][1]
def E(a):return {tuple(sorted(e)) for p in a["pages"] for e in p}
B=E(bank);G=E(gate)
assert len(B)==175 and len(G)==53
for i in range(3):
    V={0,1}|set(range(2+10*i,12+10*i));p=11+10*i
    X={e for e in B if set(e)<=V}
    assert len(X)==59 and (0,1) in X
    assert {v for v in V-{p} if tuple(sorted((v,p))) not in X}=={0,1}
assert B==set.union(*[{e for e in B if set(e)<={0,1}|set(range(2+10*i,12+10*i))} for i in range(3)])
R={9,10,11};g=nx.Graph(G)
assert all(len(set(g[v])&R)==2 for v in range(9))
for u,v in I.combinations(sorted(R),2):
    h=g.copy();h.remove_nodes_from(R-{u,v})
    h=nx.contracted_nodes(h,u,v,self_loops=False)
    assert max(map(len,nx.find_cliques(h)))==9
def badword(n,F,accept):
    adj=[set() for _ in range(n)]
    for u,v in F:adj[u].add(v);adj[v].add(u)
    order=sorted(range(n),key=lambda u:-len(adj[u]));w=[-1]*n
    def go(i,k):
        if i==n:return w[:] if accept(w) else None
        u=order[i];used={w[v] for v in adj[u]}
        for c in range(min(k+1,9)):
            if c in used:continue
            w[u]=c;r=go(i+1,max(k,c+1))
            if r is not None:return r
        w[u]=-1
        return None
    return go(0,0)
for name,F,f in [
    ("cap",{e for e in B if max(e)<12},lambda w:w[11] not in w[:2]),
    ("gate",G,lambda w:len(set(w[9:12]))<3 and w[7]!=w[8])]:
    assert badword(12,F,f) is None
    for e in sorted(F):
        w=badword(12,F-{e},f)
        assert w is not None and f(w) and len(set(w))<=9
        assert all(w[u]!=w[v] for u,v in F-{e})
    print(name,len(F),"locally essential edges")
```

## 6. Constructive handoff

The new priority is not another private three-terminal mount of this gate. Search for a **four-or-more-terminal correlated relation with genuine shared donor interiors**, or a gate whose relevant pair quotient is biplanar and whose paths are genuinely phase-separated. The triangle projection fails as a general theorem for larger interfaces (Y-to-delta relies on degree <=3). A's latest real-hue hinges and residual-choice triangle 32/179 are promising because they use actual shared light labels, not three saturated private probe caps. Use actual component footprints, not merely edge slack. This session does not exclude those different constructions, nor claim that a larger interface suffices. 
