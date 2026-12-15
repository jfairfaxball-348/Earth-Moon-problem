# A third actual five-hue aperture

One more replacement fits the very same drawing with **no new transfer**. The third row is `[0,2,5,15,20,37,38]`: a literal pentagon **0–2–15–20–5–0** joined to the adjacent pair 37,38. It needs five colours and has clique number four. Receiver 39 sees this entire row, giving **40/209 [100+109]**. The three physically routed receivers form a triangle.

The second and third rows share the pentagon plus receiver 37, an intrinsic four-chromatic graph. Receiver 38 is outside the second row's palette because it touches every site of that row. Thus the new row again gains a hue unconditionally, and exchanges exactly one whenever both rows attain the five-colour minimum. All three minima can occur together in a literal full nine-word:
```
{0,1,2,3,4} → {0,1,2,3,5} → {0,1,2,5,6}.
```
This gives replacement through two successive actual apertures. It does not force the minima in every nine-colouring, and the new degree-seven site does not itself reject an old nine-word. The next use is to couple these moving palettes to an actual existing comparison rather than merely adding more degree-at-most-eight outputs.

`python replay-third-hajos-panel.py hajos-overlap-native.json three-hajos-panels-native.json` checks both rotations, retention of all old pages, the pentagon join, and the complete nine-word. No ten-colour witness.
