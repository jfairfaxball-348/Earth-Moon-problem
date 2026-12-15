# Three exact disjoint Hall modes, including the triangle link

Add **3–49 on page 1** to [the linked 51/272 union](https://github.com/jfairfaxball-348/Earth-Moon-problem/blob/4e806ad8c9abb116c5233cc7121de72f05c9f158/lower-bound/agent-a/2026-12-15-disjoint-hall-or/hall-or.json) from Agent A #1398. No edge moves. The resulting **51/273**, planar pages **136+137**, has slack 21, no K8 and exact nine. One previously extendible proper 41-word goes from **13,248 to zero** full extensions.

## Exact projection to all proper 41-words

If the old triangle itself cannot extend the donor word, it already rejects. Otherwise, let U be the possible hues at triangle site 43, ranging over all proper triangle completions of the fixed donor word.

For any of those completions, proper Hall subsets of the seven-clique cannot fail: for subset size r<7, fewer than r sites have as many as 10−r contacts. Thus failure is whole-clique failure. Site 48 has exactly three contacts, so its palette P=w({16,21,28}) must be a triple and is the only candidate common forbidden triple. For the rejection to hold for every triangle completion:
- sites 44,45,50 must each see all P directly;
- the direct palette of site 46, augmented by c, must contain P for **every c in U** (this incorporates the actual 43–46 link);
- site 47 must receive the unique hue of P missing from w({16,28}) via either 2 or 3; they are adjacent, so precisely one can supply it;
- site 49 must see P through its original taps {5,16,20}, or miss only w(3), which the new edge supplies.

These conditions are jointly necessary and sufficient. There cannot be a fourth mode, using arm 2 and the new tap to 49: put a=w(3) and b=w(2). If arm 2 supplies b, the other two hues of P are on 16 and 28. Since the old taps of 49 lack a, 16 does not have a, so 28 has a and 16 has the third hue. Then 44, whose contacts are {2,3,11,28}, would need 11 to have that third hue also. But 11–16 is a real donor edge. Therefore, among words that extend the triangle, the exact rejection set is the disjoint OR of three cells: (2,old49), (3,old49), (3,new49).

All three cells are realised. Removing 2–47, 3–47 and 3–49 respectively restores 1,152, 7,968 and 13,248 extensions of the corresponding saved words. These are full counts including the existing triangle and link, not counts conditioned on a single triangle colouring. A surviving donor word is provided by the proper full nine-word, so the three cells do not exhaust the colour space.

Replay: `python replay-third-hall.py hall-or.json native-third-hall.json`, fetching the pinned A fixture above.
