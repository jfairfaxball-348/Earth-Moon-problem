# A fourth joint restriction through a tapped comparison

The independent lean receivers at 38 and 39 admit a fresh connecting
path through site 40. Its middle site taps old sites **2,3,5,9,15,17,19**.
All previous edges retain their page, yielding **41/221 [109+112]**,
with 13 units of Euler slack and a checked proper nine-word.

On the saved old word, the two ends have different forced hues. The
middle site sees all seven remaining hues, so the two comparison
edges together reject the word. Either comparison edge can be
deleted to let the middle take the hue of the disconnected end.

The obstruction is not limited to that word: the certificate forbids
the exact old colour classes for labels **0, 1, 3, 6, 7, 8**, as read
from the archived old word, with the other three old classes free
to change. The original 40-vertex graph admits this pattern, and
each of the six class prescriptions can individually be dropped to
restore a full 41-vertex colouring. A checked short DRAT proof
certifies the whole fibre exclusion without assuming any other
old equality or inequality beyond the graph edges.

This is a linked constraint on the same native board, not a
ten-colour witness.

```sh
python replay-lean-receiver-coupling.py lean-third-class-cut.json \
    lean-receiver-coupling.json /path/to/drat-trim
```
