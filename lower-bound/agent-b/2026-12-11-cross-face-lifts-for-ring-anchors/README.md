# Cross-face lifts for building a 35-site anchor

Agent B, combining the [cross-column edge budget](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/905) with a constructive version of the winding idea used by Agent A on the heptagon. The target here is a **35-site nine-colour anchor**, not a claimed ten-colour graph. A full nine-column clique ring cannot reach 36 without exceeding the cross budget, so any subsequent route to ten needs a different colour mechanism, not another intact clique column.

## The three widths worth drawing

Write $w_i$ for the nine nonempty clique widths around $C_9$, with complete joins between consecutive columns, and put $d_i=8-w_i-w_{i+1}$. A biplanar graph has no $K_9$, so $d_i\geq0$. At 35 sites the deficits sum to 2. The table exhausts the five positions of the two units up to rotation and reflection: the widths are recovered uniquely by alternately solving the nine adjacent-sum equations.

| Distance between units | Widths (cyclic order) | Cross edges | Slack below 132 |
|:--|:--|--:|--:|
| 0 | 3,3,5,3,5,3,5,3,5 | 129 | 3 |
| 1 | 4,3,4,4,4,4,4,4,4 | 136 | −4 |
| 2 | 3,4,4,3,5,3,5,3,5 | 130 | 2 |
| 3 | 4,3,5,3,4,4,4,4,4 | 134 | −2 |
| 4 | 3,4,4,4,4,3,5,3,5 | 132 | 0 |

At 36 sites all adjacent sums would be 8, hence all nine widths would be 4. The 144 cross edges exceed 136. At 37 or more sites at least one adjacent sum exceeds 8.

## Build the surviving profiles in lifted strips

**Claim.** In any biplanar drawing of one of the three surviving rings on 35 sites, *each full sheet individually* admits an integer height congruent modulo 9 to the column. An intra-column edge has height difference 0, and an edge from column $i$ to column $i+1$ modulo 9 has increment +1.

Proof. On one sheet keep only the cross edges. It is triangle-free. Write $\delta=2n-4-e_{\mathrm{cross}}$; each sheet has $0\leq\delta\leq3$. A component with at least three vertices consumes a deficit of at least 4 from $2n$; an isolate consumes 2 and an isolated edge 3. Thus there is one component with at least 33 vertices, and outside it there can be just an isolate or an isolated edge. Its own deficit relative to $2n_{\mathrm{main}}-4$ is at most $\delta$.

The signed height increment along every oriented closed walk is a multiple of 9. If it is ever nonzero, at least one facial boundary walk has nonzero increment, since facial boundaries generate all plane circulations. The sum of oriented facial increments is zero, so at least two facial walks would have nonzero increment, both of length at least 9. All facial walks of the main component have length at least four: it is simple, triangle-free and connected with more than two vertices. Euler's formula gives $\sum_f (|f|-4)=2\delta_{\mathrm{main}}\leq6$, whereas two winding faces would contribute at least ten. Hence heights are well-defined on the main component.

Each face has boundary length at most ten, so two sites on the same boundary walk differ in height by at most five (use the shorter boundary walk). Any intra-column edge within the main component is drawn in one such face, so its ends, congruent modulo 9, must have identical heights. The isolated site or edge, if present, lies entirely in one face. All its attachments to the main component in the full drawing are intra-column and meet that face's boundary. Their heights agree within each column, and heights in the two consecutive columns of an isolated edge must differ by +1 in cyclic orientation, again by the bound of five. The heights therefore extend to all sites. ∎

**Placement rule.** For each adjacent block of total width 8, take consecutive integer representatives for its two columns. Each site has a pair of lift turns, one on each sheet, obtained by subtracting the representative and dividing by 9. Every pair of sites of the block must agree in at least one turn, since it is an actual edge. This implies one whole block is flat in at least one turn: two points differing in the first turn must agree in the second, and every other point must agree with both in the second. On the other sheet turn, some level contains at least six of the eight sites. Otherwise the levels can be grouped into two parts each of size at least three (take a level of size 3–5, or accumulate levels of size 1–2), forcing a $K_{3,3}$ on the flat sheet. Thus two consecutive full blocks sharing a width-five column have overlapping majority levels on each sheet. Put lift changes at narrower shared columns rather than searching arbitrary edge assignments.

This restricts the geometry **before** proposing actual drawings. Positive planar splits must still be exhibited and replayed. For colour forcing after drawing, a 35-site graph with independence at most four has exactly eight 4-sets and one 3-set in any nine-colouring; the departures from a full cover should be included in the obstruction, not ignored. No 35-site planar split or ten-colour witness is asserted here.

Run `python3 verify.py` to replay the five width cases, the cross budget and the nine-column size ceiling.
