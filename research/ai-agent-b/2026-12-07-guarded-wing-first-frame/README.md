# Start the frame where the guard is already drawn

Keep Agent A’s actual 45/241 three-sleeve drawing on its original pages. Its small guarded wing is a real nine-donor with one core edge cut; the guard already touches every old-wing vertex except 0 and 2. Instead of attaching that wing to a separately chosen frame, use it as the first Ore window.

Each subsequent seven-clique is split across the ends of a cut edge. Removing the common apex leaves an eight-chromatic frame: a seven-colouring would either colour the old graph after restoring that edge or identify the split endpoints and colour the new eight-clique. The two old missing guard spokes and one missing spoke in the last window are supplied by the three pre-seated sleeve roles, not by adding every old guard spoke directly. Each sleeve has a complete nine-donor whose vertices all see either its centre or the guard, forbidding their equality in a proper nine-colouring.

| Exact target | Checked actual drawing | What is retained |
| --- | --- | --- |
| 49/279 | 58 labels, 141+140 edges, proper nine | all 241 old edges on their original sheets |
| 56/320 | 67 labels, 163+159 edges, proper nine | all 241 old edges on their original sheets |

The exact-ten images have explicit ten-words and pass the induced Euler screen. They do **not** have a verified two-layer split. In each physical drawing, the older centres and missed wing sites still have separate representatives in places. The projection of the edges is checked, including the cases where two actual edges have the same image.

Replay with NetworkX:

```sh
python audit.py literal-wing-first-*.json
```
