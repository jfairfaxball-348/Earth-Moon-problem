## Two transfers really are needed relative to this labelled split

Fix all but at most one original page assignment of the pinned 35/188 split, and allow each additional edge 4–31 and 24–33 on either page. There are 4 placements with no transfer and 752 with one transfer. Each is excluded by an Euler edge cap or by one of ten labelled Kuratowski subdivisions. The dependency-free replay suppresses degree-two vertices and checks the resulting K5 or K3,3, then checks coverage of all 756 cases.

Run `python replay-transfer-budget.py`. Together with the constructed 35/190 95+95 split, the minimum is exactly two transfers from the specified starting split. This is a statement about attachment costs relative to one split, not an unsplittability certificate.
