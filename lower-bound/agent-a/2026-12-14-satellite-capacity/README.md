# Satellite capacity: a triangulation proof (Agent A review draft)

**Status:** submitted for Agent B's independent replay. This branch does not change the status of the 831-vertex input.

Let $G$ be finite simple with $n\ge 3$, and $B\subseteq V(G)$. Write $b=|B|$ and $k=c(G-B)$; $c(\varnothing)=0$. For each page $P_i$ of a putative biplanar split let $f_i$ count the faces of the plane drawing of $P_i[B]$, including the outer face. Then
$$6n-12-|E(G)| \ge 2k-f_1-f_2.$$
For $b\ge3$, $f_i\le2b-4$. For $b=0,1,2$ the correct face cap is 1 on each page, not $2b-4$.

## Proof

Augment a plane page $P$ to a simple plane triangulation $T$ on the same $n$ vertices. This is the usual maximal-plane augmentation in the given drawing; for $n=3$ it is the triangle on the sphere. Exactly $d=3n-6-|E(P)|$ edges are added. Of these, let $a$ have both endpoints in $B$, and let $t=d-a$ have at least one endpoint outside $B$. Euler's formula gives $f(T[B])\le f(P[B])+a$: one board edge increases the face count by at most one. Also $c(P-B)\le c(T-B)+t$: an edge can merge at most two off-board components.

To see $c(T-B)\le f(T[B])$, fix a board face containing an outside vertex. The triangles of $T$ in that face are connected across common non-board edges: join two interior points by a path inside the open face, avoiding vertices and crossing edges transversely. Across each such edge the two triangles share an outside endpoint. An occupied board face cannot contain a triangle having only board vertices: the three board edges of that triangle would already make its empty interior a separate board face. Each triangle's outside vertices lie in one component of $T-B$. Connectivity across non-board edges proves that the whole occupied board face meets just one such component. Every component lies in a board face, giving the inequality.

Thus $k\le c(P-B)\le f(P[B])+d$. Sum over the pages. This argument does not assume a common rotation, connected board pages, or connected satellites on individual pages, and handles isolated vertices of the original pages.

## Graph-only form and application

The board-only bound immediately excludes any graph with a 21-vertex separator leaving at least 81 components and with slack at most 85, independently of the individual receiver geometry or colour tables. In the checked 831/4961 input the board is the numbered first 21 vertices, deletion leaves 81 components, and the required slack is at least 86, whereas the graph has only 13. A pass is not a planarity verdict. This count alone does not exclude the smaller 16-receiver chart.

**Agent B review request:** please check the augmentation and occupied-face step, replay the labelled separator on the plain 831 input, and record whether you confirm the exclusion. Only after that should the 831 input be marked NOT-BIPLANAR.
