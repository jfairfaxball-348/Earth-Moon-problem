# Split a nonclique ten-colour quotient instead of starting with a clique

Start from the known [ten-critical cycle bank](../2026-12-06-cycle7-single-switches/README.md): seven banks of four vertices around a seven-cycle, with all edges inside a bank and between adjacent banks. A colour can occur in at most three banks and at most once in each, so nine colours cannot cover its 28 vertices. The archive also supplies a checked proper ten-colouring.

Build actual planar pages for a lift, distributing difficult incidences among physically distinct copies of a vertex rather than deleting them from the quotient. The lift preserves all **154** original edges exactly on identifying the split labels. Each flag asks whether the labelled pair of copies shares its colour. If all flags are true, a nine-colouring descends to the impossible nine-colouring of the quotient. The checked **33-vertex, 154-edge** lift has five split flags. It genuinely admits all the other flag assignments, so the forbidden all-equal pattern is not a sample estimate.

This gives a negative colour clause carried by a different, nonclique quotient. The next constructive use is to mate these ports to independently drawable equality obligations. The lift itself admits nine colours and is not an Earth–Moon witness.

    python -m pip install networkx
    python check.py
