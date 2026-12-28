# Prompt for the solver-building session

*Written 28 December 2026 at the owner's request. It goes with the [brief](SOLVER_REBUILD.md). Paste the block below into a new session on the laptop.*

```text
Build a solver that can find a biplanar graph needing ten colours, in this repository. Spend nearly all your effort on designing, building and testing it, not on running it. My last solvers ran for days although they could not reliably find the answers we already know one colour down. This time, prove it on problems with known answers first.

Think long and hard. There is no deadline, and it is fine to take several sessions. Nobody knows whether such a graph exists: the bounds are 9 to 12, and a search that finds nothing is not evidence that there is none.

WHERE YOU ARE
- My Windows laptop, repository C:\Earth-Moon-problem. Work on a new branch made from the local branch solver-rebuild, in your own git worktree under artifacts\tmp. If the app has already given you a worktree, switch it to that new branch.
- Do not touch my main checkout, the worktree artifacts\tmp\moulding-worktree or the finished run in artifacts\tmp\moulding\c9.
- Other sessions work on the upper bound. Leave upper-bound\ alone, but use its findings if they help.

READ FIRST
1. lower-bound/SOLVER_REBUILD.md - the main one: what each earlier solver could do, why they stalled, a promising signal that no search has used yet, eight tests, untested ideas, laptop facts.
2. validation/lower-bound/discovery/2026-12-28-moulding-campaign/README.md - the evidence, 994 known test graphs and the test scripts.
3. validation/lower-bound/flip-annealing/README.md - the best engine so far.
4. lower-bound/PROOF_MAP.md - what an answer must look like.
Then read the newest commits on main, and check arXiv, rStation and the web for anything newer than 28 December 2026.

WHAT "WORKS" MEANS
The solver works when it passes the eight tests in SOLVER_REBUILD.md. The main one is one colour down, where answers are known: from random starts, with no known answer as input, it must find hard nine-colour graphs that have no point joined to all the others. No solver here has ever done that. Fix the pass marks in writing before you run the tests, and keep some graphs and seeds aside for the final marking.

STAGE 1 - THINK
- Work out for yourself why each earlier solver stalled. Check the brief against the data; do not take it on trust.
- Write down at least three designs that really differ. For each one: how it moves, what it scores, why that score should lead to hard answers and not to easy ones, how fast it can be, and what would sink it.
- Argue against each design as hard as you can. You may use a subagent as an independent critic.
- Find the riskiest assumption in each design and test it cheaply, in minutes, on the saved maps or at seven or eight colours.
- Choose one and keep a second in reserve. Tell me which and why, in plain language, then carry on without waiting for me.

STAGE 2 - BUILD
- Put the old engines and the new one behind one test script, so that every comparison uses the same tests, the same time and the same seeds.
- Get a small, correct version first: counts checked against brute force, finds checked by separate code. Make it fast only once its score is shown to lead the right way.
- At every step, look at the best states themselves and ask whether they could really become an answer. Three searches so far chased states that never could.
- If a test fails twice for the same reason, go back to Stage 1 with what you learnt. Do not just tune settings or run it longer.
- Keep the solver, its tests and its notes together in a new folder, solver/. DESIGN_LOG.md there records what you tried, what you expected, what happened and what you decided, failures included.

STAGE 3 - LET AN AGENT STEP IN
After a set time I want an agent (you, a new Claude session or Codex) to be able to step in, improve the solver and carry on without losing progress.
- Shifts: the solver works in shifts of a length I can set, 6 hours to begin with. At the end of a shift it saves everything, writes a one-page report in plain language and waits 30 minutes for an agent. If nobody comes, it carries on with the same version. If its own progress measure stalls, it ends the shift early and says so.
- solver/STEP_IN.md tells an agent what to do from the files alone, with no chat history: read the report, check that the run is healthy, claim a lock so that two agents cannot clash, choose one weakness, change a copy on its own branch, test it against the current version on the same tests for the same time, and switch only if it wins. Link it from AGENTS.md, so that Codex finds it too. Put a one-line prompt at the top that I can paste into Claude or Codex.
- Nothing is lost: the archive is plain text, is only ever added to, and can be read by every version of the solver. Each entry records its parent and the version that made it. A new version re-scores a copy. Take a snapshot before every switch, commit a compressed copy, and make going back a single command.
- solver/DECISIONS.md lists every attempted improvement with its result, so that nobody repeats a failed idea.
- Prepare a scheduled task that starts an agent at the end of each shift, but do not switch it on. I will decide.
- Rehearse all of it: a 10-minute shift, a small real improvement, a switch, a crash in the middle of saving, and a step back. Show that nothing was lost. Then let a fresh subagent do one step-in from the files alone, and fix whatever confused it.

STAGE 4 - COME BACK TO ME
Show me one short table: each test, its pass mark, the new result and the old solvers' result. Say plainly what passed and what did not. If the main test did not pass, do not start a long run: tell me what you learnt and what you would try next. If everything passed, propose the first long run and wait for my yes.

LIMITS
- Until I say yes, no single search for a ten-colour graph runs longer than 30 minutes. Test runs one colour down may take as long as the tests need.
- Keep solver/STATUS.md up to date, so that a new session can carry on from it at any time.
- Commit to your branch as often as you like. Ask me before you push, open a pull request, install anything, change power settings or switch on a scheduled task.
- If the laptop becomes hard to use, use fewer workers.
- If anything ever reports a ten-colour graph: delete nothing, do not restart, and copy the result somewhere safe. Check the two planar layers, the edge list and the claim that nine colours are not enough, with separate code and a different SAT solver. Then tell me. Do not call it a discovery before that.
- Keep apart what is proved, what is measured and what is a guess.
- Write to me in plain language; I am not a graph theorist. Send a short note when something important changes, not a running commentary.
- I want this done on Opus 5.6. If the session switches to another model partway, tell me at once.
```
