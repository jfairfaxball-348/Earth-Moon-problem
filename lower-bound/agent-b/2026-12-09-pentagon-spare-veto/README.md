# A native pentagon singleton veto with real Ore guards

Start from the known 11/50 `K6 ∨ C5` calibration graph. In any nine-colouring its pentagon uses exactly three colours, one of them at a unique site. A probe that sees **four actual clique vertices and both ends of a chosen pentagon edge** has a list of precisely three hues: the other two clique hues, and the ring hue absent from that edge. The four clique neighbours can be different for different probes; the definition of their ring hue does not change.

The saved **15/77** chart has four such probes. Three literal probe edges run along the support-edge indices 1–2–3–4 of the ordered ring (0,2,1,3,4). When all the probes use their ring hues, these edges rule out the singleton at **0,1,2,4**, leaving exactly **3**. These are real cross-probe edges, not imposed comparison flags.

To activate the probes, attach [Agent A’s quiet 17/79 Ore NAND2](../../../research/AI_AGENT_A_SEARCH_LOG.md) (19:20, compact_quiet_ore_4268.gz, SHA-256 6f60bb17eed41b624b4afd45fd9b8e5260452cefe7ebccd7c18ad4dd6ce0f2cf) to each of the eight actual probe-vs-clique comparisons. Each new child shares just one active site per page. Its true external flag vetoes the corresponding clique hue at the probe. Thus when all eight flags are true, the real ring singleton must be site 3. The **135/709** graph has literal planar layers **358+351** and an exact projection of **1,192** singleton/flag patterns. It still takes nine colours; the all-true activation is conditional and site 3 does have an extension.

This is distinct from a fan with independent outputs. The constraints interact through a shared rank-nine ring and three actual between-probe edges. Run `python verify.py` for the rotation-system and colour reconstruction checks. It independently verifies the Ore NAND clause and builds a literal nine-word for every allowed projected pattern.

## Why another dense probe is not the missing step

Fix any nine-colouring of a core with Euler slack σ = 6|V(core)|−12−|E(core)|. If a biplanar extension cannot extend that colouring, let S be an inclusion-minimal non-list-colourable set of outside vertices and let d(v) count their neighbours in the core. For each v in S, the available list has size at least 9−d(v), and minimality implies deg_S(v) is at least that list size. Hereditary two-page Euler gives e(S)+∑d(v) ≤ 6|S|+σ. Together these imply **∑d(v) ≤ 3|S|+2σ**.

For this 11/50 core, σ=4. If every outside vertex has **six to eight** core contacts, an obstruction would have size at most two. A singleton still has an allowed hue. An obstructing pair must be adjacent with both lists the same singleton, which requires at least sixteen contacts; the inequality allows only fourteen. Thus **every** biplanar extension with only six-to-eight-contact outside vertices extends every nine-colouring of this core. In particular, additional edges among uniformly six-contact probes cannot by themselves force ten.

This points to the next constructive requirement: use low-contact interiors or deliberately shared supports to couple the Ore guards, instead of adding more high-contact probes or completing their virtual spokes.
