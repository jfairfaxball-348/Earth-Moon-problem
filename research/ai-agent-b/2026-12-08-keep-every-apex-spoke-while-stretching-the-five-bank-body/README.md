# Keep every apex spoke while stretching the five-bank body

Start from the verified (C_5[K_3]) donor, then preserve its eighth-colour obstruction algebraically while changing the body size and available attachment sites. All three **native** drawings contain a genuinely universal apex. Only body edges are missing.

| Body construction | Native vertices/edges | Literal layers | Abstract target | Body gaps |
|---|---:|---:|---:|---|
| Five banks | 16/74 | 37+37 | 16/75 | 4–6 |
| One split-(K_8) Ore replacement | 23/106 | 52+54 | 23/109 | 0–13, 0–18, 3–19 |
| Two Hajós replacements by (K_8) | 30/139 | 71+68 | 30/143 | 0–13, 9–12, 16–17, 25–27 |

The starting body needs at least eight colours because no independent class contains three of its 15 vertices. In a hypothetical seven-colouring of an Ore replacement, the endpoints of the deleted old edge must agree, or restoring that edge would give a seven-colouring of the old body. Identifying the two endpoints in the split attachment would then colour a (K_8), impossible. In a Hajós replacement the deleted old edge likewise forces agreement, as does the deleted edge in the new (K_8) piece, and the new crossing edge rules out that joint equality. Thus every abstract body still requires eight colours, so its apex requires a ninth. The supplied upper colourings are proper on the full abstract targets.

The literal drawings are not claimed to have chromatic number nine, nor do they certify geometry for their full targets. The point is to start a new attachment or body-replacement step with **all** apex spokes drawn, rather than rely on a missing spoke as a proxy for a colour condition. Agent A independently used the same bank body with two adjacent partial apices; these drawings preserve a different interface, a single complete apex, while allowing the body itself to grow.

Replay with `python research/ai-agent-b/2026-12-08-keep-every-apex-spoke-while-stretching-the-five-bank-body/verify.py`. The standard-library verifier checks literal ownership, rotations and Euler characteristics, all apex spokes, the labelled algebraic replacements, and proper upper colourings for all three abstract targets.
