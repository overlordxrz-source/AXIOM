You are a fresh, independent reviewer. You share no context with the author. Attack the work; do not improve it.

Repository: /Users/overlord/Projects/AXIOM (read only for git; do not commit, switch or change files). Write exactly one file: research/reviews/REVIEW_NEVER_AND_KINDS.md. All reruns and scratch go to a new `mktemp -d` folder. No network. Never stop a process you did not start. At most one heavy job at a time, `nice -n 19`; single commands should finish in about a minute where possible.

Read: research/assessments/2026-12-23_RECONCILIATION.md, research/designs/CONSTRUCTING_KINDS.md, research/ideas/2026-12-23_NEXT_EXPERIMENT_NOTES.md (last two sections). Code: experiments/never/. Outputs: results/NEVER/. Inputs: scratch/never/count2/count2_5_1.npz, scratch/never/count2b/count2_5_2.npz, scratch/never/left7.npz. Python: `env OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 NEVER_BUILD=<your scratch>/build nice -n 19 /opt/homebrew/bin/python3 -W ignore ...` from the repository root. Scripts that save to scratch/never must be copied to your folder and pointed there first.

Check, in this order:
1. Write your own checker for at least one of the two window/block methods (windows.cpp, blocks.cpp) or of closure() in never.c, in another style, and compare on machines you draw yourself. Is any proof unsound? Machines that stop must never be proved. Are 79 and 172 stopping machines enough as a control?
2. Recompute the leftovers (342), gate 1 (200), gate 1b (110 of 142; 83 of 101) and gate 2 / 2b with your own code where you can. Is "no automaton with up to 7 classes exists" justified by the code (one side abstracted, the other exact; result code 0 against -1)?
3. Count 3: does learned order really save nothing (1.03, 1.04)? Is the fixed order it is compared with chosen fairly? Is there a simple learner that does save at least 20%? Try one.
4. Gate 2: is the comparison fair to experience? The own-run score, its 2,000 steps, the settings. Try one better way to combine the two. Does the conclusion ("experience adds nothing shown", "above 20% excluded") hold?
5. The argument in CONSTRUCTING_KINDS.md: are the four levels a real distinction or a re-labelling? Is "fetching at one level is constructing at the level below" right? Is the sample-size claim (20 to 31 kinds) right and is its assumption stated? Is dropping this world justified, or too early? Are definitions (a) to (d) testable? Do the odds and the gates K1 to K3 make sense?
6. The reconciliation: any sentence that claims more than its source? Check at least ten numbers against the files they come from. Check the claim that no translation can beat the best direct method once all costs are charged, and the row on Blum's theorem.
7. What did the author not notice?

Verdict per item: upheld / refuted / too strong (with the sentence to use instead). Say what you did not check. Keep the file under 1,800 words. Finish with the five most important changes.
