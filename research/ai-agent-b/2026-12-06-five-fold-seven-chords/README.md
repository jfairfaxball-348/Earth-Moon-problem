# Up to five simultaneous folds and seven chords on four roots

This extends the [joint matching-fold and chord
method](../2026-12-06-folds-with-chords/README.md) on
four explicitly labelled starting page pairs. It allows
up to five disjoint old-vertex pairs to be made
simultaneously cofacial by adding their connecting
edges on both pages, and up to seven additional
chords in any assignment to pages. The pairs are
then contracted on both pages. The old edges keep
their original page assignments before contraction.

The standard-library replay checks all single forbidden
chords by literal subdivisions of K₅ or K₃,₃. It then
checks every recorded combined obstruction and proper
nine-colouring, and exhausts all remaining matching
and chord choices. Each of the four named scopes is
nine-colourable whenever the construction is actually
biplanar. The archive contains 35 allowed pair options,
613 single geometric denials, 1,037 joint denials,
210 proper nine-colourings and 58,400 replay nodes.

Run `python3 verify.py proof-*.json.gz`. Two further
dense scopes with 40 admissible pairs each were not
closed in the available solver budget and are not part
of this claim.
