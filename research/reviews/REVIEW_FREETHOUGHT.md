# Review of FREETHOUGHT (1 January 2027, fresh independent reviewer)
**Verdict: the core stands with caveats; the correction of PROPOSE2 falls as worded.** With free thought the useless terms are known after reading three tables, and the reading does cost .011 of S. But .011 is the price of *knowing*, not of the *bill*. On PROPOSE2's bill a connection counts only after the drawers have compared the terms. There **no chooser whatever can get below .151 of S** (proven on the practice worlds), and the best I reached knowing everything is **.60**.

Practice worlds only, summed bills, intervals from drawing worlds again. Programs and logs: `experiments/FREETHOUGHT/review/`.

## 1. The number .011, and what the bill still demands: PASS for the number, FAIL for its use
|practice worlds|of S|
|---|---|
|reading the three tables, charged by the bill's own `compute` (8,892 steps)|.0111 [.009, .014]; with looks .0116|
|**proven lower limit of the unchanged bill, all known beforehand** (120 worlds)|**.151 [.138, .163]**|
|best I reached, all known beforehand (72 worlds: 0-59, 60-71), better of the next two per world|**.602 [.568, .641]**|
|- told all true connections, always the most newly known per price|.639 [.600, .686]|
|- S without its useless terms, same worlds|.629 [.589, .670]|

- The cost is counted as the bill counts it. The first m x m assignments hold every pair (x, y) once, families are whole, and all terms come back in 120 of 120. Typical world .018, worst 1.39 with looks.
- **Why .151 is a limit.** I give away, unpaid, all true connections between terms of up to two operations. They reach 95% alone in only 36 worlds. The rest needs three-operation terms worked out to the end. A law about such a term reaches only its letter-replacements, so each finished term can add only so many connections. I charge only its last operation and take the cheapest mix. The limit lies below the achieved bill in all 72 worlds where both exist.
- The true best lies between .151 and about .60. The greedy search is not a minimum: it valued only 61% of its candidates.
- .011 is right only under *another* rule, where a connection also counts when it was derived in the head from tables that were read. That is a sound proof, but PROPOSE2 did not accept it.
- .85 was the pass mark, never "the best possible".

## 2. Were choosers allowed to look? No: PARTIAL
`clean.py`: an order may read the known equalities, the laws and the bill, "never w.V, w.true, w.goal, w.A or w.known()". Values are forbidden even where they were paid for. So no chooser could read the tables. The note says the learner "did not use this"; it was *not allowed to*.
- Fair: "training and thinking free" did not make T an upper limit, and the registration's "more than any learner in a life could have" was too strong. A chooser that may look at paid values would know every useless term.
- Not fair: blaming the gate for missing .011. Nothing could have scored that there.

## 3. The "charged" half: PARTIAL
- Right: working a term out in the head at full price gains nothing. Doing so once for all 1,987 main terms costs 20 times S.
- **Not two cases but a scale.** If a step in the head costs a share p of a step on the bill, full foresight costs about 20p + .60. It pays when p is below about .02 (rough, from the numbers above). The note leaves this middle out.
- **The bill already has two kinds of thinking:** what follows from found laws is free, working out values is not. So "charged" does not leave only cheap signs; free deduction is left too.
- **Samples of few assignments:** the note does not mention them. They are largely in the bill already, since a term is worked out only until it differs from every drawer. I found no cheaper sampling.
- **Laws already known do save something.** If found laws say two terms agree whenever two letters are equal, only assignments with three different letters need checking. With S's order unchanged this costs **.957 [.947, .968]** of S, with no training, and every law found is true. But nearly all of it is saved on proofs: the useless part goes only from .350 to .344. So it is a cheaper bill, *not* a better way to tell useless terms, and no counterexample to the note.
- "About 4% has been found" needs two additions. It is 4% *beyond S*, which already lives on such signs (random order costs 3.77 of S; the sign alone took a rule from 1.40 to 1.09). And it is one training on practice worlds, never confirmed on fresh ones.

## 4. Closing the question: PARTIAL. Reword, do not close as answered
**Strongest fair sentence:** "In these worlds the three tables can be read for about 1% of S's bill, and whoever may look at them and think free knows every useless term. On PROPOSE2's bill, which also demands the comparisons, that foresight could bring the cost to about .60 of S or somewhat lower, never below .15 (practice worlds). If working out values in the head costs as much as on the bill, how well useless terms can be told is open; one learner found about 4% beyond S, unconfirmed."

Setting the question aside for these worlds is a fair choice of priorities. It is not an answer to the charged case.

**May not be said:**
- "The best possible is near .011 of S" about PROPOSE2, or "not .85".
- That useless terms make up 99% of what can be saved. They are .35 of S here.
- That only 4% is to be had when thinking is charged. Nothing bounds it; the note rightly says no better limit is proved.
- That the question "has no answer" until thinking has a price: each price has its own answer.

**To correct:** the paragraph "What this corrects" in NOTE.md, and the addition of 1 January in PROPOSE2's READING.md: after ".011 of S's bill" add that the comparisons must still be paid. Its last sentence (T is no upper limit) stands.

## Not checked
Check worlds and other seeds; the true minimum between .151 and .60; the greedy cost on worlds 72-119 (run stopped); T itself; the .961 (taken from the PROPOSE2 review); learners that may look at paid values when thinking is charged.

## Run after seeing results
- The lower limit .151 came after a weaker first one (at least one term with z: about .01) proved useless.
- The cheaper check was my third form. The first two, which try different-letter assignments first, were *dearer* on worlds 0-11 (1.248 and 1.201). The third was run once on all 120; no setting was tuned. My copy of the drawers, in the order of the test, equalled the bill exactly in 12 of 12 worlds.
- Slip: twice, for a few minutes, two of my programs ran at once (up to 6 processes, where 3 were allowed). I stopped one of them; results do not depend on timing, except how many candidates the greedy search had time to value.
