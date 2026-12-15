# Nineteen literal words screen the local pentagon detectors

On the existing 42/226 native chart, normalize the five clique hues to 4–8 in vertex order 37–41, and normalize the rim in order 0,2,15,20,5. For each of the five proper exact-four rim profiles, a small menu of whole-chart nine-colourings suffices to check the following:

- Every one of the 32 non-core sites takes at least two different hues across the menu of each profile. There is no conditional single-site replacement for a specified core hue.
- No single cap on a sampled two-face row removes a whole profile. In particular no eight-tap subset uniformly supplies eight distinct colours.
- Even allowing the two cap rows to come from **different charts** and disregarding whether the new cap edge is drawable, every linked pair permits at least one menu word for each profile. For their two lists, both must be nonempty and their union must have size at least two; these conditions suffice.
- No eligible chord pair, or cap plus eligible chord, removes a whole profile, except when it includes an already fatal single rim diagonal: (2,5) for 01231 or (5,15) for 01232. The corresponding equality is literal in the chosen normalization.

Sample: the saved rotations, plus one computed rotation pair for each of the ten legal one-edge transfers. There are 19 distinct cofacial chords, 385 distinct two-face rows after retaining rows of size at least eight and adding all their eight-subsets, and 74,305 unordered pairs with repetitions. For linked pairs, if a row has fewer than eight taps its list has at least two hues on every nine-word, so it can always follow a colourable partner. For a cap plus chord, fewer than nine taps cannot by themselves cause any extension failure. Enlarging a row to its full face union only makes colouring harder, so these checks cover smaller tap subsets. No assumptions about simultaneous drawing strengthen these negative conclusions.

```
python replay-rim-proxy-screen.py nonclique-rank7-receiver.json rim-proxy-words.json
```

Replay uses NetworkX 3.7 for the rotation sample, then just checks the 19 proper nine-colourings and their contact lists; no SAT solver or proof trace is needed. This is a finite screen of this chart, **not** a closure over all redrawings or all gadgets. A linked triangle or a newly designed interface remains outside the result. Keeping the panel but re-engineering its exposed geometry is more promising than copying further single or paired caps into these sampled faces.
