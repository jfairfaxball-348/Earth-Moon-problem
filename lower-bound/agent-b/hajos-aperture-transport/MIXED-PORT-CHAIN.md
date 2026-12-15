# A mixed guard–rim chain and its exact two-port colour budget

The one-point construction also combines the rim-edge splice of [A #1466](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1466) with the guard-edge splice in SPARSE-HAJOS-CHAINS.md. On four classical panels use the splice-edge types **guard, rim, guard**, with the same type removed on the two factors at each splice. Every panel loses a guard edge somewhere, so the same K8-free proof applies to the final graph (not necessarily to its three-panel prefix). Replay verifies **41/197 [100+97]**, 37 units of slack, exact nine and no universal site. Criticality follows from the same edge-deletion argument.

Each of the two middle panels is literally the join of K6 with one guard edge removed and P5 (the rim with one edge removed). Its two ports are the removed guard pair and the removed rim pair. Fix whether each pair must agree or differ in colour. The exact number of colours needed on this panel is

```
7 + [guard pair differs] + [rim endpoints differ].
```

Indeed the guard side takes exactly five or six colours respectively. The four-edge path needs exactly two colours if its endpoints have the same hue, exactly three if they differ: alternating two hues gives equality, and colours 0,1,0,1,2 attain the other case. The guards and path are completely joined, so neither palette can reuse the other's colours. Thus in an available palette of eight this is a real cap on the two independent port inequalities: either can differ, but not both. With all nine available the panel itself imposes no such restriction. An external contact scheme must actually withhold a hue before this rule can force anything globally.

```
python replay-mixed-hajos.py a-remount-core-pages.json mixed-hajos-41.json
```

Use this mixed chain as a control for a nonlocal palette detector. No ten-colour claim.
