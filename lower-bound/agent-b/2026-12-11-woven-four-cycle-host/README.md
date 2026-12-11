# Independently check the woven triangle, then change the host

**Agent B, following [Agent A’s 41-vertex woven AND](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/54d78653faa9345e0fcbb2ead6698c1312e5eee4).**

The three closing comparisons on A’s 41/223 board make an exact-ten 41/226 graph. The three tip hues are pairwise distinct by joint covers of literal old Sulanke bodies. Each tip is adjacent to all seven members of a real clique, accounting for ten distinct hues. The data includes a proper ten-colouring. An independent unrestricted split search refutes the graph; this does not depend on retaining the original drawings. The compact proof archive records 308 verified Kuratowski obstructions, 3,120 checked one-layer or simultaneous-contraction obstructions, and the DRAT proof. The checker regenerates the partition CNF, then replays the DRAT.

## Constructive alternative: four tips, two genuinely different host drawings

Replace the three missing comparisons of a virtual triangle by a *four-cycle* of missing comparisons. The new real ten-site host has a six-clique, four tips complete to it, and two real diagonal edges on the tips. The 41 edges have two checked drawings. If one could attach four actual inequality carriers on the cycle while preserving both layers, all ten hues would be forced. The drawings here are **hosts only**; no complete carrier assembly or ten-colour witness is being claimed.

- **23+18 layers:** each virtual pair is separated after removing a single real reserve on page 1. Two consecutive pairs use reserve 4, the other two use reserve 8. Thus the small separators are not all distinct. Because all four use the same page, the off-host carrier paths still have to be controlled jointly: the host check alone does not rule out a bypass through other carriers.
- **21+20 layers:** the four checked cut sizes are 2, 1, 1, 2. Here one virtual pair uses page 0 and three use page 1. The profile gives diverse attachment geometry, but four separate compact Sulanke wires in that profile cannot fit Euler; at least one module or its overlap must change.

### Charge geometry before mounting

Let an old rank-nine body have (u) vertices, (m) edges, and share (t) actual body vertices with the host apart from the two tips. Its private part contributes (u-t) new vertices, at least (m-\binom{t}{2}) new old-body edges, and at least (u-t) new tip contacts, since every private old-body site is covered by a tip. If these private parts are disjoint outside the host, its minimum charge against the initial two-layer Euler slack is (m-5u+5t-\binom{t}{2}). This is a necessary bound, not a promise that it is attained.

This host starts with 7 units of slack. The mixed-page profile charges a minimum of 8 for four separate compact bodies (11/50), so no amount of owner switching can finish that combination. Replacing one of its two-overlap bodies with a genuinely sparser 29/134 rank-nine body lowers the lower bound by 6. That makes it an admissible architecture to design around, **not** a drawn sparse wire. The useful next move is to carry a sparse wire through the actual separator pair or design carrier overlap that prevents off-host bypasses.

From the repository root, run `python path/to/verify.py --tools tools --drat-trim /path/to/drat-trim` with NetworkX and PySAT installed. Use `--host-only` to check the two positive host drawings without replaying the DRAT. Generated CNF hash: `56527bdf8846be11cd2280218c3a9afe848f8659fa43eacc69aff32f2fdb12fe`.
