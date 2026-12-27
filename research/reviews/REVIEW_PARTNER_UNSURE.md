# Review of PARTNER_UNSURE and of point 3 in REVIEW_ASTRA_ROADMAP (independent reviewer, 27 December 2026)
Reviewed: `research/foundations/H1/PARTNER_UNSURE.md` (sha1 3489a93b), `experiments/astra_27dec/partner.py` (6b191ac8), logs `results/ASTRA_ROADMAP/partner2,3,4.txt`; and point 3 under "What has to be added" in `research/reviews/REVIEW_ASTRA_ROADMAP.md`. Own scripts and outputs: `results/PARTNER_review/`. Nothing was looked up outside this machine.

## Verdicts
- **Subject 1: established with caveats.** The table (2r + 2, 3r + 2, 4r + 1, 4r + 2) and its proof hold. Four things around it do not hold as written: the sentence about half partners, the "exact price" of a hint, a missing assumption about the distributions, and the origin of the r = 4 log.
- **Subject 2: established with caveats.** The quick/hard border and both reductions are right, the promise included. The wording leaves out three conditions, and the bold last sentence says more than was shown.

## Subject 1, the proof
|step|verdict|evidence|
|---|---|---|
|1. What a side fixes|PASS|By hand. With two readings missing, sum and offset stay independent (this uses that the weights j differ). The sum of the two sides is right because their free parts are separate. The note does not say why 2r readings fail for one problem; I checked all four pairs of half sides, none fixes x.|
|2. What is needed; adaptive choice does not help|PARTIAL|The argument is right: there are finitely many reading sequences, so one has positive probability, and the policy does the same on the same transcript elsewhere. But "the same readings occur in both worlds with positive probability" silently needs **the same law for each problem in every world, with positive density where the partner world lives**. "Some continuous distribution" is not enough, see A.|
|3. Partner or none, at least 3r + 2|PASS|All cases covered. Two half sides that fix a always give exactly the span of a and x1 + b.|
|4. With half partners, at least 4r + 1|PASS, one slip|The cases for D are complete. "Have dimension 2" should be "at most 2": with y1 and z1 missing both sides fix the same combination x + a + b. Harmless, because D is then empty.|
|5. Upper bounds|PASS|Simulation below.|
|"Right with probability 1"|PASS|The bound holds for every run of positive probability where the partner is true, so also for the average there. It is a cost **in the partner world**. The worst case over all worlds is 4r + 2 throughout when strangers are possible.|
|Limits: excluding coincidences needs 4r + 2 always|PASS|Every partner transcript also fits a stranger. This needs strangers to be allowed.|
|No loss where there is no partner|PASS|Simulation; also 4r + 2 is the minimum in a stranger or half partner world as soon as strangers are possible (r = 2, 3, all sets).|
|Finishing one problem first is as good|PASS, stronger than claimed|Same minimum for **all seven** non-empty choices of false partners (r = 2, 3), and every cheapest plan finishes one problem by itself.|
|(2) "a false partner that shares half ... one reading is left"|**FAIL as worded**|True only if *either* half may be the shared one. If it is known which half a false partner can share, the minimum is 3r + 2 with strangers possible (8, 11, 14 for r = 2, 3, 4) and 3r + 1 without. The table row is right under the note's definition of the worlds.|
|Worth t of a hint|**PARTIAL**|"Only if t is below r" (or 2r - 1) is right as a necessary condition. "The exact price" is wrong, see B.|
|Status line, logs|PARTIAL|r = 2, 3: rerun gives the same lines. r = 4: the filed log has lines for 17 and 18 readings and no closing line; the filed program tries only 10, 13, 14 for r = 4 and always prints a closing line. So another version made it. Size 16, needed for 4r + 1, is not shown as tried. My run closes the gap.|

**A. Why the law matters.** Let strangers' offsets come from another continuous range than partners' offsets. The joint plan then sees a stranger from B2 and its own z's at no extra cost: 0 wrong in 3,000 games per world, 2r + 2 readings with a partner, 4r + 2 with a stranger (r = 2, 3). So 3r + 2 is not a lower bound for "some continuous distribution".

**B. The hint.** It is paid for before one knows whether there is a partner, so it is also paid for strangers. With a share p of partners among the pairs, a yes/no hint bought first pays on average exactly if **t < p·r** (strangers possible) or **t < p·(2r - 1)** (half partners possible too). Example r = 3, p = 1/2, t = 2: 13.0 with the hint, 12.5 without, although t < r. Two further options are not covered: a hint that also names the shared half (a certain half partner costs 3r + 1, r + 1 less than alone), and a hint bought later, after the two a agree.

## Subject 1, recomputed
Own code (`minima.py`, exact ranks modulo 2^31 - 1, written from the text), all sets of readings of every size for r = 2, 3; for r = 4 the sizes 13, 14, 16, 17, 18.
|allowed besides the partner|r = 2|r = 3|r = 4|cheapest plans|all finish one problem?|
|---|---|---|---|---|---|
|nothing|6|8|not tried by me on all sets|2|no (finishing one: 7, 10, 13)|
|none|8|11|14|16, 24, 32|yes|
|only a (or only b)|7|10|13|8, 12, 16|yes|
|only a, none|8|11|14|8, 12, 16|yes|
|only a, only b, none|9|13|17|32, 108, 256|yes|
|(each alone)|10|14|-|16, 36|yes|

