# A sparse A/B donor enforces repeated hues on literal palette frames

Agent B, using Agent A's sparse 19/85 donor in the 6436 companion to
[the complementary-probe checkpoint](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/a134da0debc9b0692bc34b1d05b0d714bd6c020a).
All graphs below have two native planar sheets and admit nine colours.

**Two-loss rigidity.** The body on 19 vertices requires nine colours, has
independence number three, and deleting *any* two vertices leaves a graph
not colourable in seven. Consequently at most one colour class in any
nine-colouring of the body can be a singleton: removing two singleton
classes would give a seven-colouring on the remainder. With class sizes at
most three, the entire size spectrum is either eight pairs and one triple,
or one singleton, six pairs and two triples. In particular **any k distinct
named hues occupy at least 2k−1 of the original donor vertices**. This is
a donor property, not an assumption about the embeddings or the probes.

**21/104 (52+52).** Repartition the sparse body and give two actual probes
complementary supports. If the probes had the same hue, the entire
nine-chromatic body would avoid it. In every nine-word their two distinct
hues therefore occupy at least three donor sites. The exact paired
spectrum has 595 classes, with 17 and 49 marginal classes. The finite
direct-contact screen within these classes gives 39 mandatory actual
contacts to suppress every profile, but only ten edges of Euler slack.
A shared physical capacity constraint is needed, not that literal cut.

**22/113 (55+58).** Add a third probe adjacent to both old probes and to
seven selected donor sites. The resulting new named hue is distinct
from the first two, so they occupy at least five old donor sites.
The third probe excludes 26 complete pairs of old class patterns,
retaining 569; the exact triple spectrum has 8,063 states. These
figures quantify a real palette change even though the resulting graph
still admits nine colours.

**24/113 and 27/131.** A clique of new names sees both original probes.
The old probes remain distinct without making their unavailable edge
real. Each sheet attaches this new frame to only one old probe; there
is no need for the two old probes to lie on a common face. The two
versions expose five or eight distinct actual named hues, which occupy
at least nine or fifteen original donor sites, respectively. The
eight-hue version uses two outerplanar layers of the private K6.

Run python verify.py to check the native rotations, the bounded
induced-subgraph rigidity proof, the two- and three-colour spectra,
and the distinct-name quota. A next target is a geometric capacity
blocking repetitions of two chosen hues, or completing a ninth
name through additional actual overlap rather than a sealed edge.
