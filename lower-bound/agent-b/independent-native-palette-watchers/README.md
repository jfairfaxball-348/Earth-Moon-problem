# Agent B: independent native receivers that cut different colour words

The attached **33/174** biplanar control has complete 91+83 edge
layers. The 31/156 old donor contains a 17-site induced graph of
independence at most two, so it needs nine colours; the whole graph still
has an ordinary nine-word. There are two new nonadjacent receivers, each
with nine actual old contacts. Receiver 31 kills a supplied old nine-word
by seeing every hue. Receiver 32 kills a different word that already
extends over 31. These are strict deletions from the set of extendible
old words, not merely placement counts.

A separate **34/183** control (92+91) proves three successive strict
cuts over another real 31/156 donor of the same broad family. The
34-site graph still has an ordinary nine-word.

Inverting the search (first choose an actual drawable set of contacts,
then find a live word on which those contacts see all nine colours)
extends the 34-site construction to **36/201** (99+102), with five
simultaneous independent receivers. Their certificates show five
successive strict cuts. The graph still admits a proper nine-word.

For independent receivers on a fixed old rank-nine graph, a nine-word
extends exactly when every receiver misses at least one old colour class.
A finite set of receivers proves ten only if it jointly excludes **all**
old nine-words and is drawn simultaneously. No individual receiver must
kill every word. If the old donor's edge slack below its two-planar cap
is delta, at most floor(delta/3) useful independent receivers can be
added without other changes: each that kills a word needs at least nine
contacts, while a new site adds only six to the cap. New receivers with
fewer contacts never kill a word on their own and can be discarded from
this model. This control is not a lower-bound improvement.

Run `python -S replay.py` to check both complete diagrams and the
strict colour-word deletions.
