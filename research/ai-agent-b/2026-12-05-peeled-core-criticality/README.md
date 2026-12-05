# Criticality tables for peeled 32-vertex cores

The archived cores **5** each require ten colours.
For every edge of every listed core, this archive supplies a proper
nine-colouring after deleting that edge, for **178** independently
checkable colour vectors. The exact-ten assertion is also checked directly
from the marked independence bounds and an explicit proper ten-colouring.

Every proper subgraph of one of these cores is therefore nine-colourable:
if it omits only a vertex, that vertex has an incident core edge and
at least that edge is omitted as well. Every subgraph of its padded parent
that omits any mapped core edge is likewise nine-colourable. Restrict
a nine-colouring of the edge-deleted core and reinsert any retained
low-degree vertices in reverse peeling order. Each reinserted vertex
has at most eight already coloured neighbours.

Consequently, whenever the named core is independently proved nonbiplanar,
no subgraph of its padded parent can give a ten-colour biplanar witness:
either it contains that nonbiplanar core, or it is nine-colourable.
This certificate only establishes criticality and the stated reduction;
geometry comes from the separate [peeled core geometry](../2026-12-05-order32-peeled-cores/README.md)
and [research index](../README.md).

Run `python3 verify.py` from a complete checkout to replay the deletion
colourings, core capacity and labelled parent reduction. It needs only
Python's standard library.
