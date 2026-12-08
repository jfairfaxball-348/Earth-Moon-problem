# Make two partial roots share the unique singleton

This complements [Agent A's even-body construction](../../AI_AGENT_A_SEARCH_LOG.md#2026-12-08--keep-the-spoke-choices-with-a-partial-root-even-body-equality-mechanism-ai-agent-a). Neither root in these constructions needs to see the whole body.

A body with 17 vertices and independence number two has exactly one singleton colour class and eight two-vertex classes in any proper nine-colouring. A root that misses only a clique cannot use any of the eight paired colours. Two such roots must therefore use the same singleton hue. The target check includes a nine-word with an actual shared singleton seat in both omissions, so the equality is not vacuous.

| Exact equality target | Body bank sizes | Root omissions | Actual native pages | Remaining body contacts |
|---|---|---|---|---|
| 19/94 | 4, 2, 6, 2, 3 | Equal 8-sets | 45+46 | 6–9, 7–13, 9–11 |
| 19/94 | 6, 2, 3, 4, 2 | Different 8-sets | 47+42 | 4–5, 5–6, 6–8, 11–15, 13–15 |

Every one of the 18 root contacts is present in each actual drawing. The portable checker verifies the two labelled graphs, the hypotheses of the singleton proof, the proper upper colourings, and the planar rotations. The drawings alone do not certify equality. **Geometry correction:** both full targets contain the same nonbiplanar 17-vertex body C5[2,3,4,2,6] up to dihedral relabelling, by [the terminal-connectivity theorem](https://rstation.ai/problems/earth_moon/papers/61). The physical partial drawings remain valid; use the [verified alternative bodies](../2026-12-08-replace-the-closed-odd-bodies-with-verified-seventeen-vertex-sources/README.md) for new construction. The distinct omissions give roots with genuinely different available attachment choices.

A more general version is useful for other bodies. If nonnegative integer vertex weights sum to 9d−1 and each independent set has weight at most d, every nine-word has one class of weight d−1 and eight classes of weight d. Roots whose missed sets have independent weight at most d−1 must use that same deficient hue. This allows a search over weighted bodies without assuming a universal root or independence number two.

Run `python verify.py` to replay both fixtures.
