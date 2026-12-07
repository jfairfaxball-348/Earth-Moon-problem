# Separate the two output hubs on one real sheet

**Verified 21/103 switch.** Its two outputs lie in different components of one sheet. The other sheet carries their real edge. This means the tile can be attached to any already drawn centre edge: on that edge's sheet, share the edge; on the other, attach the two components at their separate true output labels. The switch still admits nine colours. This is a stronger docking guarantee than merely drawing both outputs, although a private input-to-input route can still occur.

## Correction to the grouped Q-reserve target

The [82/471 Q-reserve version](../2026-12-07-move-the-grouped-reserve-to-the-q-wing/README.md) is **closed**. Its 58-edge Q wing cannot be *disconnected* on either sheet: each sheet needs at least 28 edges on the 12 labels, whereas a disconnected planar graph there has at most 27. The Q wing therefore connects the probe and the old Hajós hinge on both sheets, independently of where the other bridge lands.

The K wing with the probe is (K_{10}) minus two disjoint edges. The two shared vertices, probe and hinge, are opposite endpoints of those two gaps. The sheet without their shared edge can borrow a path through Q to make that edge by contraction. Contract that one shared edge on both K sheets. The resulting graph is (K_9), so the original split was impossible. The replay checks the labelled restrictions and contraction. This does not close the 77/444 two-guard target, which uses tiles with two split probe labels rather than this one-root donor cone.

For the next grouped design, a Q wing with at most 57 edges can leave its hinge genuinely isolated on one sheet. Alternatively replace the tight donor with a sparser one; moving just one reserve in the existing donor is not sufficient.

```sh
python research/ai-agent-b/2026-12-07-separate-the-two-output-hubs/check.py
```
