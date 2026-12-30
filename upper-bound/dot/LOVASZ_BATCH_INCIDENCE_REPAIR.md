# Simultaneous Gallai-defect repair through a component-incidence forest

30 Dec 2026. Arbitrary original H4-colorable; same high-free7/other4 Lovasz minimum as LOVASZ_SINGLE_DEFECT_REPAIR. This gives a genuine all-order sufficient criterion for jointly repairing arbitrarily many residual bad components, but occurrence/selection not proved.

Choose I one low vertex from each bad T component (I independent; components are distinct in induced T-low graph). Removing I from T makes all T components degree-list colorable. S+I is the only remaining problem. Let B be the bipartite incidence graph with left nodes the chosen vertices I and right nodes the connected components of G[S]; a chosen v is linked to component P iff it has at least one neighbor in P. Annotate each incidence by a(v,P)=|N(v) intersect P|. All chosen vertices have exactly8 S neighbors.

## 1. Forest with light incidences

Suppose B is a forest and all a(v,P)<=6. Then color S+I with7 colors at ANY order.

Proof: each S component is 7colorable by Brooks/no-lowK8. Root each tree of incidence graph at an S component and give it any proper coloring. Traverse away from root. Each I-node v has one parent component P; its at most6 neighbors there miss some color c, which we assign to v. Each child S component Q has just one already-colored I neighbor v. Give Q any proper7coloring and permute its color labels so a label absent from its at most6 neighbors of v is c. This preserves all previously colored constraints, since in a forest the parent incidence is its only edge toward already traversed nodes. Repeat. Isolated components color independently. No edges between distinct S components or between I vertices, so full coloring. Arbitrarily long incidence paths and arbitrarily many branches allowed.

## 2. Some heavy incidences can also be accepted

Each I vertex can have at most one heavy incidence (a>=7), with at most one remaining S neighbor outside that component (a=7) or none (a=8). Suppose B forest, and each S component has at most ONE heavy incidence incident to it. For each S component with a heavy incident v, choose in advance a proper7coloring in which N(v) intersect this component misses a color. This exists by analytical single-insertion repair (S+v 7colorable; restrict to that component). For all light incidences, ANY such chosen coloring still has >=1 missing label. Then the same forest traversal works, even if a heavy incidence is the parent or child edge: a label permutation can align a missing label as needed. Thus arbitrary many heavy incidences are fine if there is at most one per S component.

More generally the proof needs only a proper7coloring of each S component that avoids rainbow at all of its heavy chosen-vertex neighborhoods simultaneously; the light incidences impose no extra condition on the local coloring. This is an explicit reduction of joint repair to a collection of local 'multiple heavy port' problems plus cycle constraints in B. The result is not a bound on component size, and forest may have unbounded order.

## 3. Cyclic incidence: sufficient orientation/missing-label variant

Fix any proper7coloring per S component with all heavy ports missing a label. Let M(v,P) be missing-label sets there. Can permute all seven labels independently per S component. If we can arrange that intersection over P adjacent v of permuted M(v,P) is nonempty for every selected v, S+I colors (choose any such intersecting color). This relation exactly captures repair via per-component label permutations with chosen component colorings; not a necessary criterion when component colorings can also vary.

Simple special case: if each S component has all its incident ports missing ONE COMMON label, assign all selected I that common globally aligned label; cycle structure irrelevant. Another sufficient condition without permutations is sum of number of distinct used labels over incidences <=6, though total S contacts8 makes that nonautomatic. Need exploit Gallai block shape of each original bad C to choose a representative v with compatible missing-label patterns, especially when B has cycles or many heavy ports at one component.

## 4. Why this connects finite and all-order work

One-defect local analytic repair was enough to secure the single-heavy-port extension even when component order is unbounded; forest traversal then composes arbitrarily many such local repairs without increasing S degree or using bounded graph-order enumeration. A hypothetical H4 counterexample must fail this criterion for EVERY representative choice from EVERY optimal Lovasz partition. In particular if all S+I incidence graphs are cyclic or concentrated into one S component, the remaining real obstruction is not separate per-component coloring but joint port constraints. We do not assume that a forest choice always exists.
