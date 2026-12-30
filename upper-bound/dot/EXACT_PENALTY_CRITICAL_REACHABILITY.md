# Exact-penalty critical vertex mobility and immutable overload separation

30 Dec 2026. General fixed-high palette work extending EXACT_PENALTY_PALETTE_OVERLOADS. At least two singleton sinks plus any other palettes summing11. At W=Phi+q minimum, min q tie, q_i actual minimum #low deletions to list-color side i. No assumption all parts degree-capped or q=number of bad components. No BK/no-lowK8 for this structural result.

Call a low vertex CRITICAL in current assignment if it belongs to SOME minimum deletion set of its own palette (equivalently deleting it lowers q_i by1). Prior exact-penalty bound: every critical vertex is saturated own degree r_i, never overloaded; every overload is original d12, own excess1, others0, and any move out must increase total q by1 (cost Phi−1).

## 1. Criticality transfers to all low neighbors in allowed palettes

For any critical low v, let T_i be a minimum deletion set containing v, and choose a proper coloring after deleting T_i. Every one of v's r_i same-side neighbors must be present and use DISTINCT labels from its palette: otherwise a label missing allows restoring v and lowers q_i. Thus any SAME-SIDE LOW neighbor u can replace v in the deletion set: uncolor u, give v u's old label (no other neighbor has it), retaining same q_i. Hence every such u is also critical in the ORIGINAL partition. No high vertex is moved/uncolored.

Show all other excesses of v nonnegative: if d_j(v)<r_j then moving it from saturated own side to j (Phi decreases) lets it be colored greedily in a coloring after minimum deletions in j, and its deletion from i reduces q_i1, contradict W minimum. Thus all other excesses>=0, at most one +1 (original d12), none for root11. Every other destination with exact d_j=r_j is zero-cost.

For any zero destination j, switch v into j. Source q_i decreases1. Destination q_j must increase exactly1, else W decreases. The new partition has same W and total q (and v is itself critical there, deleting v restores old optimum j deletion set). Moreover EVERY low j-neighbor u of v is now critical in j: if some old min deletion set of j contained u, then after adding v there would be <=r_j−1 remaining neighbors and a greedy color, impossible q_j increase1. Thus choose old min deletion set excluding u, add u to it, then color remaining with v present (v loses a neighbor, has <=r_j−1 and can use a missing label). This is a minimum deletion set of size q_j+1 containing u.

So at W/min-q optimum:
- any same-palette low neighbor of a critical low is already critical;
- any low neighbor in a zero destination becomes critical by switching the marker v there;
- only the unique forbidden +1 palette can block low-neighbor activation, and no such limitation exists at a root11.

These are actual partial-coloring statements, even with many defective components or overloaded vertices elsewhere.

## 2. Overload vertices are ANTICOMPLETE to all current critical lows

Let u original d12 overload in any nonsingleton palette. (Singletons cannot overload, prior proof.) Suppose u adjacent critical v. If they share a palette, §1 same-color deletion exchange makes u critical, contrary overload bound.

If they are in different palettes, choose a singleton destination for v at zero cost (there are at least2, at most1 forbidden). If v already in a singleton one may simply apply original defect-overload exclusion; otherwise choose one of the two. Neither choice moves u or changes u's own-degree excess because v was NOT in u's own palette and is not moving into it. New state is W/min-q optimum; v is critical in a singleton, which is a blocked singleton or endpoint of a bad edge because singleton degree cap1. But §4 EXACT_PENALTY_PALETTE_OVERLOADS forbids ANY adjacent overload to such a singleton low. Contradiction.

Therefore every overload low has NO edge to any low that belongs to some minimum deletion set in the same partition. This strengthens separation from singleton defects to all critical deletion candidates.

## 3. Invariant under arbitrary-length critical switches

Take any initial W/min-q optimum and mark its original overload vertices O. Consider ALL states reachable by zero-cost palette switches of current critical lows (and optionally actual within-palette changes of chosen minimum deletion sets, which do not modify partition). Each step keeps W and total q optimal by §1.

Inductively every original u in O remains overloaded in same palette forever: no switched critical vertex can be adjacent u by §2, so none of its neighbor palette memberships changes; u itself cannot be critical hence not moved. Therefore if U is union of all low vertices ever critical in these reachable optimal states, O is anticomplete to U, and all of O's original neighbor palette assignments remain fixed throughout this entire orbit. This is an actual arbitrary-length invariant, not a guess about termination.

Furthermore, for any reachable assignment where v in U is critical, every low neighbor in its own palette or a zero destination belongs to U. Thus v has at most r_j+1 low neighbors outside U, all lying in its unique forbidden palette j if original d12; reachable roots have NO low neighbors outside U. If forbidden palette is singleton then two such outside neighbors (if present) must be nonadjacent: singleton degree cap1, same-label low edge would make both critical, impossible outside U.

## 4. Target

To obtain 11 one must show either q=0 or the critical reachable orbit cannot be separated from necessary overloads/high boundaries. In H4 big7 case existing overloads are permanently shielded from all reachable defects under zero switches, while positive singleton defect implies S+v non7colorable with Delta<=8, and all existing overload vertices lie outside the reached region. An 8critical support linking these regions might yield a controlled nonzero switch that breaks shield while reducing q. At present no proof of such coupling/termination. Arbitrary H with several small palettes may permit stronger face-propagation because unique forbidden palette has fewer vertices. Universal upper bound remains12.
