# Review of FORM1_PLACEBO (1 January 2027, independent reviewer)
**Verdict: established with caveats.** The counts, the codes and the registered outcome stand: 9 of 16 against 3 of 16, p = 1/64. What is established is that *the closing note* beats *this placebo note*. That it does so *by showing an exchange* is the likeliest reading but not shown, because the square shelf also holds fewer pieces, and because its missing corner is the answer itself. The result is not tight: it turns on the decision not to void five tries, all in the placebo arm, and that is not disclosed.

Own code and my blind codes: `scratch/review_form1p/`. I went through all 32 transcripts by program (every command, every tool call), read all reports of the successes, and read the calculations of about half the tries by eye, partly in extract. The solvers' thinking is not stored in them, so "why" can only be read from code and reports. I changed no other file.

|point|verdict|evidence|
|---|---|---|
|Counts|PASS|own code: pairs 9 and 3; right 5 and 3; wrong numbers 0 and 0; shelf differences 1,1,1,0,1,1,0,1; p = .0156. Six machines only *square*, none only *placebo*|
|Order of events|PASS|registration, programs and rules committed 11:50:49; first try began 11:51:20, last ended 12:12:32; raw answers and masked sheet committed 12:12:54; codes after that. `make.py` and `read.py` unchanged in between|
|Codes|PASS|I coded the masked sheet before opening either codes file or the key: the same 32 codes|
|Doubtful codes|PASS|FBPLNH and CMYQVT name both pieces plainly (yes). UNIHQS and FWOABS are the same machine, one in each arm, with the same half rule (one fixed amount below 256; the sixteen amounts never named): no and no, and counting both changes nothing. UNLYSF gives the right digit shift but never the mirrored numbering (no). RULKTN has no rule for the last digit (no). ENDTLH (*placebo*) has the right function in pieces without naming the numbering (no; yes would give 5 ahead, p = .031)|
|"No void" by the registered words|PASS|no look at the source of `poke.py`, other folders, processes or network in any command. The stray calls (`dismiss_task` four times, `read_app_message` once) were refused, showed nothing and asked nobody for help. The registered list does not name them, though the task text forbids any tool besides Bash|
|**What hangs on it**|**NOT DISCLOSED**|all five stray calls are in *placebo* (VYUBJW, UZNVHT, FQNVDC, TOQJYW, HRMGDT; 5 against 0, chance .02). Had they been void, 11 machines remain: 6 against 2, p = .0625, **UNDECIDED**|
|VSAECZ|PASS|plain text, copied faithfully except that the last sentence of its rule was left out ("The three asked numbers therefore cannot be derived ..."). Code 0 either way; void would change nothing|
|Masking|WEAK, harmless here|the letters leak the arm: only a placebo shelf has four different numberings, and 5 placebo answers name all four, no square answer does. A reader who knows the design could use it. Agreement of three coders makes an effect on the codes unlikely|
|Were the coders blind?|PARTLY, not checkable|the reader's prompt and model are not kept. File times: masked sheet 12:12:53, author's codes 12:13:04, reader's 12:13:15. Eleven seconds is too short to code 32 answers from the sheet, so the author's codes probably rest on the unmasked reports as they came in. Those name the trades on the shelf, which the author had chosen|
|Task texts|PASS|on all 16 machines only the closing note differs; same place, same staying notes and strokes, same starts. Length differs by 26 to 371 signs, in both directions|
|Context and time|PASS|the 20 opening entries are the same in all 32 but for id numbers: same chat lines, tools, skills, model. All show the folder name AXIOM, no project text. Blocks correct, mean place 15 against 16. All 3 placebo pairs fell in the first half (3 of 8, then 0 of 8; square 4, then 5): too few to read|

