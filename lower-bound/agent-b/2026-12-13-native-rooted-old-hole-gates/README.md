# Actual common-root hole gates

These labelled graphs use a single old Sulanke body: a six-clique joined to a five-cycle, requiring nine colours. If a group of new probes is monochromatic and collectively touches every old site except a set of holes, its hue has to occur on a hole. Selecting adjacent holes makes that choice exclusive.

* **12/59:** one real root matches exactly one of two adjacent old holes. This is a native rooted XOR, not the separately reported abstract positive gate with three allowed masks.
* **14/60:** two equality inputs share a real probe root. If both hold, the root matches the single old hole. The actual root–hole edge is drawable on the root's inactive layer, and adding it vetoes the activation.
* **14/59:** the same trigger releases an exclusive choice of two adjacent old holes. One actual root–hole comparison edge is reserved in a checked rotation.
* **13/60:** absorbing one opposite-phase probe produces a native one-input implication with the old hole as output; the input has one genuinely separated phase.
* **13/62:** another actual one-input implication has verified input and output slots on opposite sheets. This is not permission to connect arbitrary disjoint interiors across a common pair: a second simultaneously connected tile still needs compatible faces on both sheets.

The first circuit permits exactly two match masks. The single-antecedent implication circuits have exactly 00, 01, 11 with the input bit first. Every chart still admits nine colours.

Run `python -S replay.py` to check the same labelled rotations and all projections by enumerating every proper old five-cycle colouring with the six hub colours fixed. No third-party Python package is required.
