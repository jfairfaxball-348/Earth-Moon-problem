# Two native triangle receivers with different vetoes

From 56/307, remove only edge **(29,40)** from page 1 to open a second
hexagonal face. That edge is in neither rank-nine donor. Place a second
three-receiver triangle on page 1, with its four-site return faces on
page 0. This yields **59/330 [166+164]**, with no transfer of previous
edge owners. The two literal 29/134 donors and their opposite-page
nonfacial overlap survive. The result is K8-free.

The two receiver triangles impose **incomparable** restrictions on
proper nine-colourings of the same 53-vertex board:

* One literal word extends the first triangle but leaves all three
  receivers of the second with precisely the same two colours {0,1}.
* Another word extends the second triangle but leaves all three
  receivers of the first with precisely {0,1}.

For either word, any two links of the other triangle are compatible,
but the full other triangle is not. This shows that a second drawing
region can carry a complementary veto, not just a redundant copy of
the first. The full graph has its own verified nine-word; all ten
proper five-port patterns still extend. No ten-colour witness is claimed.

    python replay-opposed-triangles.py
