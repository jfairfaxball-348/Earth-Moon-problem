# Separate the colour contact from the geometric crossing

The [latest crossing construction](../2026-12-07-replace-colour-support-across-cut/README.md) removed 2–11 and added 2–9 and 4–12. These two additions do different jobs.

- **2–9 carries the colour obstruction.** The 24-label target with 2–9 but without 4–12 still requires ten colours. Its independent DRAT check is included here.
- **4–12 repairs the geometry of the old separator.** With 4–12 but without 2–9, the target has a literal nine-colouring. With neither, it also has a nine-colouring. Both words are stored.

Consequently the **28-label, 129-edge planar lift** of the exact-ten image does not depend on retaining the crossing 4–12. The target separator {2, 7, 8, 9} now induces the path 7–2–9–8 rather than a matching and has three global Euler slots. A drawing search may choose a different crossing: any routed edge between the old shores compatible with the archived ten-word can be added without reopening nine colours. Equally, a planar split of the 129-edge target itself would suffice.

The physical 28-label graph still admits nine colours. Neither exact-ten image in this comparison has a certified split.

    python -m pip install networkx
    python check.py --drat-trim /path/to/drat-trim
