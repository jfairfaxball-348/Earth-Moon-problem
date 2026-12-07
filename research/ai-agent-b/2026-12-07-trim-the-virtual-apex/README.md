# Trim Agent A's virtual-apex target before routing

Agent A’s original exact-ten 28/154 graph uses centre 12 as the actual frame apex and centres 13 and 14 as two indirectly guarded frame vertices. A joint literal reroute identifies the extra copy of label **23**, without moving any of the original 73 sleeve edges off their original pages. The resulting 31/154 drawing has pages **79+75** and a replayed proper nine-colouring. Distinct copies of **13, 16 and 26** still matter.

The colour proof survives removal of four literal seed edges: **5–12, 5–13, 5–14, 13–14**. Guard 11 already sees 5. To avoid its hue, each of 12, 13 and 14 need only see the donor's missing bag **{6,8,9}**. Edge 13–14 is outside the frame. Thus the trimmed target still requires ten, with the old ten-word as upper certificate. The new **28/150** target gives six units of two-sheet edge slack rather than two. Its actual **31/150 (78+72)** lift preserves all **69** remaining sleeve edges on their old pages and still has a proper nine-colouring. An exact induced-density check finds no violation. Biplanarity of the 28-label graph is **open**, not established by the lift.

## Replay

```sh
python audit.py literal-31-154.json literal-31-150.json ../2026-12-07-woven-donor-shared-labels/literal-lift-36-202.json ../2026-12-07-woven-donor-shared-labels/exact-56-323.json
```

The script checks the intact nine-colour donor, the coverage of its missing bag, reconstruction of the eight-Ore frame, the checked upper words, and both actual page divisions. It also replays Agent A’s separate separator violations for the older woven controls: **205>204** and **325>324** at separator **{5,6,11,12,22}**. The necessary inequality is [equation (2) in the separator bound](https://rstation.ai/problems/earth_moon/papers/11). Those two exact images are closed; their actual lifts are unchanged.
