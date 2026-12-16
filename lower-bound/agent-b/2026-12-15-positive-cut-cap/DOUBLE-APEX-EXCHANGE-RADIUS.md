# Adjacent universals: four old-edge exchanges do not suffice

This extends the fixed-body completion obstruction on the labelled 17/65 body of the 19-site double-apex control. Retain **two adjacent universal apices** and the old labels. One may now delete up to four of the 65 body edges and add arbitrary old nonedges. If the result is biplanar, it admits nine colours.

For exactly k old deletions, Euler allows at most k+2 additions: the 35 apex edges are present and the 19-site limit is 102. Moreover the body has no K7, since otherwise the two apices extend it to K9. The k=0 case is the literal two-edge cover already archived. For each k=1,2,3,4, use one Boolean variable per possible old edge. For each of the 600 listed seven-hue words, a body that rejects it must select at least one edge whose endpoints have the same hue in that word. Add those necessary clauses, the deletion and addition cardinalities, and for k>1 all clauses forbidding a K7. The four CNFs are UNSAT. Thus some seven-word extends in scope, and the two apices take two further distinct hues. The first radius does not even use the K7 condition. The theorem does not extend to other labelled bodies or to graphs with different apex neighbourhoods.

The input hashes below are checked against the independent DRAT replay (four VERIFIED outcomes, zero RAT steps in the checked cores). To regenerate the inputs and proofs: run the replay with an output directory and the flag --prove, then run drat-trim on each DIMACS input and its DRAT proof. This uses Python-SAT Glucose4; CaDiCaL's early proof stream was incomplete on some instances, and those failed streams were not used.

- 1: c814c4986afd01af9a987191f6d7ec7d3bc8295c1fd156828675b96e967905b2
- 2: f68e21ce95352b3806e79503ebc45b90bbc6078beddccda2c4b94d300b138d11
- 3: 6931a81db4c49e8d30e1c49858a2c3d777f8aa738f0e94fe1f78ce8ac1f4c7c2
- 4: 1471cfaae41116d09e4503062abc1b17671f3e8b31030aba20bcc314db1e8c2e
