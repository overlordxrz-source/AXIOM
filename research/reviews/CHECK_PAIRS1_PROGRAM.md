# Check of the counting program for PAIRS1, before use (25 December 2026) - DRAFT, work in progress
Wide family: not labelled by me ("wide count" never run).
So far (computed with my own counter, results/PAIRS1_progcheck/own.cpp, written before pairs.cpp was opened):
- dev: companions 33 = 33, same ones. All 1,013 loops of the program are in my list; mine has 21 more (1 constant, 7 one-value loops, 13 that pass 10^6 on short lists and are dropped silently by the program).
- dev labels: exact part equal for every common loop except one (value alternates 0 and a power of two). Valid pairs equal except 4 pairs on 2 loops, removed rightly by the long lists; the program's own count says 2, not 4.
- 3,944 accepted "enough" sets of dev tested on 6,504 pieces of my own, pooled short and long: none refuted.
- Text gaps: "same answers" is really "tell the same lists apart"; one-value loops, constants and loops over 10^6 on short lists are left out without a word; start values, constants, old helper value not stated.
- Limits: one grep on a named review file ran without the --exclude flags (touched only that file). I read experiments/LIFT/lift.h and gate.cpp for the meaning of the words before writing my counter.
