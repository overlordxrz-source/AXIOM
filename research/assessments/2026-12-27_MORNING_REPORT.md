# Morning report, 27 December 2026
*The question put by the owner: what do we understand about intelligence, structure and optimality that we did not understand last night?*

*Reviewed by a fresh agent: INNER4, INNER5, ROOM1, WHY1, BOXES, FORM1, CHAIN1. **Not yet reviewed, my own reading:** SLIP1, LOOP1, CALC1.*
## In three sentences
1. **Finding a far relative and profiting from it are two different abilities, and with the two solvers we tried I could not bring them together on known science.** The first is already there, in part, inside a small finished model. For the second, Claude Haiku had no need of a link (it knew the answers), and the small model mostly failed even with the rule in hand (one problem of 24 went well: 6 of 8 with the rule, 0 of 8 without). Whether a solver in between exists is open.
2. **A link is worth the tries it saves times the price of a try.** Where everything can be tried cheaply, trying beats seeing. Seeing structure earns its keep only in long lists or where each try costs an experiment.
3. **When the small model writes a wrong digit in a sum, the right one is mostly its second choice (88 of 100 slips).** It leans clearly to the wrong digit, but less firmly than it leans to right ones, and that doubt can be seen in the output. My reader found nothing beyond that inside.

## 1. HRLR: finding
- A finished 3B language model, untouched by us, holds an order inside in which an unsolved problem lies near a situation from another field that was collected for the same law. The nearest true relative comes after 6.6 tries of about 190; word meanings 13.6, shared words 18.6, blind 47 ([INNER5](../preregistrations/INNER5.md)). A true one is among the first five in 71 of 100.
- **Reviewed: holds, with caveats, and I had claimed too much.** 100 of the 210 problem texts hint at the law; the other 110 need 9.4 tries (words 24.4). Most of the texts I called "law stated" do not state it. The middle of the model is not special: an early step does nearly as well. Best rival outside the model's inner steps: 11 to 12 tries. The names came from collectors who knew the law.
- Its first version (INNER3) was **void**: its own control showed that the new texts lay near each other whatever their law, which favoured the arm I expected to win.
- Not shown: that the model uses this order itself; that it works for problems whose describer does not know the law; that it can say "no relative here".
## 2. HRLR: using what was found
- One fitting note from another trade is used by a plain model on its own; two notes only when *told* that pieces can be exchanged; one *shown* exchange is not enough (3 of 16) (BOXES, FORM1).
- Where the whole list can be tried, going through it and then asking for exactly what is missing beats seeing (CHAIN1: 8 of 8 against 0 and 1). Seeing has a job only where the list is too long, or each try costs its own experiment.
- LOOP1, first full loop on natural laws: **no room, loop not run.** Claude Haiku alone solves 155 of 160 on 14 shown words of working each (about 420 written tokens a question with its hidden thinking, which I had not limited; added 06:48). On these 40 questions it needed no link. "Unfamiliar" has to mean unfamiliar *to the solver*. The 3B model mostly fails with the rule in hand, Haiku does not need it; a solver between the two we have not found.
## 3. Understanding and carrying out are two different gaps
- ROOM1: too hard, 1 of 24 usable; told 17 of 160, alone 3 of 192. On the usable one the content of the rule counts: 6, 0 and 0 of 8 (rule, nothing, true but useless rule).
- WHY1: told, the method is right in 27 of 63 wrong tries that can be told apart, alone in 6 of 60. So the rule helps the method, which still fails most of the time.
- CALC1 (same problems with a calculator): first trial failed, because the model made a call in only 2 of 11 tries. One repair was allowed and made; the second trial failed too (2 of 9), so it is **not run** (06:12, after this report went out). Whether sums were the bottleneck stays open; the model is given up as solver.
## 4. Before the Ding
- SLIP1, 414 slips in long sums: **no.** A reader of the inside finds the right digit in 86.5%, a reader of the output in 89.1%, the visible digits alone give 52.9% ([result](../preregistrations/SLIP1.md)). The output is so good that a "yes" would have needed 99%: there was little left to hide.
- Looked at afterwards, not a test: whether the right digit was ahead inside and then lost, this material cannot tell. But 3.5% of the right digits are written in doubt, while 74% of the slips are: the doubt says *where to look again*.
## 5. VC
- What a link is worth can now be counted: tries saved times the price of a try. That is a price, not a proof of VC's second half. Nothing new tonight on "structure decides which way is best". F010 is frozen, as you asked.
## 6. Learning to discover (H2, wipe test)
- Untouched tonight and still untested. A new design was stopped by a safety filter; I do not ask for it again in other words.
## 7. Withdrawn or corrected tonight
- INNER3 void. INNER4/5: "the texts state the law", "leaving the law out costs almost nothing", "half-way through". ROOM1: "does not even profit from the rule". "The rival was told everything the layer has": wrong. "Long shelves are closed": wrong, long *and* deep shelves are open again. "Showing does something" (FORM1): withdrawn, no placebo. 14 sentences corrected after the [first review](../reviews/REVIEW_NIGHT1.md), five after the [second](../reviews/REVIEW_NIGHT2.md). SLIP1, this morning: "a slip is a close call", "no sign of right path reached, then lost".
## 8. The memory problem
- State lives in files: one start page, one line per experiment, a program that refuses a commit when the page is cut off or a test names nothing already tried.
## 9. Next, and what needs the owner
- **Next:** the first full loop in a made-up world (SHELF1, [draft](../ideas/2026-12-27_SHELF1_draft.md)): the results come from simulation, so hardly any can have been read anywhere, and no writer can hint at them. (Checking the draft this morning: its own example, .4323, is a textbook number, (1 − e⁻²)/2. Such builds have to go first.) ~~That also closes the largest hole in the finder result.~~ (Wrong: these writers know every rule; the hole was describers who do *not* know the law.) **Added 06:48: SHELF1 was tried and stopped at its second step.** Haiku alone gets 34 of 48 tries right on the made-up processes, mostly by deriving them, at about 7,000 written tokens a question. So right or wrong cannot show the use of a link with this solver; the next test counts the work a link saves ([SHELF2, draft](../ideas/2026-12-27_SHELF2_draft.md)).
- **Then** a fresh review of SLIP1, LOOP1 and CALC1 in one go. Until then these three count as my own reading.
- **Owner:** (a) yes or no to downloading one good open sentence-likeness model as a fairer rival for the finder; without it "better than word meanings" is only shown against the weak one built into macOS and the model's own word meanings. (b) The answers to the 50 OEIS cards, whenever convenient. (c) Docker holds about 8 GB of this Mac's 16; closing it when unused makes the night runs faster.
