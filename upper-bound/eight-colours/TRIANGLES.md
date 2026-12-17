# Two isolated triangles are compulsory

**Proposition, research draft.** Let $G$ be vertex-critical of
chromatic number twelve, with maximum degree at most twelve and
without a nine-clique. Partition its vertices into a three-colourable
set $A$, an eight-colourable set $B$ and one omitted vertex. Among
all such partitions minimise $e(A)$. Then **every minimum has at
least two triangle components of $G[A]$**. Other triangles need
not be components.

This is a restriction at every order. It applies to a hypothetical
twelve-critical biplanar graph of maximum degree twelve. The argument
uses the [mixed separator inequality](../mixed-cuts/README.md)
for eight colours. It does not rely on the finite order proof or the
[five-choices estimate](ESCAPE.md).

## 1. Four interchangeable omissions

Such partitions exist by criticality. Break ties first by minimising
the number of isolated triangle components of $A$, then by minimising
$e(B)$. It suffices to prove the assertion with both ties broken.
Write $x$ for the omission and $H=G-A$. A colouring of $H$ with eight
colours would finish $G$. Any omission $v$ with $H-v$ eight-colourable
has $8\le d_H(v)\le d_H(x)$ by the last priority. If $d_H(x)=8$
we can transfer the omission to any neighbour, since all eight
colours are seen exactly once. Continuing gives an eight-regular
component of $H$. Brooks and the exclusion of $K_9$ colour that
component with eight colours, impossible. Hence $d_H(x)=9$,
since $x$ also needs three neighbours in $A$.

We will repeatedly use two simple facts, both valid with **only
the primary minimum** on $e(A)$.

* Any vertex $v$ that can be omitted in $H$ has $8\le d_H(v)\le9$,
  since it needs eight neighbours in $H$ and three in $A$.
* If such a $v$ has just three neighbours in $A$, they form an
  isolated triangle there. In $G[A+v]$ all reachable omissions
  have degree at least three by nonextension and at most three by
  minimality of $e(A)$, with $H-v$ fixed. Each can pass the omission
  to every neighbour. The resulting cubic component must be $K_4$
  by Brooks.

In particular $x$ sees an isolated triangle $F$ of $A$. Write
$T=F+x$ and $A_0=A-F$. The four-clique $T$ is anticomplete to
$A_0$. Keep any fixed eight-colouring of $B$. Each vertex $w\in T$
can play the role of $x$, with $A_w=A_0\cup(T-w)$ and $H_w=G[B+w]$.
The edge counts and the number of isolated triangle components
are unchanged. Each $w$ has nine
neighbours in $B$ by the same argument. They use all eight colours.
Seven incidences are single, meaning the colour occurs just once,
and two are repeated.

Suppose there is only one isolated triangle in $A$. For every
choice of $w\in T$, the only isolated triangle of $A_w$ is $T-w$.

## 2. Avoiding one vertex

Fix $x\in T$. Call $v\in H_x$ available if $H_x-v$ takes eight
colours. An available vertex that misses even one vertex $w$ of
$T-x$ must have degree eight in $H_x$. Indeed at degree nine it
would have exactly three contacts in $A_x$ and would have to see
the entire unique isolated triangle.

Suppose $y$ is single at $x$ but misses some $w\in T-x$.
It is available by transferring its colour to $x$. Let $C$ be
the component of $y$ induced in $H_x$ by all available vertices
missing this **fixed** $w$. All vertices of $C$ have degree eight
in $H_x$. A degree-eight omission can pass to every neighbour.
Consequently every vertex of $Z=N_{H_x}(C)-C$ is available and
sees $w$, and $x\in Z$.

**Claim.** Every $z\in Z-x$ is repeated at $w$. Suppose it is
single at $w$. It is then available in $H_w$. Write $d_B(z)$
for its degree within $B$. We have
$8\le d_{H_w}(z)=d_B(z)+1\le9$.

* If $d_B(z)=7$, the omission at $z$ in $H_w$ can pass to any
  neighbour. Follow a path from $z$ into $C$ and on to $y$.
  All vertices of $C$ miss $w$. Their degrees in $H_w$ are eight
  until the first one seeing $x$, which has degree seven because
  it has lost $x$. Such a vertex exists since $y$ sees $x$.
  It would receive the omission, contradicting nonextension.
* If $d_B(z)=8$, then $z$ has degree nine in $H_w$ and must see
  the unique isolated triangle $T-w$ by section 1. Thus $z$ sees
  all of $T$, has degree twelve and misses $A_0$. Replace $w$ by
  $z$ in $T$ and $z$ by $w$ in $B$, giving $w$ the old colour
  of $z$. This is proper by the single incidence at $w$. Leave
  $x$ omitted and use $A_0$ with the other three vertices of the
  new four-clique on the three-colour side.
  The colour multiset seen by $x$ on the eight-colour side
  is unchanged since it sees both $w,z$. It can still pass the
  omission to $y$. Follow a path in $C$ from $y$ to a neighbour
  of $z$, stopping at the first such neighbour. The vertices of
  $C$ have gained no neighbour in the new eight-colour graph
  including $x$, since they all miss $w$. They have degree eight
  until the stopping vertex, whose degree has fallen to seven.
  Again this is impossible.

The claim proves $|Z|\le3$ since $w$ has only two repeated
incidences in $B$.

## 3. The separator contradiction

Take a 9-critical subgraph $Q$ of $H_x$. Every available vertex
belongs to $Q$, and all edges at vertices of $C$ belong to $Q$
by minimum degree eight. The degrees on $Z$ in $Q$ are at most
nine. If $V(Q)=C\cup Z$, the degree excess above eight is at most
three. [Dirac's bound for noncomplete critical graphs](https://kostochk.web.illinois.edu/docs/2000/dm1998Stieb.pdf)
requires at least six, and $K_9$ is absent.

Otherwise apply the [separator inequality](../mixed-cuts/README.md)
in $Q$ with sides $C$ and $V(Q)-(C\cup Z)$ and separator $Z$.
There is no edge between the sides. The sum of the weights
$d_Q(z)-7$ is at most six, but must be at least eight. This proves
that every single neighbour at $x$ sees all of $T$.

## 4. A direct recolouring

Use the preceding conclusion at every $x\in T$. At least seven
vertices of $B$ are single at some vertex of $T$. They all see
the entire clique. At most two can be single at just one member,
since each such vertex consumes three of the eight repeated
incidences. At least five are therefore single at two or more
members each.

Any two of these five, say $p,q$, must be adjacent. Otherwise
choose distinct $x,w\in T$ at which $p,q$ respectively are single.
Their colours differ since both see $x$. Each of $p,q$ has at
least seven neighbours in $B$ by availability and four in $T$.
It therefore has at most one neighbour in $A_0$. Fix a
three-colouring of $A_0$ in a palette disjoint from the eight
colours of $B$. Give $p,q$ a common one of these three colours
avoiding their neighbours there. Give $x,w$ the freed colours
of $p,q$ respectively. The other two vertices of $T$ can use the
two remaining colours of the three-colour palette. This colours
$G$ with eleven colours.

But five pairwise adjacent common neighbours of $T$ give a
nine-clique. This contradiction proves the proposition.
