# A real two-edge bridge for the last one-swap escape

The [48/232 binary reserve](../2026-12-11-native-named-branch-closure/README.md) retains ordinary post-reserve root hues 5 and 8, with a proper nine-colouring in which the reserve endpoints 30 and 31 agree before the edge is inserted. For that explicit equal-end word, every two-colour subgraph containing the common hue already connects the endpoints **except** the subgraph with the spare hue. Its two endpoint components are isolated, so one extra edge between old components would simply be the reserved edge itself.

The new **48/234** chart draws both edges 30–4 and 4–31, preserves the same equal-end word, and leaves the actual reserve in place. Vertex 4 carries the spare hue in the saved word. The new path connects both endpoint components, so no single Kempe interchange on that word can separate 30 and 31. This does **not** imply that nine colours fail: each of the two old post-reserve root choices still has an explicit full ordinary nine-colouring. The next target must rule out multi-switch recolourings or use a further structural colour condition.

A separate literal exchange 30–40 → 30–37 on the previous 48/232 chart with root modes {3,6,8} leaves {3,8}. This gives two different native binary controllers without assuming their simultaneous identification is planar.

Run `python verify.py` for standard-library replay of both actual layers, the physical Kempe paths, both reserve-deletion words and all surviving normalized root choices.
