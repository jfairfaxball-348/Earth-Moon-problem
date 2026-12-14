# A sharp deficit bound with four contacts

Write $\delta(L)=3|V(L)|-6-|E(L)|$ for a planar layer and $d(G)=6|V(G)|-12-|E(G)|$ for their sum. Use both layers on all the vertices. A subgraph **seals** a missing edge if adding the edge makes the subgraph nonbiplanar. Its ends are connected in each restricted layer, since otherwise we could add the edge. A path on that layer with interior outside the support would also supply it by contraction.

**Theorem.** Let $B$ be an induced ten-vertex frame $K_{10}-\{xc,pq\}$ with the gaps disjoint. Suppose $G$ is biplanar and all edges from $B$ to the exterior use $x,c$ and at most two other sites $w,z$ of $B$. Then
$$
|E(G)|\le 6|V(G)|-14.
$$
There is no requirement on the exterior, no locked bridge hypothesis and no need to know a splitting. Equality is possible. At equality, up to exchanging layers and hinges, the following holds on $B$.

* In the first layer $w$ is isolated and the other nine sites triangulate.
* In the second layer $w$ is universal, $z$ is a leaf at $w$, and dropping $z$ leaves a triangulation.
* Both hinges are outside $\{x,c,p,q\}$. Each whole layer has deficit one.

In particular, if all exterior contacts are among the **four gap endpoints**, the stronger bound $|E(G)|\le 6|V(G)|-15$ holds. Indeed take $w,z=p,q$.

## Exterior edges on one layer

The gap $xc$ is sealed since filling it gives a nine-clique. Let $O=V(G)-V(B)$, $N=|O|$. For a layer $L$ put
$$
q_L=|E(L)|-|E(L[B])|-3N=\delta(L[B])-\delta(L).
$$
An exterior component cannot touch both tips $x,c$. Assign each component to the tip it sees and break ties for components seeing neither. A group assigned to $t$ has contacts only in $T_t=\{t,w,z\}$. Its contribution is the edges inside the group and to those contacts, minus three times the group size.

Call a group full if some component sees all three contacts. A group that is not full contributes at most zero, by Euler on each component with two possible contacts. Any group contributes at most three, by Euler including the triple. If we can supply $j$ distinct edges of the triple on this restriction, its contribution is at most $3-j$. For this purpose one may use paths through the discarded part, or contract a connected set seeing the three contacts to a star and draw the triangle along its arms. We count the edges on the contacts only as deductions, whether supplied or already present.

When **both groups are full**, each contributes at most one. Use a path in $L[B]$ from $x$ to $c$. If it avoids the hinges, it and the opposite full component give a star to all three contacts of the group under consideration, so the contribution is at most zero. Otherwise supply the edge from its tip to the first hinge it encounters. Independently supply $wz$ through the opposite full component. These paths have disjoint interiors. Consequently $q_L\le3$ in general.

If $L$ triangulates, $q_L=0$. Every exterior component is separated from the rest by at most three contacts. A sphere triangulation is 3-connected and every separating triple induces a triangle. Hence the component sees a triangle, bounding its contribution by zero. The reverse bound follows from $\delta(L[B])\ge0$. For the triangle fact, each component off a separating triple must see every site of the triple. At any one of them the cyclic link must separate neighbours from different components by both other sites.

Since $d(B)=5$, the two contributions sum to $5-d(G)$. If $d(G)\le1$, at least one layer triangulates, so the sum is at most three, a contradiction. This argument in fact gives $d(G)\ge2$ for **any** induced support of deficit at least five sealing $xc$ with the same contact condition and at least five sites.

## Equality

For a frame, $\delta(L[B])\le5$, so $L[B]$ has at most two components. Three components on ten sites give at most 18 edges by Euler. Thus even with only one full group we can supply at least one edge on its triple, using a path in $L[B]$ between two contacts with no other contact inside. If $L[B]$ is connected we can supply at least two by contracting a tree joining the three contacts, keeping them distinct. This proves $q_L\le2$.

Now let $d(G)=2$. Neither layer triangulates, hence both have deficit one and the contributions are two and one. Consider the layer with contribution two. Its restriction to $B$ has deficit three.

