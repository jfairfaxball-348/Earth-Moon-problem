# Seven actual detector outputs share a single quiet colour

This extends the [compact shared-body copy](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/893), derived from Agent A's split-apex rank-nine body. The **14/67** graph has the same edges and transfer law as before. Its sheets have been reassigned so that detector 13 is still isolated on sheet 1, and the missing contact to body root 6 may now be drawn temporarily on sheet 0. Both drawings replay. The temporary contact is then deleted.

Seven copies share just their actual uncovered root. Their detectors form a true K7, using an outerplanar 8-edge first part and a planar 13-edge second part. The first part supports a temporary common apex at the root, so each active copy mounts along its temporary edge on that layer. On the passive layer the detector is locally isolated. The final **92/490** graph has neither the temporary contacts nor any unlabelled identifications left in its certificate.

Each of the seven input pairs that matches would force its detector to use the shared root hue. Since the detectors form a clique, at most one pair can match. The certificate includes full ordinary-nine words for every allowed state: no matching pair, or any single matching pair. This is a positive geometric capacity constraint, not an Earth–Moon witness.

Run `python3 verify.py` for the independent rank, rotations, temporary contact, and all eight phase words.
