# Review of SHELF2 (with SHELF1's shelf), 27 December 2026
*Independent reviewer; packet: [PACKET_SHELF2](PACKET_SHELF2.md). Text judged as it stood on disk at 07:45, with the coordinator's corrections. Verdict and list of sentences at the end.*

## Rows
**Row 1: PASS.** `shelf2.py fake` prints `40 calls; same questions in every arm: True | clean: True` and five made-up solvers: MET/MET; FOUND AND SOLVED, NOT REFUSED/SAVES WORK, BUT DEAR OR MISLEADING; NOT MET/NOT MET (twice); MET/NOT MET (quality/price). As described in SHELF2.
**Row 2: PASS.** `shelf1.py finder` reproduces `results/SHELF2/finder.txt` byte for byte. Last line: `step 29: SEES THE BUILD | among five, against words +0.031 [-0.032, +0.094] -> not needed`.
**Row 3: PASS.** `read low` and `read loop` reproduce both logs byte for byte. Last lines: `written tokens a question 3678 | right in all 27 of 48 | at most 1 of 4 right: 3 of 12 -> PRICE, medium effort` and `limits {'saves': True, 'good': True, 'by_the_link': True, 'unmisled': True, 'cheap': True} -> MET`.
**Row 4: PASS, with one fault found.** Own program (own parser, no use of `shelf1.rows` or `shelf2.price`): 479 of 480 rows agree with the project's reading; the other is a fault of the project's.
|arm|tokens a question|ratio to alone [1.96 se] ([t, 7 df])|right|true shown / named|false named|
|---|---|---|---|---|---|
|alone|6102|1|76/96 = .792|–|–|
|five|1664|.248 [.179, .344] ([.17, .37])|91/96 = .948|78 / 78|3|
|words|1763|.264 [.197, .356] ([.18, .38])|**87/96 = .906**, not 86/96|80 / 80|0|
|without|6552|.996 [.731, 1.357] ([.69, 1.45])|74/96 = .771|0|12|
|everything|677|.110 [.100, .122] ([.10, .12])|96/96|96 / 96|0|

five against without: .249 [.172, .361]; right +.177 [+.078, +.276]. Whole chain in *five* 78/96 = .81.
**Fault:** in `words_0_0` the unwrapping turns `\n` into line breaks but leaves `SubagentHandback({message: "` in front of `Q1`, so question 1 of that call (story 55; its answer 565, card 2, is right and names a true relative) is still read as "unreadable, wrong". *By words* is right in 87 of 96 (.91), not .90. No limit is touched.
**Row 5: PASS, all 40 calls and not only a few.** Every `tokens` in `raw_loop.json` equals `output_tokens` of its transcript; each call is one single model message; the only tool is `SubagentHandback` (39 calls; `words_0_0` wrote it as text); model `claude-haiku-5-5`, effort `medium` in all 40.

## Attack points (written as they are settled)
**(1) Give-away other than the rules: PARTIAL. There is one, and it is sizeable; it does not explain 78 of 78 or 96 of 96.** A program with digits, number words, one conversion factor between two texts and a closed list of 165 field-free words (no labels, no field words); every setting chosen on the 144 stories that are not questions, then applied once to the 48 questions.
|picker without understanding|*five*: names a true one, of 78|*by words*, of 80|*everything*, of 96|names a false one where none is there (*without*, 96), threshold fixed beforehand|
|---|---|---|---|---|
|by lot / by lot inside the right kind|.33 / .33|.32 / .34|.02 / .20|–|
|numbers and ratios only|38 = .49|48 = .60|40 = .42|36|
|**numbers and fixed phrases**|**56 = .72**|52 = .65|**60 = .62**|14|
|same, weights learned on the other 11 kinds|52 = .67|56 = .70|62 = .65|14|
|Claude Haiku|78|80|96|12|

So "named a true one" is worth about .3 (*five*) to .4 (*everything*) above this program, not .67 or .98 above chance. One program is a lower bound for what the surface gives. 78 tries are 39 questions shown twice with the same five cards.
Programs: `dumb.py`, `dumb2.py`, `dumb3.py`, log `attack1.txt` (scratch folder of this review). With numbers alone the pick is right in about half of the cases (*five*); the fixed phrases ("both", "none", "longest", "last") add the rest, and those phrases partly *are* the rules. Fixed numbers such as 1200 are shared by near ones too, so they show the kind and not the build.