Suppose both groups are full. The tips cannot be joined off the hinges in the restriction, by the star argument. Nor can they be joined off the hinges in the whole layer, as there is no exterior return path. A layer of deficit one is 2-connected. Indeed even a leaf costs two, and a disconnected graph or two pieces of orders at least three joined at a vertex cost at least three. For any partition into two nonempty sides off a separating pair, put the pair back on both sides and supply the edge of the pair by contracting a path through the opposite side. Euler accounting gives
$$
\delta(L)=2-\mathbf1_{wz\in L}+\delta(\widehat L_1)+\delta(\widehat L_2).
$$
Thus $wz$ is present and both sides triangulate. Take the component of $x$ off the hinges against all the others. Each side contains one tip. On a side containing any of the six private sites of $B$, exterior components are separated from such a site by at most the tip and the two hinges. As before they contribute at most zero. A side without a private site contributes at most one since the edge $wz$ and at least one edge from the tip to a hinge are present. The latter follows from the tip path in $L[B]$. At least one side has private sites, contradicting contribution two.

Hence only one group is full, and $L[B]$ is disconnected by the tree bound. Deficit three forces exactly an isolated vertex and a triangulation on the rest. The isolated vertex belongs to the full group's triple, or we could again supply two edges. Neither sealed pair can have an isolated endpoint. Thus a hinge, say $w$, is isolated.

On the opposite layer $M[B]$ the site $w$ is universal. If each tip can reach $z$ off $w$, then on each group's restriction we can supply the full triangle using this path and the two edges at $w$. This contradicts $q_M=1$. So removing $w$ disconnects $M[B]$. Its deficit is two. Euler at the cut forces exactly a leaf at $w$ and a triangulation on the rest. No gap endpoint can be this leaf, since it could be placed beside the edge from $w$ to its mate, supplying the gap. Only $z$ can account for the failed path. This proves the assertions.

The function `sharpness()` in [leaf.py](leaf.py) gives the two layers in graph6, checks their rotation systems and verifies the example on 19 sites with 100 edges. The frame is on labels 0 through 9, with gaps $\{2,7\},\{3,5\}$ and contacts $0,2,7,9$.

## A consequence for critical graphs

In a vertex-critical ten-chromatic graph every frame tip has degree at least nine and only eight neighbours inside the frame. Thus any frame with at most four contacts has precisely the four tips as contacts. If the graph is also biplanar its deficit is at least three by the theorem. This corollary uses criticality only for this application.

## An extra constraint when there is a locked bridge

Use all the hypotheses and notation of the [four-contact lemma](../2026-12-13-hajos-four/CONTACTS.md). In particular the hinges are ordinary sites, $N\ge7$, $d(G)\le3$, and a bridge to one tip is locked by a seal to the other. Let $\alpha$ be its layer, $\beta$ the other, $h=\mathbf1_{wz\in\alpha}$, and $t$ the tip allowed to have exterior edges on $\beta$. Then
$$
\boxed{\ \beta[O\cup\{t\}]\ \text{is connected}.\ }
$$

Indeed, the lemma gives two 2-connected layers of deficits $2-h$ and $1+h$, at least one positive hinge edge at each tip, and separation of $x,c$ off $w,z$ on $\alpha$. Let $P$ be an exterior component on $\beta$ missing $t$. It sees just the hinges, both by 2-connectivity. Split off $P$ there. The price of the pair is $2-(1-h)=1+h$, so the remainder triangulates after supplying $wz$. Any remaining exterior component would be separated from the private sites by at most $t,w,z$. Even after supplying $wz$ this triple is incomplete, since $t$ has an edge to a hinge on $\alpha$. Hence $P=O$.

Set $A=G-(B-\{x,c,w,z\})$. On $\beta$ the exterior now contributes at most $3N-1$ edges including its hinge edges, by Euler after supplying $wz$. There are at most $3-h$ edges on the four contacts, so $\delta(\beta[A])\ge4+h$. On $\alpha[A]$ the separating pair still costs at least $2-h$. A lower deficit would give 2-connectivity and contradict the pair formula. This forces $d(A)\ge6$, contrary to $d(A)\le5$. The asserted connectivity follows.
