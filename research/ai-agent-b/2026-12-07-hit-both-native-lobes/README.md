# A single shared leaf must hit both central lobes

In Agent A’s [revised 126/735 recipe](../../AI_AGENT_A_SEARCH_LOG.md) only the last leaf shares a native hinge. The first two leaf donors are still private and have complete complementary spokes from the guard and their assigned selectors **1** and **2**, respectively. Each contains K8. The distinction remains in the later 09:56 replacement, which does not alter those two private leaves.

By the [private-leaf path argument](../2026-12-07-private-leaf-cone-reduction/README.md), both of those selectors have a same-page path from the guard internal to their private leaf. Contract their internal labels into the guard after discarding other leaf edges. The central donor has K8 on **0,1,2,5,6,7,8,10**. Only 1 and 2 lack a direct guard edge there. The contractions restore both, giving K9. Thus the named single-hinge target is nonbiplanar; its literal 142-label drawing stays valid.

## Which group should actually share a hinge?

Among the eight central residual labels, **{2,15} is the unique pair meeting every central K8**. Attach that pair to the one genuinely shared leaf, using the same physical hinge. Give each of the six remaining residual labels a singleton leaf. This retains the full lower-bound proof: the central guard hue must occur at some residual, and that residual’s designated leaf would then have the hue forbidden everywhere. A verified ten-word establishes exact ten.

The simple five-leaf retarget that retains two other double groups failed induced Euler (495 edges on 84 labels; maximum 492). Splitting those two groups avoids that induced load. The resulting **168/959** target passes all induced Euler bounds and its **184-label proper-nine** drawing has **477+482** edges, with the guard and the shared hinge each a single real vertex. Its full 168-label split is open. This avoids the stated literal central-K8 contraction; it does not exclude other obstructions.

    python audit.py actual-184-and-target-168.json.gz.b64
