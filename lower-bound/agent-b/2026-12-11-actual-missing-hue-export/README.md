# A real missing-hue exporter on a protected reserve

The 47/224 mixed fan begins with the [literal shared-guard reserve](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/873). It has an explicit proper nine-colouring in which the two guard banks omit the same hue and the free tail uses a guard hue. An independent new proxy that observes only the guards and the two tails cannot block this word: those observations omit a hue. Also, the induced 14-vertex scaffold has room for at most three extra degree-nine proxies whose contacts all stay in the scaffold, by the hereditary two-layer Euler bound. The obstruction does not extend to ordered proxies which obtain an additional hue from outside their previous support.

The new **49/241** graph inserts two vertices in order, in actual planar layers, without changing the reserved edge `(29,30)` or any parent edge:

* Vertex 47 reads the other tail and seven real guards. In the verified targeted ordinary nine-word, these observations cover every hue except 8, forcing vertex 47 to use 8.
* Vertex 48 reads both real reserve endpoints, vertex 47, and six other old labels. In that same targeted word these observations cover all nine hues, ruling it out.

The construction also protects **every** pre-reserve equal-end colouring: the first vertex initially has degree eight, and the second has nine earlier neighbours of which the two tails agree. Ordered insertion is what supplies the missing hue in the obstructed case. Explicit proper ordinary nine-colourings of the larger graph remain, so this is a new actual obstruction to a particular native mode, not a new lower bound.

Run `python verify.py` for an independent standard-library replay of both rotations, the exact labelled additions, the forced exported hue, the ordinary-nine escape, and the proper equal-end pre-reserve certificate.