**(2) Is the comparison of work fair: PASS, with two things to disclose.** Same twelve questions in every arm of a group, same wording for *five*, *by words* and *without*, same model, effort and frame (checked in all 40 transcripts). The head line does not by itself stop the thinking: *without* has the same head and writes 4,370 and 8,735 tokens a question. The saving is no matter of a few calls: the dearest call of *five* (34,293) lies far below the cheapest of *alone* (64,378). But:
- *The saving is copying, and it follows the hits.* Over the 8 calls of *five*, written tokens fit 5,300 for each question without a true card plus 8,000 a call (r = .82; *by words* 7,100 and 7,000, r = .87). A question without a true card costs nearly a full walk, one with it some hundreds of tokens. So .25 is a mixture set by the finder's hit rate (78 of 96), not a property of "a link".
- *The solver was not blind to the test.* Every call carried this project's frame: its CLAUDE.md with the HRLR text, and the last five commit lines. All 40 saw SHELF2 lines. In 12 of the 16 calls of the two later arms (`words_1_*`, all of *everything*) one of them read "SHELF2 main arms: met by all five limits (work .25 of alone, right .95 against .79)". The three main arms did not see a result. Whether it mattered was not tested; the texts do not say it.

**(3) The two draws of *without*: FAIL for "quality stays" and for "cheap"; this is the most important finding.** The two draws miss in opposite directions, and only their average passes.
|*without* against *alone*|work|right|limit missed|
|---|---|---|---|
|first draw|.68 [.54, .85]|29 of 48 against 40: **-.23 [-.39, -.07]**|*unmisled* (at most .10 less)|
|second draw|**1.45 [1.23, 1.72]**|45 of 48 against 36: +.19 [+.06, +.31]|*cheap* (at most 1.25)|

The project's own `price`, run on each draw alone, gives **"SAVES WORK, BUT DEAR OR MISLEADING WHEN NOTHING FITS" both times**. "MET" is right by the rule as registered (both draws pooled) but holds in neither draw. The draws differ beyond chance (work: all four calls below 1, then all four above, p = .03 by ranks, .002 by t-test; right: 17 questions only in the second draw, 1 only in the first, p = .0001). *Alone* hardly moved (6,223 and 5,980), so it is no general drift in time; time, new grouping, order of notes and commit lines changed together, and the files cannot separate them. More writing goes with more right answers (r = .80 over the 16 calls of *alone* and *without*): with useless notes the solver either stops early and errs, or works longer and is right. With calls as units the difference in quality is -.02 [-.22, +.18], not [-.10, +.06].
*Saves*, *good* and *by the link* hold in each draw.

**(4) Is `output_tokens` all that was written: PASS.** Each transcript carries `output_tokens_details.thinking_tokens`; it lies inside `output_tokens` (for example `alone_1_2`: 75,858, of which 73,910 thinking). One message a call, no second round, no adviser call. In *alone* about 98% is hidden thinking, in *everything* about 83%.

**(5) Is "near ones refused" more than "a true one was there": PARTIAL.** Only one card can be named, so in the 78 tries "near ones refused" says the same as "true one named" and is no second finding. The real evidence is where no true one was shown: a false one was named in 12 of 96 (*without*), 3 of 18 (*five*), 0 of 16 (*by words*), that is refused in 115 of 130 (.88). So refusing is real but not clean. In 9 of the 12 in *without* the number was right all the same: the solver used the near note's shared rule and worked out the rest. All 3 in *five* were wrong (tank 2 twice, fund 3 once).

**(6) Changes to the program after registration: PASS, one fault.** Calls unchanged since 484c893 and made anew from the finder's states they are identical; the 40 prompts in the scripts equal the calls; all 40 answers equal the transcripts; no kept answer changed between the four commits; my own matching gives the same pairs. Only the unwrapping touched a result (*by words*), and it loses question 1 of `words_0_0` (row 4). Not checkable: that the first draw was "not read", and that no finder result was seen before the registration (states 06:53:57, registration 06:56:22, finder log 06:56:24 fit the claim).

**(7) Sentences: PARTIAL**, see the list.

**(8) Whole shelf against a finder (added by the coordinator while I worked): PARTIAL.** `look3.py` replays byte for byte. Own count from the input tokens of the transcripts: 37,815 tokens for the notes, 205 a question.
|*everything* is cheaper than|look3|own count|
|---|---|---|
|alone, all tokens alike|from 8 questions|from 7|
|five, all tokens alike|from 18|**from 19** (18: 2,983 against 2,909)|
|alone, read at a fifth|from 2|from 2|
|five, read at a fifth|from 7|from 7|