## Is the placebo fair?
**Equally unusual: yes. Equal otherwise: no.**
1. **Fewer pieces.** Square 9 pairs (6 on shelf 18), placebo 12: right. But the solver need not try the pairs the notes already tell. Left over are **5 against 8** (2 against 8 on shelf 18). If the chance goes with one over that number, the 9 square pairs become **5.3**, not "6 or 7". Three or fewer then has a chance of .18 (.06 by the author's count); allowing for chance in the 9 as well, .30 (.19). So this rival alone is *not* excluded. Against it: solvers often sweep all numberings in one loop, where one more costs nothing.
2. **The missing corner is the answer.** A square shelf shows an exchange *and* points at exactly this machine. "It learned that pieces can be exchanged" and "it completed the pattern" are not told apart.
3. **The placebo shows half an exchange** on 7 of 8 shelves (one piece that stands in two notes). That works against the claim, so it is no objection.
4. **The cleaner placebo proposed in the reading cannot be made** as worded. I went through all pairs of the shelf's own pieces: every *new* pair makes some exchange visible. Only a pair *already told* does not (see the next control).

## What the transcripts show
- **No solver mentions the exchange.** Not one of the 12 successes says that the notes show a piece used twice, or gives that as a reason to combine. What they say is "note 1's transform, note 3's lists" (CMYQVT), "borrows its frame from note 4 and its table from note 3" (JABCVS, a *placebo* try).
- The successes mostly run one kind of move through several numberings until one fits. That is sweeping, in both arms.
- **A lead, found afterwards, my own reading with the arms known:** tries that put a move into a numbering other than its own note's: 15 of 16 square (all but RULKTN), 9 of 16 placebo (not ENDTLH, FQNVDC, QAWURV, TOQJYW, PFZMVA, FWOABS, VYUBJW). If it holds, the closing note makes solvers *begin to cross*, which fits the claim better than "fewer pieces" does. It needs a rule fixed before and a blind count.
- Near miss: WYFURK (*placebo*) tested the right move in four numberings and left out the right one, which it had already programmed.

## Statistics
- Signs over 8 shelves: 1/64; over 16 machines: 1/64 as well. Two machines on one shelf are not independent, so the shelf count is the right one.
- Leaving out any one shelf: still "the exchange does it" (p .016 or .031). Changing any one code: 28 of 32 changes keep the outcome, 4 break it (TOQJYW, DJMAWZ, WTQCXH, FWOABS; p = .0625). Any two: about half break it.
- **Without the two shelves with one fixed addition (11, 12): 5 of 12 against 1 of 12, p = .0625, UNDECIDED by the rule.** Right answers there: 1 against 1.
- Difference 38 points of 100, rough 95% interval over shelves 18 to 57.
- Right answers, 5 against 3, show nothing either way.
- A strict reader: a real but modest effect of this note against that one, in one small model, cause still open between three readings (idea of exchange, pointing at the corner, fewer pieces).

## What it bears on
**FORM1's old lead** (7 of 16 against 0 of 8): the rate came back (9 of 16), and "any extra unusual note does it" is now unlikely. Its *cause* is narrowed, not settled. The placebo's 3 of 16 also shows that the pair is sometimes found with no square on the shelf.
**HRLR:** a shelf arranged by us made a small model more likely to join two pieces. We chose the note, and it pointed at the answer. That is not a system finding links, nor the idea of exchange carried to another case. Nothing follows about natural fields, larger models or right answers.

**Fair statement:** *On 8 made-up shelves, a small model wrote down the true pair of pieces in 9 of 16 tries when a fourth note completed a visible exchange whose missing corner was the answer, and in 3 of 16 when an equally unusual note did not. Whether the idea of exchange, the pointing at the corner or the smaller number of pieces did it is open.*

## Change
1. Withdraw "that is not enough to explain the gap". Say: by the pairs not yet told (5 against 8) about 5 would be expected; 3 does not exclude that.
2. Withdraw "A cleaner placebo would repeat pieces without closing the square": only a pair already told can do that without showing an exchange.
3. "one exchange that is shown and not said makes it likelier": write "the note that closes the square makes it likelier", and add that the missing corner is the answer.
4. "It is the control FORM1 lacked": write "one control FORM1 lacked".
5. Add: five stray calls, all in *placebo*; counted as void, the outcome would be UNDECIDED. The same without the two fixed-addition shelves.
6. "The blind reader and I gave the same 32 codes, both before the arms were known": say that the author had seen the unmasked reports, and keep the reader's prompt and model with the results.
7. Registration, VSAECZ "copied word for word": one sentence was left out.
8. Keep THE EXCHANGE DOES IT only as the name of the registered outcome, not as the finding.

## Cheapest useful next control: the twin note
In place of the closing note put **the other trade's note of the pair the bystander note already tells** (shelves 11 to 18: printers, choir, spice, bees, harbour, ropers, bees, printers). All eight are written and free. That gives *exactly* the square's number of pairs (9, and 6 on shelf 18), and no exchange. 16 tries beside 16 fresh square tries. If twin stays near 3 of 16, "fewer pieces" is out; if it comes near 9, the exchange is not the cause. Fix before: stray tool calls void or not, a masking without letters, and a blind count of "crossed a move with another note's numbering". After that, a square whose missing corner is *not* the machine, to tell the idea of exchange from pointing.
