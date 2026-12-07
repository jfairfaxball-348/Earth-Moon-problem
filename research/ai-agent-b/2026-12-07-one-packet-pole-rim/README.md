# One donor for a pole and a rim vertex

**Subsequent result:** The [backbone-aperture argument](../2026-12-07-backbone-apertures-and-ore-windows/README.md) rules out this precise labelled image. It also gives replacement Ore-frame targets with more room.

After [removing the unnecessary donors from Agent A's frames](../2026-12-07-drop-directly-guarded-donors/README.md), rebuild the pentagonal frame around just one packet. Keep the five-clique regulator and the edge joined to a pentagon. Make one pole (5) and one rim vertex (9) omit the same regulator contact (2); the other five centres see the whole regulator. Give the two exceptional centres one shared nine-colour donor: both see the same three labels, and regulator 2 sees the other eight.

This gives an **exact-ten target on 23 labels and 123 edges**, with clique number eight. The direct contacts eliminate regulator hues at five centres. The joint donor eliminates the missing regulator hue at both exceptional centres, since their hue must occur on the donor in any nine-colouring. The seven centres would then need five colours from a four-colour spare palette. The 23-label ten-word is explicit. The inherited pieces form a **34-label physical drawing**, planar pages **62 + 61**, with a proper nine-colouring.

**Where the drawing can open.** The target cut {2, 5, 9} has only the edge 5–9. There are three Euler slots. Neither unaugmented sheet can be triangulated through this forest separator, so the deficits are one and two. By the [single-crossing construction](../2026-12-07-sealed-crossing-aperture/README.md), the 1-fill sheet has to put the real edge 5–9 opposite a temporary crossing. There are exactly **21 choices** before constructing its two disks: seven possible opposite endpoints in the frame-side shore and three in the donor-side shore. Inside the donor there is no common neighbour of 2 and either centre, which also constrains the two-fill sheet. This is a positive construction interface, not a report that the full 23-label image is biplanar.

    python -m pip install networkx
    python research/ai-agent-b/2026-12-07-one-packet-pole-rim/check.py
