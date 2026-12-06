# Odd rims: a regime in which only the total palette budgets can fail

Retain the weighted-wheel setup and notation of the
[even-rim theorem and interval algorithm](../2026-12-06-even-rim-wheel-exclusion/README.md).
For an odd rim of length 2r+1, let the hub have weight h, write
```
B_i = max(0, w_i+w_(i+1)−(9−h)),
m_i = h−B_i,
M = min_i sum_(j=0 to r−1) m_(i+2j).
```
All indices are cyclic. In a candidate biplanar graph adjacent banks
sum to at most eight, so all margins m_i are at least one.

**Local balance theorem.** If M≥h and every proper rim path with its
spokes admits the local overlap constraints, then the full odd rim
admits them too. In particular the margin condition holds for every
odd rim of length at least 2h+1. In a biplanar full clique expansion,
all proper paths with their spokes already have nine-colourings by
the [series–parallel theorem](../2026-12-06-series-parallel-palette-paths/README.md).
Consequently a non-nine-colourable candidate in this regime can only
fail the two total odd-cycle palette constraints, not the interval
and adjacent-pair constraints by themselves.

## Proof

Write z_i=x_i−h/2. The local pair condition is
−m_i ≤ z_i+z_(i+1) ≤ 0. Introduce signed variables Y_i^+ and Y_i^−
representing z_i and −z_i. For each upper bound, add both signed
difference constraints (from a minus node to the adjacent plus node)
of weight zero. For each lower bound, add both opposite constraints
(from a plus node to the adjacent minus node) of weight m_i. Use
anchor arcs for the two signed versions of each individual interval.
Each anchor arc has weight at least −h/2. Away from the anchor
the underlying graph is one cycle of length 2(2r+1), because the
ordinary length is odd and signs switch at each step.

A simple negative circuit would have to meet the anchor. Its signed
path between anchor arcs projects to a proper rim path if it uses
fewer than 2r+1 rim edges; the corresponding feasible local
assignment rules out a negative circuit there. A longer signed path
traverses at least r alternating positive-weight margins in its
first 2r+1 edges. These have total at least M in either direction,
and all later edges have nonnegative weight. With the two anchor
arcs the circuit has total at least M−h≥0. Thus there is no negative
circuit.

Undo the half-h translation at the signed nodes; the constraints
now have integer weights and admit integer potentials. Swapping
the two signs while negating all potentials preserves the system.
Average an integer solution with its signed reflection to obtain
a genuine half-integral x assignment satisfying all local bounds.

Round half-integral entries up or down in alternation along each
path of half-integral vertices. This preserves their pair sums.
Edges from a half-integral entry to an integer entry allow either
rounding because their bounds are integers. If all vertices are
half-integral, choose one rim edge as the break and alternate on
the remaining path. Since B_i<h, at least one direction of equal
rounding on the break edge is allowed; choose the alternation phase
accordingly. Every individual interval has integer endpoints, so
rounding preserves it. This proves integral local feasibility.

The proof does not remove the two total bounds
sum(x_i)≥sum(w_i)−r(9−h) and sum(x_i)≤rh.
The interval algorithm carries these separately.
The margin assumption is not vacuous: for h=4 and a uniform
five-rim of weight four, taking x_0=0 gives a local counterexample
without M≥h, although that particular clique rim is independently
overfull on two pages.

Run `python verify.py` for a bitset reachability control over
8,200 interval systems, including short rims satisfying the
stronger nonuniform margin condition.