Minima and plan counts equal the filed logs wherever both exist. `larger_r.py` builds plans from the sides of step 1, r = 2 to 7: same formulas, 8r and 4r³ cheapest plans, every one finishing one problem. By hand this also follows for every r: in a plan of 3r + 2 or 4r + 1 readings where neither problem is finished, U1 and U2 span too little to hold both targets.

**Simulation** (`simulate.py`, exact whole numbers up to 10^12, r = 2, 3, 5, 3,000 games per world and policy; the policy sees only what it pays for):
|policy|partner|only a|only b|none|
|---|---|---|---|---|
|partner or none|0 wrong, 3r + 2|all wrong (not allowed there)|0 wrong, 4r + 2|0 wrong, 4r + 2|
|half partners too|0 wrong, 4r + 1|0 wrong, 4r + 2|0 wrong, 4r + 2|0 wrong, 4r + 2|
|joint plan, told partner|0 wrong, 2r + 2|all wrong|all wrong|all wrong|

The wrong cells are the negative controls. With numbers from 0 to 9 coincidences appear: 261 and 176 wrong of 3,000 among strangers (r = 3).

## Subject 2, statement by statement
|statement|verdict|evidence|
|---|---|---|
|Both questions are quick for the four classes|PASS, wording PARTIAL|Two or four solvability questions with fixed values; known answers are kept by all four operations. But **one and the same operation must keep all kinds**. "Not all three yes" is kept by *smaller*, "not all three no" by *larger*, nothing keeps both, and together they are hard.|
|Otherwise such kinds express every condition (Schaefer)|PASS, from memory|Agrees with my memory of the theorem, not looked up. Supporting check: of 255 kinds with three places 54 are kept by none of the four, and none of these keeps any non-trivial operation of three arguments. Expressing needs **helper questions** and known answers; the text does not mention the helpers.|
|"Does q already follow?" is coNP-complete|PASS|q = no always leaves a setting, so q follows exactly if the hard puzzle has no solution. Two settings are the counter-evidence.|
|"Do p and q show all four pairs?" is NP-complete|PASS|With p free, exactly if q can be both. Four settings are the evidence.|
|At least one setting is promised|PASS|Built with her rule alone on 600 random puzzles (323 solvable, 277 not): a setting existed in all 600; q could be yes, and p and q showed four pairs, in exactly the 323.|
|Her rule is kept by none of the four|PASS|{001, 010, 011, 100}, checked.|
|"The build of the rule decides what seeing costs"|PARTIAL|Only the border between quick and hard, in the worst case, for growing puzzles, if P is not NP. It says nothing about puzzles of five or six questions.|
|"The crossing in the puzzle decides what asking costs"|**FAIL as a general sentence**|For four equally likely settings crossing decides only whether a fixed list costs 2 or 3. Where no pair crosses, free choice still costs 2 or 2.25. With six settings, {0000, 0001, 0010, 0100, 0111, 1111} and {0000, 0001, 0010, 0101, 0110, 1111} have the same crossing pairs and the same yes counts, but need lists of 4 and 3. With eight settings free choice differs too (26 against 24 questions in total).|

## Sentences that say more than was shown
1. PARTNER_UNSURE, "In words" (2): "If a false partner that shares *half* of the build is possible, one reading is left". Add: "and either half may be the shared one; if it is known which half, 3r + 2".
2. PARTNER_UNSURE: "That is the exact price an HRLR finder has to beat in this family." Replace by: "On average a yes/no hint bought first must cost less than p·r, or p·(2r - 1) with half partners, where p is the share of true partners."
3. PARTNER_UNSURE, "World": "drawn from some continuous distribution". Add: "the same for each problem in every world, with positive density".
4. PARTNER_UNSURE, step 4: "have dimension 2" becomes "at most 2".
5. PARTNER_UNSURE, status line: say that the r = 4 log was not made by the filed version of the program, and point to `results/PARTNER_review/minima4.txt`.
6. Point 3: "if the kinds are all kept by ..." becomes "if one of these four operations keeps all kinds"; mention helper questions; add "if P is not NP".
7. Point 3, bold sentence: limit the first half to the worst case for growing puzzles, and the second to "for four equally likely settings, whether a fixed list is as good".
8. Outside my task, but seen: point 4 says "Her first task is done for the shared-recovery family". Astra asked for the smallest **worst-case** cost, and to start with two possible partners. The note gives the cost where the partner is true and has no case with two candidate partners. "For less than r readings" there has the same fault as item 2.

## Not done
No search whether the result is known. Schaefer's theorem not looked up. No noise. No pool with several candidate partners.

**For a layperson:** if you are not told whether two puzzles share hidden parts, making sure of it uses up at least half of what sharing would have saved, and nearly all of it if look-alikes that share either half are possible.
