# A split-apex wire with a two-site active separator

The previous split-apex inequality certificate has three internally disjoint terminal paths in its active page. There is a smaller separator in another literal drawing of the same size. Start with the verified 12/59 switch chart: its old 11-site body is K6 joined to C5, site 1 sees all but sites **0 and 2**, and **(0,2)** is an edge in page 0. Put new site 12 alongside that edge, with just the two contacts 0 and 2, both in page 0. Both old pages are unchanged. This gives a **13/61 [31+30]** split with site 12 isolated in page 1 and an exact two-site separator in page 0. NetworkX verifies the literal rotations and the separator size; the port pair is still independent.

One and only one terminal touches each body site. If the ports had the same hue in a nine-word, the whole nine-chromatic K6 joined to C5 would have to avoid that hue. The explicit nine-word proves exact nine and shows this inequality source is live.

```
python replay-degree-two-wire.py degree-two-inequality-wire.json
```

**Do not simply wire it to the compact pair gate.** If the 13/61 wire and 10/43 gate share their terminal pair plus s old wire sites, their designated common edges number at most s(s+1)/2, since each old wire site touches only one terminal. The union has at least 104−s(s+1)/2 edges on 21−s vertices, greater than the two-page Euler bound for 3≤s≤8. For s≤2, preventing the outside return into the gate requires sharing exactly both neighbours of the degree-two terminal: any one remaining neighbour reaches the other terminal in the active page. But the gate then adds the two missing contacts from site 1 to those neighbours (its terminals both see every private site). Site 1 becomes universal over the body, creating a literal K9. Thus the low-separator wire is a native reusable inequality elsewhere, not an activation of this fully contacted gate. A successful source for that gate must have a different two-site separator, not the whole contact row of a degree-two terminal.
