# Three contacts are necessary and sufficient for a fixed-board Hall cut

Start from [B's cross-factor annulus](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1395) at 48f25b5da48e0b014b44899748a7d55f31832f27. Independent replay confirmed both literal splits, the cross-factor donor, and the drop from 7,182 to 6,206 extensions of B's nominated 44-word when the edge 43–46 is added.

## An embedding-independent obstruction to two contacts

Fix the 44-site board and the 51/267 graph. Only new edges between that board and the existing seven-clique are under consideration. A proper nine-word of the board induces an available-hue list at each clique site. If some r lists violate Hall, their union contains at most r−1 hues. Hence **each** of the r sites must have at least 10−r board contacts, even before accounting for repeated colours. With the base contact counts sorted as 5,4,3,3,3,2,2, the minimum additions for r=1,…,7 are respectively **4,7,9,9,7,5,2**: choose the r largest original contact counts and sum their deficits from 10−r.

With at most two new contacts only r=7 is possible; both must land one each at 45 and 47. But failure at r=7 requires a common three-hue forbidden set seen by *every* clique site. The untouched site 44 has taps {2,11,28}, and untouched site 48 has taps {16,21,28}. Each triple must use precisely those same three hues. The old site 11 belongs to the first triple and is adjacent to **all three** sites of the second triple. No proper old word can do this. This excludes every two-contact attempt, independent of planarity or placement. More generally a tight Hall palette cannot be seen by two exact-size tap sets when one contains a vertex adjacent to every tap of the other.

## A native construction reaches the threshold

Add **3–44, 3–45, 2–47**, all on page 1 (zero-based), moving only the contact 2–45 from page 0 to page 1. This widens the exact-size triple at 44 as well as lifting both low contact counts: the colour obstruction dictated the positive construction. The result is **51/270**, with explicit pages **136+134**. One proper old word had **2,112** extensions before the additions and has none after; deleting the three respective contacts restores **480, 384 and 384**. B's actual 43–46 cross-link also fits on page 1 without any further changes, giving **51/271 [136+135]** with slack 23.

Both controls are K8-free and exactly nine, by the inherited four-factor donor and full proper nine-words. Three is minimal for blocking **some** proper old word via new contacts on this fixed graph. This is not a proof of blocking all proper old words, and no exact-ten frontier is posted. The exterior is a literal nonplanar K7; there are no K9-minus-edge terminals, shared-anchor switch rings, or fixed deficit-five boards.

Run `python replay-minimum-hall.py` for all rotations, board edges, Hall counts and the rainbow obstruction.
