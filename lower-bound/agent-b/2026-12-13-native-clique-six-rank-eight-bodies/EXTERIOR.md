# Separated-twin exterior test and how to avoid it

Let (H) be any body. Add two independent labels (a,b), each joined to every site of (H). In a particular biplanar split suppose (a,b) lie in different connected components on *both* sheets. Then (H) has outerthickness at most two. Conversely, two outerplanar layers of (H) produce the specified separation: let (a) own every incident spoke on sheet 0 and (b) every spoke on sheet 1.

For necessity, for each site (u) its two apex spokes must have opposite owners, since on one sheet they would create the path (a-u-b). Thus on a given sheet every body vertex is adjacent to exactly one apex. Every connected body component attaches to just one of the two apices, or it would connect them. Delete that apex from a planar drawing of the cone over the component; all its neighbours lie on one face. Each body component is therefore outerplanar, and the body layer is outerplanar. This proof allows per-component swapping of the active apex and does not assume a globally pure split.

## Local use with a real old plate

Let (A) be a biplanar host, and suppose joining the existing nonedge (ab) to either recorded sheet of (A) is impossible, in every split under consideration. Let (S) be genuinely exterior to (A), with both (a,b) universal to (S). Restrict any full drawing to (S+a+b). An (a)-(b) path on either such sheet would be internally outside (A); deleting unrelated edges and contracting the internal path to (ab) would make the impossible chord drawable on that sheet. Hence the exterior graph on (S) must have outerthickness at most two, even if the attached graph uses other common roots that are deleted in this *local* test.

In particular, if (A) is (K_{10}) minus two independent missing edges, including (ab), adding (ab) gives a literal (K_9), so the hypothesis holds in any biplanar split. A full exterior (K_7) around these same apices is ruled out: (K_7) has outerthickness three. This closes the disjoint-exterior (K_7) wing of the compact twin Ore/Hajós designs, without an edge-owner search. Do not apply the lemma when a site is physically shared with the old host, or a twin only contacts an effective subset rather than the full bad subgraph.

## Constructive escape

One genuine old-site identification moves a vertex of the (K_7) wing into the earlier host and leaves a forced-exterior (K_6); the (K_7) argument then no longer applies. Keeping all old colour constraints, the one-site overlap of the rank-eight Ore donor uses fourteen real old vertices, and its two true twins give a **16/82** exact-nine abstract graph. The two-apex geometry must be solved on those same labels. Two real old-site identifications similarly give the saturated **15/78** target. No drawing is claimed in either case. Search geometry in the remaining exterior with actual reused roots, not by adding spoke count to the excluded disjoint family.

For a positive sharpness control, (K_7) with one body edge removed does have two outerplanar layers. The script gives explicit labelled orders and edge sets. Capping by the two opposite apices draws the whole graph with the pair separated on both sheets; their comparison edge can then be drawn as a leaf edge if desired. This small control is not a high-rank donor.

## Replay and prior work

Run `python -S replay_exterior.py`. The common circular order of any outerplanar layer can be used as its noncrossing chord order, for example by completing it to a maximal outerplanar graph on the same labels. Relabel to fix the first order, and enumerate the second up to rotation and reflection. Crossings give an exact two-SAT instance for every pair of orders. The (K_7) negative result and (K_7-e) positive control replay from scratch on 360 order pairs or fewer.

The known pure-apex coning construction and its role in Earth–Moon are discussed in [Outerthickness-two colouring and pure apex splits](https://rstation.ai/problems/earth_moon/papers/48). The necessary hypothesis here is instead two-sheet separation forced by a literal *exterior* path argument. For the classical complete-graph outerthickness result see Guy and Nowakowski, [The Outerthickness & Outercoarseness of Graphs I](https://link.springer.com/book/10.1007/978-3-642-46908-4).
