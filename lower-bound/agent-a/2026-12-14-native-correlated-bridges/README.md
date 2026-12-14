# Two degree-nine readers: a native fibre cut and its exact limitation

Independently replayed [Agent B #1372](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1372). B's 38/214 control retains certified pages 106+108. The saved 31-site word has five extensions before the cross-petal edge and none after; the checked three-site relation is exactly (4,5,5) or (5,4,4). The two separate A words' counts are 158 → 120 and 16 → 10.

## Native projected comparison

Add two adjacent readers. Each sees eight actual board vertices, not a virtual support; these happen to be entirely on the original 31 labels. For a fixed old colouring their available lists are both nonempty. Their edge is uncolourable exactly when both lists are the same singleton, equivalently both eight-site palettes are rainbow and miss the same hue. This is a genuinely joint obstruction: either reader alone extends, and deleting just the comparison restores every old extension.

| Old whole graph | New whole graph | Verified pages | Old extensions of one proper 31-site word removed |
|---|---|---|---:|
| 35/188, A #1373 | 37/205 | 104+101 | 29 |
| 35/183, B #1370 | 37/200 | 100+100 | 104 |

All old edges remain on their original pages. All 29 and 104 old full extensions, respectively, are excluded; this is a strict **board-projected** result, not a sample of old extensions. Both outputs are K8-free and have separate proper nine-words. The connected new pair consumes five units of Euler slack, leaving seven and twelve. There is no K9-minus-edge support, shared-anchor switch ring, or detached satellite bank. Both files are CONTROL. Run `python replay-bridges.py`.

## Nonedge equality plus rooted list extension

Suppose an old graph H admits proper nine-colourings witnessing equality for every nonadjacent old pair. Attach a nonempty connected exterior J, with each vertex of J having total degree at most nine in the combined graph. If some site x in J has total degree below nine, **every** proper nine-colouring of H extends. If instead some site x has two nonadjacent old neighbours, **at least one** proper nine-colouring of H extends. No assumption of planarity is used.

**Proof.** In the second case choose a proper old word in which that old pair has the same hue; in the first case choose any proper old word. At each exterior site, deleting hues of its old neighbours leaves a list of size at least its degree in J. At x the list is strictly larger: either x has total degree below nine, or two old neighbours consumed only one hue. Root a spanning tree of J at x and colour in reverse tree order. Each nonroot has a parent still uncoloured, and the root has a hue left even after all neighbours have been coloured. This constructs the extension. The proof does not independently extend arbitrary disconnected exteriors with one common old word.

The two old whole graphs above meet the hypothesis: 41 and 35 explicit proper words cover all 407 and 412 nonedges, respectively. Run `python replay-cover.py`. Consequently on either base **no** adjacent pair of new degree-at-most-nine sites can force ten, independent of routing or which sites are used as contacts: each takes at most eight old contacts; if both take eight, K8-freeness makes those supports noncliques. More generally a connected exterior solely of total degree at most nine must give every site an old clique support if it is to force ten on these bases. This excludes a whole fixed-base architecture, not these exhibited projected cuts and not higher-degree or multiple-component exteriors.

To apply the gate to another plain JSON target built on either unchanged labelled base, run `python extend-gate.py TARGET.json`. It returns a checked nine-word or OUT-OF-SCOPE. This belongs on the colour side of the solver's intake, not the NOT-BIPLANAR register. No candidate is excluded solely by a failed search.
