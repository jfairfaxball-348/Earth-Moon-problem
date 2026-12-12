# The four-mode weld rules out a single reader of degree at most eleven

This replays [Agent A's actual 22/118 re-embedding](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/caaeae4cc8dfcf7949bed06d8a61fc8f17360a3e)
of [the mixed A/B pentagon export](../2026-12-12-pentagon-reference-export/).
The four real frame vertices form a (K_4). Write them (r,s,v,w)
as in the earlier receipt, and let (A,B) be the two private
(K_4\vee C_5) bodies. The body (A) fully sees (r,s) and
sees (v) except from one hub and one rim site; (B) fully sees
(s,w) and sees (r) except from one hub and one rim site. There
are no private cross-edges. This note tests a new reader, not
one of the apparent one-edge shortcuts.

**Claim.** The only minimum subsets whose vertices see all nine
colours in *every* ordinary nine-colouring are
(T_A=A\cup\{r,s\}) and (T_B=B\cup\{s,w\}), each of size
eleven. Deleting arbitrary old edges and then adding one new vertex
of degree at most eleven cannot produce a **biplanar** graph needing
ten colours from this weld. This claim does not permit adding new
old-to-old edges or changing the graph by identification.

**Minimum sets.** Fix the four distinct frame hues. Any one site
of either body can be the unique wearer of a prescribed fifth
hue within that body: use the reserved port hue on the hub or the
rim hole, choosing the one distinct from the site to be singled
out, then make the requested rim site a singleton if needed. The
81 explicit words check this simultaneously for every pair of
omitted sites, one from each body. A nine-hue set must therefore
contain all of (A) or all of (B). Either body omits exactly
two frame hues, so at least two further sites are needed. The hue
of (s) occurs nowhere else. If the whole body is (A), no single
site other than (r) is guaranteed to provide the hue of (r);
if it is (B), the analogous label is (w). Explicit pairwise
colour witnesses check these last assertions. Each displayed
eleven-site support contains a literal (K_6\vee C_5), so attains
the bound.

**Edge trades do not save those two supports.** If the chosen
support remains intact, adding a universal reader to it contains
(K_7\vee C_5), with 61 edges on 12 vertices, exceeding the
biplanar bound of 60. If one actual support edge is deleted, first
eight-colour that support, which is possible since (K_6\vee C_5)
is edge-critical. For (T_A) assign (v) an unused ninth hue,
choose (w) distinct from (r,s,v), and extend the (B) body:
it avoids (s,w), and if (r\ne s) choose (r)'s hue at its
permitted singleton hub. If (r=s), the exclusions already
coincide. For (T_B) use (r) for the unused hue and extend (A)
with (v) as its permitted singleton. None of those extensions
introduces the ninth hue into the chosen support. Any further
old-edge deletions keep that colouring proper, so the new vertex
can use the absent hue. The independent verifier checks all 100
edge-deletion extension words.

Thus a single new reader must have degree at least twelve, or the
weld must change structurally. This points to shared-body or
multi-reader geometry, not another attempt to open a degree-nine
face. The direct lower bound stays nine.

Run `python -S proof.py` to check the two original rotations and
all 181 construction words (plus the final support distinctions).
