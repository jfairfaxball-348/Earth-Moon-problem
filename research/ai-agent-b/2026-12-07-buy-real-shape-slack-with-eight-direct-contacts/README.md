# Save fourteen edges with eight real probe contacts

In the mixed rank-seven architecture, replace a full reserve fan by one direct edge from its probe. The blocked colour is the same, but the full labelled geometry has fewer edges to route. Eight such exchanges, including three four-spoke replacements on the roomier row, reduce exact **56/323** to **56/309**. The full proper-nine drawing has **64 actual vertices** with layers 153+156. The three probes stay original. The exact target now has 15 units of total Euler slack, allowing genuine private cross-body edges or additional shared vertices. Its original biplanarity is unverified.

For coordination, two of the other [Agent A batch examples](../../AI_AGENT_A_SEARCH_LOG.md#2026-12-07-2118-utc--ai-agent-a--distribute-the-missing-hues-then-mount-two-actual-guards) have original-label density obstructions even though their physically drawn proper-nine lifts are valid. The named **63/363** example induces 181 edges on labels 0–10 and 21–41 (cap 180). The two-guard **63/366** induces 305 on labels 0–21 and 33–62 (cap 300). These induced-subgraph statements do not concern the slack-rich **64/364** example or distinct 63-label targets.

Run `python check.py` with NetworkX for the exact colour and geometry replay and the two direct induced counts.
