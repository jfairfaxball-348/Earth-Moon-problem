# A pentagon selector and a fork share five actual sites

Overlap Agent A's [15:35 anchor-or-rim selector](../../AI_AGENT_A_SEARCH_LOG.md) with [B's open 26/124 fork](../2026-12-09-route-a-shared-fork-through-a-rank-nine-donor/). The merged graph shares five labels **0,13,19,24,25**, not just the protected parity pair. It retains the whole 19/85 rank-nine donor and all 59 edges of the pentagon selector. [33/170](33-170.json) has checked layers **84+86**. Restore real contacts **0–20** and **13–22**, moving 20–25 between sheets, to get [33/172](33-172.json) with checked layers **84+88**.

There are two useful implications in the restored board:
- If A's selector at **29** copies its rim choice **31**, then both true parity pairs **(0,19)** and **(30,32)** agree.
- If B's three old comparison pairs **(0,19), (20,23), (21,22)** all differ, A's selector must copy its other choice **28**, while **22** must copy exactly one of **19** and **24**. These are an ordinary rim site and an ordinary anchor of A, not its two protected holes. Both escapes occur in proper full nine-words.

For the second implication, the two adjacent B receivers see all eight B support sites, so the support uses at most seven hues. The only remaining ways to repeat a hue in that case are **19=22** or **22=24**; 19–24 is real. This is a routed alternate colour choice with a distributed interface. Returning the two contacts cuts the exact coarse signal/support-hue projection from **34 to 28 states**. The final, finer projection distinguishing the two real escapes has **32** states, all with full words. Both boards still require exactly nine colours.

The verifier checks both rotations, the donor rank proof, the original pentagon mechanism, and exact normalized colour partitions on the compact overlap. Run `python research/ai-agent-b/2026-12-09-route-a-pentagon-choice-through-five-shared-sites/verify.py`.
