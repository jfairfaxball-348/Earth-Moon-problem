# Compressing the native nonclique forced-gate chain

The earlier [53/221 two-reader chart](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1301)
uses two K4-join-C5 readers. This checkpoint gives real vertex
identifications and complete new rotations, not virtual edges:

| Downloadable chart | Vertices / edges | Layer edges | Actual old contact sites |
| --- | ---: | ---: | ---: |
| Both original old words retained | 51 / 221 | 113 + 108 | 21 |
| Forced-gate word retained | 47 / 215 | 111 + 104 | 17 |

The larger chart retains the original pinned word already blocked by
the first reader as well as the other pinned word blocked only jointly.
The smaller chart preserves the latter mechanism. Under that fixed
old word, every first-reader vertex except the gate must avoid the
same three hues. Hence the gate must use the only one of those hues
available to it, or seven colours would have to fit inside six.
Five real gate-to-second-reader edges then contribute to excluding
three common hues from all nine second-reader sites. The pinned word
does extend to either reader alone: the first allows the gate to take
the forced hue, and the second allows it to avoid that hue when the
other first-reader sites are omitted. The two extensions and the
joint obstruction are verified on the literal vertices.

Both completed graphs have a proper nine-colouring and preserve the
same 15/69 nine-chromatic floor. They do not change the lower bound.
The smaller contact footprint is useful for mounting other return
branches, not a measure of distance to a ten-colour witness.

Run `python -S replay.py` for the rotations, ordinary colourings,
rank floor, and the logical forced-gate argument.
