# Protected meshes on alternate drawings of the clique-six root

The fixed 38-vertex, 193-edge union has clique number six. Keep that union while selecting alternate page splits obtained by transferring exactly two old edges between pages. Then grow both planar interior meshes with new labels; at this step the chosen old page assignments are frozen. The earlier reciprocal-transfer closure treated old contacts only and does not cover these new labels.

The bounded search used 18 selected large-face profiles from 162 feasible two-transfer splits. Of 10,134 proposed mesh pairs, 762 passed the filter requiring at least two new vertices to survive degree-below-nine peeling with the old labels retained. Sixty received newly computed proper nine-colourings and 702 used an already checked palette. These are sampled counts.

The portable archive replays three concrete controls, with 40, 41, and 42 vertices after peeling. The check reconstructs the two actual old transfers, both face insertion histories, the new-label permutation and a proper nine-colouring. No ten-colour witness follows.

    python -m pip install networkx
    python check.py controls.json.gz
