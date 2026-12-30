# Precolor all high vertices, then exchange low list-defects with three reserved classes

30 Dec 2026. New alternative all-order mechanism independent of 3-/4-colorability of original high graph. Uses minimality to PRECOLOR high graph with 11 colors, not force it into three independent sets. Leaves a list-coloring problem entirely on low vertices; actual optimal exchanges move the residual degree-9 defects. No BK/list-BK claimed for this route.

## 1. Reduction for completely arbitrary original H

In hypothetical minimum biplanar non-11-colorable G, original high induced graph H0 is proper (>=24 original roots), hence has a proper 11-coloring by minimality. Fix ANY such coloring on highs and choose ANY three of its color classes as reserved. Let fixed high seeds C1,C2,C3 be those classes; other original highs K carry fixed labels in the remaining eight colors and are required to STAY outside the reserved classes. All original-low vertices freely assignable to three independent sets S_j extending C_j (possibly unassigned). Choose S_j maximizing total assigned ordinary vertices, then minimizing e(R) for R=G−union S_j (including K). Tiebreak arbitrary or optimize #defects as needed.

Every remaining ordinary v has >=1 neighbor in each S_j, else increase assigned count. Thus d_R(v)<=9; original degree11 vertices <=8 automatically. Precolor remaining K by fixed eight high colors. For L=R−K, each ordinary list has size>=8−d_K(v)>=d_L(v)−1; if d_R(v)<=8, size>=d_L(v). The **dangerous vertices B** with d_R(v)=9 are exactly original degree12 remaining vertices seeing precisely ONE neighbor in EACH of the reserved classes (three total). Only these may have one-unit degree-list deficiency. All high vertices already properly colored, no need lower their current degree OR H 3-colorable. This is genuinely arbitrary H.

If B empty, low lists degree-sized. Every connected non-Gallai component of L colors by standard degree-choosability; each Gallai component with ANY vertex with list surplus colors greedily. Only tight uncolorable Gallai components can obstruct. Canonical degree-list bad assignment forces EVERY v of such component to have d_R(v)=8 with all its d_K(v) high neighbors DISTINCT colors. In particular private vertex of a low leaf block has d_L(v)<=6 (no-low-K8; odd cycles degree2), so has >=2 high neighbors with distinct preset colors. Thus even remaining degree-list obstruction forces actual high contacts at private Gallai positions. An 8-coloring of K different from the originally fixed one may also be used after S chosen (all other highs reserved outside, proper among K enough). No guarantee list extension merely from d_R<=9; we deliberately do not substitute ordinary BK for list-coloring.

## 2. Optimal exchange of a bad ordinary vertex

Let v∈B and u its unique neighbor in S_j. If u original high, preassigned and not movable. If u original low, EACH other reserved class has a neighbor of u: otherwise move u into that other class and assign v to its former S_j (unique blocker removed), increase number of assigned lows, contradiction. Independence preserved since v had only one S_j-neighbor and u could freely enter the other class. Hence d_R(u)<=d_G(u)−2<=10.

Now simply swap v into S_j and u out into R, keep all other assignments. Preserves assigned count, actual high seeds untouched. Residual edge count change

    e(R_new)−e(R) = −d_R(v)+d_R(u)−1 = d_R(u)−10 <=0

(the one uv edge not retained). By minimizing e(R), equality required: u original degree12 and d_R(u)=10, exactly ONE neighbor in each other class and no S_j-neighbor except v after swap. New residual degree of u exactly9. Thus **dangerous low vacancy can exchange with ANY of its three movable unique blockers, and the blocker becomes dangerous; all optimality conditions persist**, arbitrary number and degree of high vertices. In particular if v has no original high neighbor, all three exchanges available. This is a direct analogue of residual 8critical exchange but needs no unknown F, and uses 3 reserved classes with all high properly precolored across eleven.

Also any other original low w∈R adjacent u and not v cannot have u as its sole S_j-neighbor (would become assignable after swap, contradict maximal number assigned). Thus if w already dangerous and adjacent u, then w adjacent v. This exact local first-return condition constrains a moving vacancy's frontier.

More explicitly after a movable swap:
* original dangerous v leaves and u enters danger (net0);
* other dangerous w adjacent v but not u lose one R-neighbor and cease dangerous;
* dangerous w adjacent u but not v impossible by unique-blocker argument;
* ordinary w of old d_R=8 adjacent u but not v become dangerous (must previously have >=2 S_j contacts, because still sees class after swap).
If among max-coverage/e-min partitions minimize #dangerous lows, then every such exchange has #newly dangerous >= #eliminated other dangerous (opposite if maximize). Can use weighted tie-break with caution; no fixed high class recolor during swap. This isolates exact recurrence of degree-9 low defects, not mere counting of high vertices.

## 3. What remains

Need prove either can choose/modify high 11-coloring and 3 reserved labels to eliminate B and tight Gallai obstructions, or use degree-minus-one AT/affine repair for B, or vacancy exchange first-return argument showing a reducible patch. This is potentially useful precisely when high graph not 4-colorable: high graph already smaller, so precoloring it is free by minimality, and high count/degree never appears in low residual degree budget. Compare owner repo FOUR_HIGH_VERTICES Proposition19 and Rabern-Vlessis arXiv:2612.39535 first-return exchanges; new setup uses preassigned ALL high colors rather than isolate high in a four-color group, and arbitrary induced low list degrees rather than demand an 8critical ordinary graph. Not a proof all 8-list residuals color. No generic finite graph-order test. Universal upper bound remains12.
