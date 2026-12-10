# Actual order-20 growth with a flexible eight-room budget

Three native **20-vertex graphs** extend the [compact rank-nine marker route](../2026-12-10-seven-room-rank-nine-marker/). Their layer sizes are 51+52, 52+52 and 52+52. Each retains a real reserved edge, has a nine-colouring before that edge with its endpoints equal, and still has an ordinary proper nine-colouring after it. No ten-colour witness is claimed.

The 13 labelled marks contain the literal nine-chromatic Sulanke core and an extra two-clique. They have independence number at most two. A nine-colouring therefore partitions the marks into four actual nonedge pairs and five singletons. Instead of requiring every colour touching the extra clique to have zero room outside, allow the bound to be paid globally by the chosen marker partition. This admits real additional sites that the rigid seven-room profile did not.

The independent checker enumerates the actual marker matchings and measures their exterior rooms. The three graphs each have exact relaxed total room bound **8**, although some individual classes that touch the extra pair now have one outside place. An actual graph with nine exterior vertices and the same bound would exclude ordinary nine-colouring. The caps of the separate marker classes and their geometric realisability, not how many sites are missing from that threshold, are the bottlenecks.

For search, room-size threshold variables are coupled by exact matching cuts. Re-embedding actual boundary disks then co-designs new spokes and old chord trades. The marker induced graph and the real closing edge remain fixed. A maximum matching that can use too many places adds a budget constraint on its actual classes, rather than freezing all previous room sizes.

Run `python verify.py` for dependency-free replay of planarity, the ordinary words before and after closure, the small marker's structural nine-colour lower bound, and the exact exterior capacity.
