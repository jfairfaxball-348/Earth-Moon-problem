# Native seven-tap reserve readouts

The mixed 11-site panel is K6 with guard edge (5,6) removed, completely joined to the path **0–4–3–2–1**. Instead of a full cap, take two distinct seven-tap readers. Each sees guards **5,6,8,9,10** (omits guard 7); reader 11 sees rim sites **0,2**, and reader 12 sees **2,3**. The readers are adjacent.

- The first reader alone gives **12/55 [28+27]**, no transfers from the inherited core.
- Both readers plus their literal comparison give **13/63 [31+32]**, moving only (2,6) from page 1 to page 0. This graph is exactly eight-chromatic.
- Restore missing guard edge (5,6) in page 1, moving just reader comparison (11,12) to page 0. The result is **13/64 [32+32]**, exactly nine-chromatic. Thus one actual drawable edge raises the rank of the whole assembly, with no blanket cap.

**Exact reserve rule.** In any nine-word in which the guard pair differs and both rim tap pairs see the same two colours, the six guard hues and the path's at least three hues are disjoint, so the path uses exactly three. Both readers have precisely the same two available hues: the omitted guard hue and the unobserved third rim hue. The edge enforces that they consume both, one each. The checker supplies a literal parent word and both reversed assignments, so this conditional interface is live. It does not assert that a specific reader always takes the omitted guard hue.

**Critical rank step.** At seven hues before the restoration, the guard pair must agree (otherwise the five-site path needs at least two colours on top of six guard hues). All remaining path colours alternate. Each reader sees four distinct guard hues and both path hues, so both can only use the same omitted guard hue, contradicting their edge. A literal eight-word verifies equality. After (5,6) is restored, at eight hues the six guards must differ and the two path hues alternate; each reader now sees five guard hues and both path hues, and again both would require the same omitted guard hue. The supplied nine-word verifies exact nine.

The 13/64 chart contains a 12/56 nine-critical core after eight edge deletions and removal of one isolated old label. This core is the familiar K5 joined to a Hajós join of two K4s, isomorphic to the earlier 12/56 Ore-join portal donor; **it is not a new abstract donor**. The new practical ingredient is the explicit mixed-panel routing, two-color reserve relation, and one-edge rank step. All 56 core edge-deletion eight-words are supplied with old labels intact.

```
python replay-mixed-readouts.py mixed-seven-readout.json mixed-reserve-pair.json mixed-restored-guard-6.json mixed-readout-critical.json
```

The local 13/63 drawing did not admit either omitted-guard wire in its fixed assignment or after any one edge move, so taking a named output needs a genuinely different route. A full ten-colour candidate is not claimed.
