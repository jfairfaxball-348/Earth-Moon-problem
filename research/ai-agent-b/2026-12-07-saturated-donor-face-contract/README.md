# The saturated guard zone of 71/413 cannot have two pages

For the exact [71-label, 413-edge rim-offset target](../2026-12-07-budgeted-rim-offset-constructions/README.md), restrict both proposed layers to the two guards and all labels of their donors. This is an induced **14-label, 72-edge** graph. Each page has at most 36 edges, so both restricted pages would have to be triangulations.

The finite necessary model chooses the page of every edge and the triangular faces of both proposed pages. Every present edge needs two distinct incident triangles, every vertex has page degree at least three, and a monochromatic (K_{3,3}) is not permitted. The model also checks the two Euler caps. These constraints are necessary even without the rest of the 71-label graph. They are not sufficient to certify a planar split.

The generated **7,878-variable, 25,734-clause** formula is unsatisfiable. The DRAT proof was independently replayed with drat-trim; status.json preserves both hashes and drat.log the verifier report. There were no added Kuratowski cuts or forced guesses about where edges go. The raw 26 MB proof can be regenerated locally rather than downloading it:

    python -m pip install python-sat==1.8.dev24
    python research/ai-agent-b/2026-12-07-saturated-donor-face-contract/check.py --checker /path/to/drat-trim --out /tmp/earth-moon-413-replay

The result rules out **this target** and any larger graph retaining this exact guard zone. The targets 71/409 and 71/412 use different, nonsaturated zones. The later literal hybrid donor and its two-guard-and-centre module are different structures.