The small difference comes from dividing 40,283 by n although it holds the twelve questions and the head. Two larger limits: (a) *everything* was run only with twelve questions a call; written tokens and quality at any other number are assumed. (b) The shelf stands in front of the questions, so it could be kept in a cache. If a repeated reading cost a tenth (my assumption, not looked up), even single questions would be cheaper with the whole shelf than with *five* (1,474 against 1,913). So "for single questions a finder is cheaper" holds only if the shelf is read anew each time.
**Quality where no true card was shown:** the figures are right (*five* 13 of 18 against 16; *by words* 7 of 16 against 12). That quality *falls* is not shown: these are 9 and 8 questions, worse on 3 and better on 1 (p = .63), worse on 3 and better on 0 (p = .25). A better control exists: on those 18 tries *without* showed **the very same five cards** and was right in 15, false named 1 against 3. So the card alone does not explain the harm to tank 2 (*without* right both times); the rest of the call may. The hedged wording of correction 4 is fair.

## Other checks
SHELF1: all 192 readers' numbers lie within 1.3% of ours; no field twice in a kind, no writer twice in a build; eight builds run anew with other seeds agree within noise; 34 of 48 and "6 of 12 in all four" are right. NOT RUN: the written tokens of SHELF1 (72,000 to 113,000 a call), and what its readers opened; those transcripts are outside the folders I may open.

## Verdict: **established with caveats**
**Established:** in this world, notes that hold a true relative let this solver write about a quarter of the tokens (all 8 calls, both draws) and be right more often; it named a true relative in all 254 tries of all arms that showed one, far above lot (.33 and .02) and above a program without understanding (.72 and .62).
**Caveats that must travel with it:**
1. "Met" exists only in the average of two draws that each miss one limit. What useless notes do, to work *and* to quality, is open. The safe reading is the registered middle one: *saves work, but may be dear or misleading when nothing fits.*
2. Surface likeness alone gets .72 (*five*) and .62 (*everything*).
3. .25 depends on the finder's hit rate; a number is copied, no method.
4. Near ones are refused in .88 of the tries where nothing fits, not always.
5. The solver saw the project's frame; 12 later calls saw the result of the main arms.
6. The worth of the whole shelf was measured at twelve questions a reading only.
7. 78 tries are 39 questions, 96 are 48; one solver, one world.

## Sentences that must be changed
|file|words as they stand|reason|
|---|---|---|
|SHELF2.md, step 3|"*Unmisled* yes: -.02 [-.10, +.06]."|-.23 in the first draw, +.19 in the second; the range ignores that calls are the units|
|SHELF2.md, corrections, title|"(the verdict does not change)"|by the rule yes, but each draw alone gives the middle verdict; correction 2 speaks of work only and must name quality too|
|SHELF2.md, step 3|"**met, all five limits.**"|add: only in the average of both draws|
|SHELF2.md, "In plain words"|"for the first time here one run holds the whole chain"|STUDY1 (26 December) found, refused and solved in one run and missed its limit; say "the first run here to meet a limit fixed for the whole chain"|
|same|"a far relative found by a machine's inner order, false ones thrown out"|the inner order puts a true one among five (first in .35); the solver picks it out. Shared words do as well|
|SHELF2.md, table|"**everything** (191 notes, 23,000 words, twelve questions)"|**180 notes**: the twelve question stories are left out|
|SHELF2.md, table|five by shared words, right ".90"|.91 (87 of 96); one right answer was lost in unwrapping|
|SHELF2.md|"it was unwrapped, its text not changed"|add that question 1 of it was still read as wrong|
|SHELF2.md, heading of the two other arms|"true of quality and of written tokens only, and only because twelve questions share one reading"|what depends on sharing, by arithmetic, is the price of *reading*; quality and written tokens at another number were not measured|
|SHELF2.md, correction 1|"So for a single question the whole shelf costs more than thinking alone"; "from eighteen"|only if the shelf is read anew each time; nineteen|
|SHELF2.md, teaches 1|"*A link can be worth a lot even to a solver that can do without*"|add "a link that hands over the answer up to a conversion"|
|SHELF2.md, teaches 2|"*Seeing the link is not the scarce part when both sides lie in view.*"|shown only for the same process retold, where a program without understanding already gets .62|
|SHELF2.md, teaches 3|"*So the open place for HRLR is what is not in view*"; "nobody has shown"|a proposal; it does not follow from this run, and "nobody" was not searched: say "not shown here"|
|SHELF1.md, what it teaches (1)|"this solver needs no link *to get there*"|alone it is right in 34 of 48 (SHELF1) and 76 of 96 (SHELF2), and in both draws on only 29 of 48 builds|
|EXPERIMENTS.jsonl, SHELF2|"With the true ones removed: same quality, work not settled"|quality is not settled either|
|same|"right .90"; "all 191 notes"; "but only because twelve questions share the reading: for single questions a finder is cheaper"|.91; 180; arithmetic, not run, and only without a cache|
|packet, claim|"with the true ones removed quality stays (.77) and work is the same on average"|as above; do not pass this sentence on|
