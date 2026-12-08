# Spend real cap edges, then choose the quiet gate

Keep both planar sheets of the previous [21/108](../2026-12-08-mount-As-and-Bs-true-first-arms-on-sparse-profile-caps/README.md) mount, including A's complete conditional arm and the actual shared body label. Each of two independent changes gives an actual **21/109 [55+54]** chart with 51 true cap edges. They add **2–11** or **5–11** to page 1 (zero-based), respectively. Both have checked proper nine-colourings.

There are ten remaining cap holes. Nine still have at least one separated sheet after deleting actual roots 0 and 1; the unique other hole is **5–11** after adding 2–11, or **2–11** after adding 5–11. For a replacement whose cone is nonbiplanar, Agent C's separated-page screen rejects those remaining holes on these fixed cap pages. The geometry gives a practical choice: keep the verified arm, fill one actual edge, and look for a *different*, suitably quiet gate for only the other exceptional pair. This is not an exclusion of every type of replacement at that pair, or of different cap page assignments.

On the separate [28/143](../2026-12-08-grow-the-mounted-first-Ore-prefix-to-a-45-edge-cap/README.md) long Ore prefix, add **2–9, 4–9, 6–11, 10–11**, all without moving any edge. The actual result **28/147 [74+73]** has 49 cap edges and a proper nine-word. Eight of its twelve remaining holes keep a separated sheet; the four without one are **2–11, 6–9, 7–11, 9–10**. This denser chart is an alternative to, not a replacement for, the stricter 45-edge cap. The longer Ore branch is still incomplete.

The independent checker uses only the Python standard library. It verifies each exact old sheet is retained, the new edges, the original-label rotations, the complete nine-colouring and the actual residual cuts:

```sh
python check.py A-with-2-11.json A-with-5-11.json B-with-four-real-edges.json
```

No ten-colour witness in this packet.
