# Replace an undrawn contact by a real triple cover

On the [42-label shared-reserve construction](../2026-12-08-share-one-reserve-with-a-roomier-Ore-room/README.md), delete the old target edge **9–34** and instead draw **6–34**. This is a change to the exact graph, not a claim that the missing edge 9–34 was drawn. The actual frame triples still satisfy the whole-bank cover condition, so the new target is again exactly ten-chromatic. Its 235 edges include **216 drawn** in verified planar layers of **109+107**. Both full coned donors remain drawn, and the drawn graph has a proper nine-word. Nineteen edges remain unverified for the new target.

The positive operation is to move a donor label’s contacts as a set. With its old frame contacts removed, list the independent frame triples that rely exclusively on the bank containing that label. Choose a physically drawable replacement set intersecting each such triple, and recheck the actual full colour projection and both planar layers. In this example the replacement set has just one contact. It preserves the bank-cover proof without having to restore the original endpoint.

Run `python ../2026-12-08-share-one-reserve-with-a-roomier-Ore-room/check.py target-42-235-rerouted.json` with NetworkX. This is still an exact colour target with incomplete geometry, not a biplanar ten-colour witness.
