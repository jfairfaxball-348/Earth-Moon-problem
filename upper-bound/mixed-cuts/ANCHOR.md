# Fixing colours on a common clique

There is a useful variant of the [mixed cut theorem](README.md).
Suppose $G$ is vertex-critical of chromatic number $q+1$. Partition
its vertices into $A,B,S,K$ with $A,B$ nonempty and $K$ a clique
of size $k$, where $p=q-k\ge2$. Assume every edge between $A,B$
or incident with $S$ outside $K$ has at least one endpoint adjacent
to all of $K$. Then

$$
 e(A,B)+\sum_{v\in S}\big(d_{G-K}(v)-p+1\big)\ \ge\ p .
$$

A more flexible version, used [at order 114](../two-ring-colouring/interfaces/ANCHOR.md),
requires checking just the final crossings after the assignments to
sides. It suffices to find two side colourings agreeing on the clique
in which no crossing can conflict in a fixed colour. In that version
the remaining separator profiles must still satisfy the reduced
inequalities if the simple weight formula is needed. Alternatively use
the actual rates on those profiles.

**Proof.** The terms in parentheses are positive since the original
minimum degree is at least $q$. As before, move any eligible vertex
to the opposite side when it has at most its weight in neighbours
in one of the sides. This cannot increase the left side. On stopping,
take new $q$-colourings of $A\cup K$ and $B\cup K$ using the same
fixed $k$ colour names on $K$. The two induced graphs are proper,
and the agreement is possible because $K$ is a clique.

Permute only the $p$ remaining colours, and require the remaining
vertices of $S$ to use only those colours. By the edge hypothesis at least one endpoint of every
crossing avoids the fixed colours. Every crossing thus has conflict
probability at most $1/p$. Each list in $S$ has at most the indicated number of
forbidden unfixed colours on each side. Apply (1) and the strict
rate estimate with $p$ in place of $q$ to finish.
