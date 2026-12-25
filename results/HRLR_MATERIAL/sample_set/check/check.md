# Independent check of the sample set
Programs: brute.py (every case), rules.py and more.py (rules of thumb), last.py (dictionary formula, rival method), texts.py + resv.py (reserved words, overlap).
Marks: [E] exact, every case tried; [R] read through the web reader; [X] only a search excerpt; [G] my guess.

## 1 Answers [E]
problem 77: 2048 placements, one optimum up to swapping banks (B C D H), next 73. far -97: 512 states, one optimum, next -87.
near 47: one optimum (C E H), next 45. false 63: all groupings of ten arrays; seven groupings reach it (3 to 5 banks), the value is unique.
All four equal the stated answers; questions complete. Both odd-chain proofs and the block proof recomputed: every number right.

## 2 Same task, method
far as a two-bank problem has net saving 69; energy = 41 - 2 x 69 = -97. Exact renaming with a shift, factor 2 and turned sign.
The far solution's chain steps carry over: odd chains (3 of 5), one odd chain apart (3), two odd chains sharing a pair (8 against 6 + 4), placement reaches the bound.
The closing sum does NOT carry over literally: far starts from minus all strengths and counts waste twice; copied, that gives -133 + 22 = -111. The problem starts from the savings only (88) and counts waste once (77).
Not shown by the far example: finding the chains. There they are the four squares of the picture; here they must be found in a bare list (24 closed chains).
Rival exact way: fix A and D; what is left has no closed chain, so two cases (72 and 77), each one sweep along H-L-C-K-B-I-F-E-G with J hanging on E.
Hand count (my judgement, chains taken as found): odd chains about 22 pair readings, 4 minima, 1 comparison, 16 pairs to check; rival about 40 comparisons over 80 sums. Odd chains stay the shortest, not by much once finding the chains is added. For the bare number, "improve until stuck" also works sometimes (see 4).

## 3 False relative [E]
Its method on the problem: blocks AEFGJ and BCD, cut E-J (4) to win A-G (8): 88 - 4 = 84. Wrong. Words: 97 % of the problem's words also stand in it.

## 4 Copying and guessing [E]
77, -97, 47, 63: all different. Blind guess between 43 and 88: about 1 in 46. Strongest pair first: 69, also after single improvements. A, B, C ... one by one: 59.
From one bank with best single moves: 72. From a random start with best single moves: 77 in 20 % of the starts (five starts: about two in three, if one keeps the best).
Every odd chain by its own cheapest pair (sharing not seen): 75.

## 5 Dictionary
No wrong row found. Formula of row 18 right in all 1024 states (control without the factor 2 fails in 1016). Chains are not mentioned: no method.
Two helps are given, neither is the method: row 18 is the exact conversion needed for the closing sum; rows 13 and 14 put "saving missed" and "loss suffered" together as "placed badly", which is the first line of the solution. It comes from "content" in the far question.
"ONE"/"TWO" are never explained (the columns are "here"/"there"). 770 words against 316 for the example itself.

## 6 Reserved words
Eight question and solution texts: clean. Dictionary: row 15 "words" (text), row 16 "loses" (games), unsure: "zero point" (geometry), "word" (text).
Writer's notes only: "two-dimensional", "groups", "first-year". All are chance words, none is a subject.

## 7 Sources (8 pages asked for)
Rieger, cond-mat/9705010 [R]: odd number of negative bonds = frustrated, broken links pair the odd squares, planar, also called max-cut. Holds. No numbers in the part read (100,000 of 121,205 characters).
Langfeld and others, 1012.3699 [R]: sign flip, ground energy = 2 N_A - N_links. Holds (for equal strengths). No small example.
Wikipedia [R]: free number of clusters; drop negative edges, take connected pieces when a perfect grouping exists. Holds. The set's case is NOT perfect: the repair inside blocks is the writer's.
dualmem.pdf: reader cannot decode it; excerpt [X] confirms Max Cut, weights, exact and approximate methods. Saghir: refused (403). Korean paper: not readable. Patent US5966143 [R]: colouring, no cost for different banks.
Loss pairs (6 of 16) are in no source I could read.

Outside by the task's rule: only far (its task kind is in Rieger; the instance is invented). Problem: no, as posed. False: abstract task yes, posed question no. Near: invented. No exercise is taken from a source.

## 8 Level
Same structure: yes [E]. Method carries over: yes (chain steps; closing sum must be adapted). Best method carries over: yes by my hand count, not proved.

## 9 75 sets [G]
At least three agent runs a set (writer, dictionary, checker) = 225 before repairs, up to about 8 pages a check. Hardest: 75 different builds with a true far twin, a sourced task, no reserved subject, and a problem that is not solved anyway without help.

## 10 Faults
a) Unmeasured whether the solver manages the bare problem alone. Needs a no-example run without code tools before use.
b) Problem, near and far share one skeleton: one odd chain alone with cheapest link 3 in all three, two odd chains sharing a pair that wins. Vary it across sets.
c) Dictionary: four chance words, ONE/TWO unexplained. Repairs tested in repairs.py: clean afterwards.
d) Dictionary arm carries 770 extra words: length is mixed up with help.
e) Near: A, B, C one by one, and one bank plus single moves, both reach 47. Matters only if near is used as a test question.
f) Source wording: false relative's conflict repair and the loss pairs are the writer's; dualmem.pdf and Saghir unread by both of us.

Tried change for fault b, NOT recommended (variant.py): raising A-G to 13 gives two best placements, the bound 3 + 10 is not reached (C-D also lies in CKBD), and one bank plus single moves then hits the answer. Leave this problem as it is; vary the skeleton in other sets.
A-G 8 savings 88 best [(77, 'BCDH'), (73, 'BCDHI'), (72, 'EFGHIK')] strongest first 69 one bank then moves 72 share of starts reaching best 0.201
A-G 12 savings 92 best [(77, 'BCDH'), (76, 'EFGHIK'), (75, 'ABCDHJ')] strongest first 73 one bank then moves 76 share of starts reaching best 0.199
A-G 13 savings 93 best [(77, 'EFGHIK'), (77, 'BCDH'), (76, 'ABCDHJ')] strongest first 74 one bank then moves 77 share of starts reaching best 0.627
A-G 15 savings 95 best [(79, 'EFGHIK'), (78, 'ABCDHJ'), (77, 'BCDH')] strongest first 76 one bank then moves 79 share of starts reaching best 0.403
free banks with A-G 13: 89
