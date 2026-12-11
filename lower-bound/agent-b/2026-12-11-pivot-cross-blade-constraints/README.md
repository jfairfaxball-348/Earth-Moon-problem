# Cross-blade constraints at a literal pivot rim

Start with the [restored open rims](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/876) built from Agent A's edge-critical pivot triangle. Both operations below keep a real reserve and explicit colourings before and after it.

* **Native cross-blade overlap.** Identify one nonanchor vertex from each of two different blades, after checking that the identification is legal in both pages. Examples give 45/236 and 75/394. Because the two sites come from different blades, each of the original sparse rank-nine donor copies remains injected; the joint graph nevertheless excludes at least the explicit nine-colouring of the separate blades stored in the certificate, which used different colours at the two identified sites.
* **Four-rim observation.** The 47/246 example inserts one degree-nine vertex that observes all four actual (K_4) rim labels, including both reserve endpoints, plus five other old labels. The observer forbids a checked proper nine-colouring of the parent in which its nine neighbours use nine distinct hues. Every proper equal-end pre-reserve colouring of the parent still extends, because its two reserve endpoints agree and the observer sees at most eight hues.

These are actual two-page labelled graphs with genuine cross-blade constraints. Ordinary nine-colourings with the reserve in place are explicit in all examples. They are not ten-colour witnesses.

Run `python verify.py` for the independent standard-library verification of the actual rotations, label map or nine literal contacts, and ordinary-nine and pre-reserve words.
