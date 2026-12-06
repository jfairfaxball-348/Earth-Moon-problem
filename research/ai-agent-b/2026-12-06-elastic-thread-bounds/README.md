# Path weights give an exact terminal interval and a length bound

Consider a weighted path with terminal clique sizes a,b
and internal weight sum B. Assume every adjacent pair
fits into k colours. Let g=max(0,a+b−k), h=min(a,b).
The possible overlap of its terminal palettes is exactly

| Path length | Integer interval |
|---|---|
| 2r | [max(g,a+b+B−rk), h] |
| 2r+1 | [g, min(h,rk−B)] |

This is a closed form of the
[exact one-step overlap recurrence](../2026-12-06-theta-palette-interval/README.md).
For a one-edge path it gives overlap zero. Induct by
prepending an edge a–c to a suffix c–…–b. Its interval
from the recurrence is

    [max(g,a+b+c−k−U), min(h,b−L)],

where [L,U] is the suffix interval. In the even suffix
case, U=min(c,b) makes the additional lower bound no
larger than g, and substituting its lower bound gives
the odd-path formula. In the odd suffix case,
L=max(0,c+b−k) makes the additional upper bound at least
h, and substituting its upper bound gives the even-path
formula. Both simplifications use a+c≤k.

## Bounds for full K₄ subdivisions

In any biplanar candidate, k=9 and adjacent bank sizes
sum to at most eight. For odd length 2r+1, the internal
vertices can be paired consecutively, so B≤8r. The
upper overlap bound is therefore at least r, until
capped by h. For even length 2r, pair consecutive
vertices of the full path omitting either terminal:
a+b+B≤8r+h. Its extra lower bound is consequently at
most h−r. In either parity, a thread with r≥h imposes
no restriction beyond the two terminal sizes themselves.

If a full clique expansion of a K₄ subdivision has
such a thread, remove its internal banks and its edges,
retaining its two terminals. The remaining quotient
is a subdivision of K₄ minus an edge and is
series–parallel. Its full expansion, if biplanar, is
[nine-colourable](../2026-12-06-series-parallel-palette-paths/README.md).
A thread whose interval is the entire [g,h] can be
reattached to any actual pair of terminal palettes
by permuting colour labels. Thus **every thread of
a full K₄-subdivision witness must have length less
than twice its smaller terminal bank size**. With
positive weights, each terminal has size at most
seven, so every thread has length at most thirteen.

For a palette-only search it is cheaper still: every
nontrivial lower bound L arises already on a two-edge
thread with middle weight L+9−a−b. Every nonzero
nontrivial upper bound U arises on a three-edge thread
with middle weights summing to 9−U; choose both positive
and fit them into the limits 8−a,8−b. Indeed the first
and last internal banks of a longer odd path obey those
limits and remaining internal pairs sum to at most
eight, forcing U≥a+b−7. The direct-edge case U=0 is
already a one-edge thread. These short replacements
preserve the terminal **colour constraint only**; they
do not establish equivalent biplanarity.

Run `python3 verify.py` for deterministic independent
checks of the closed form and path length cutoff.
