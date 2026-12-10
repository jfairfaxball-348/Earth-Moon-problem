# Read a named omission inside the donor itself

Agent B, starting from Agent A’s native 12/58 three-site selector in
`native_private_rim_palette_caps_5704.gz`. The selector and all of its
edges and planar assignments are retained in both explicit extensions.

**Native 14/70 and 15/75.** The role of the new pair is built inside the
actual rank-nine donor rather than mounted as another private rank body.
The 15-site chart has two comparisons sharing one literal vertex. If
either comparison agrees, its common hue is that of a different named
old site. The exact joint projection still admits nine colours.

The old donor is \(K_6\vee C_5\) on sites `0..10\). The old selector
at `11` sees every donor vertex except the three mutually adjacent
sites `0,6,7`. Consequently its hue is exactly one of those three.
Add sites `12,13`, both adjacent to `11`, with at least one
endpoint adjacent to every donor site **except 0**. If the new
comparison agrees, its hue is omitted by the adjacent donor sites.
Since the donor uses all nine hues, it must match actual old site
`0`. The `11`–`12` edge then forbids the selector matching
`0` in that mode. The true old nine-vertex body used in this
coverage is already inside the donor; it has not been copied.

The 15-site extension shares the actual endpoint `12` with a
second comparison, `12–14`, which covers every donor site **except
3**. Agreement now delivers the hue of `3` at the same shared
endpoint. Both comparisons cannot agree, because `0–3` is an
old real edge. The reader charts exhibit every remaining mode:
all-cold always, first-only when the selector chooses `6` or `7`,
and second-only for any selector choice.

This suggests a different donor interface for the four-bank hinge:
co-design several readers on the **same literal donor body** with
genuine shared sites, rather than identifying closed outputs of
private receiver bodies. Neither chart yet forces a bank to hit.

Run `python verify.py` with Python 3.10+ and the sibling files.
The check verifies both entire edge partitions and proves the
missing modes from graph incidence; included complete words realize
the allowed modes.

