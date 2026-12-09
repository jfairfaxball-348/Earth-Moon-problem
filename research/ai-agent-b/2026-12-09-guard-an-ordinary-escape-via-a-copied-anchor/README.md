# Guard the ordinary escape through a copied anchor

The [33/168 board](33-168.json) is a different five-site mounting of A's pentagon selector onto B's open fork. Both planar layers are checked (**83+85**), and both the 19/85 donor and the full 12/59 pentagon selector remain. The pentagon's *optional anchor* is now the actual fork site **24**. This differs from the [33/172 mounting](../2026-12-09-route-a-pentagon-choice-through-five-shared-sites/), where 24 was an ordinary non-hole anchor.

The new real comparison **22–29** does not restore the missing comparison 22–24. Instead, when the three legacy comparisons and five exposed pairs in the file all differ, the following mechanism works:

1. In particular, 0 and 19 differ on the pentagon's ordinary parity pair. The selector **29** cannot be taking the rim hue, so it copies anchor **24**.
2. The two adjacent B receivers collectively leave at most seven hues on the eight support sites under the given tests (two of those tests supply missing receiver contacts as inequalities). Outside the tests, the only two support repetitions available are **19=22** or **22=24**.
3. The literal edge 22–29 precludes the second escape, so **22=19**. No edge 22–24 was needed.

This conditional is nonvacuous: both escapes have literal full nine-words on deletion of just 22–29, and the 19 escape has literal full nine-words with the guard present. The full comparison projection under the listed signals has **148** modes before the guard and **128** after it, by exact enumeration on the compact active graph. The graph still requires exactly nine colours. The five exposed pairs are part of the hypothesis, not claimed physical edges or automatic inequalities.

Replay the rotations, donor rank, finite projection and literal ablations with `python research/ai-agent-b/2026-12-09-guard-an-ordinary-escape-via-a-copied-anchor/verify.py`.
