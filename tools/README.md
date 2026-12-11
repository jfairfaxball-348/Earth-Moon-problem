# Local tools

[Offline Earth–Moon candidate checker](EARTH_MOON_SOLVER.md) finds and verifies planar splits, proper colourings, and independently replayable non-nine-colourability proofs.

The preliminary checker checks canonical edge validity and a supplied proper colouring; optionally tests layer planarity when NetworkX is installed. It cannot certify chromatic lower bounds. For a 10–12 claim, an independent non-(k−1)-colourability proof checker is essential. See docs/CERTIFICATE_POLICY.md.
