# Independent review of X17 gate A and of the transfer correction (23 December 2026)

Reviewer without shared context. Everything below was checked against code and raw output; own scripts are in the appendix. *Disclosure:* I am the same kind of model as the author, so shared blind spots are likely. I consulted a second model that saw all my work, the last time on a finished draft of this file; it made me withdraw one claim of my own (that the registered total excludes a halving) and narrow three others. Only this file was written in the repository. The declaration of the one alternative definition of links (next section) was written before that alternative was run on any list and is unchanged.

## Declaration, written 2026-12-22 23:52:56 +0200, before the alternative below was run on any list
**The one alternative definition of links.** Reason, found by reading the code and by looking only at the chosen strengths, not at any score: in `links()` the second level (kind and power of the enclosing thing) always chooses the largest allowed strength, 64, on all three lists; without that ceiling its likelihood grows without end, because the first level already contains the same counts. At the root the two levels are the same counts, used twice. The effect is to halve the probability of everything not yet seen in a place.
**Alternative:** one level (kind of the enclosing thing, the root being its own kind), falling back on contents; strength per kind of event from {.5, 1, 2, ..., 1024, infinite = contents}, chosen by the likelihood of each experienced formula given the others. Own control: the same with enclosures re-dealt. Everything else as registered: 50 formulas, structure removed, 3 x 4 draws on the natural list, 2 on the made-up lists, bill at equal success (80%), pass = contents/links at least 2 and the interval of re-dealt/links above 1. The registered links arm is scored on the same draws.
**Forecast:** passes on the natural list .08; in the list without links the typical contents/links ratio rises from .72 to at least .85 (.7); on the natural list the typical ratio rises above the registered .91 (.75).

## Verdicts

**Part A, STOP: stands, with narrower wording.** The registered rule fails. The amended rule fails at every success level from 32% to 100%, and at 80% also with my own draws, a fresh candidate sample, near copies removed, a random instead of the smallest reduced form, equal functions counted once, and the one alternative definition I allowed myself. But what failed is one way of counting links ("what stands directly inside what", in two levels, after 50 formulas), measured by a main number that on 41 structures can only recognise factors of about eight. The reading claims in one place too little (a halving of the *typical* bill is excluded for this arm) and in several places too much (see findings 1 to 9).

**Part B.**
|section|verdict|
|---|---|
|1 certificate|**stands.** Both inequalities and the ordering are proved correctly|
|2 reconciliation|**stands**|
|3 all, some, none|**true but nearly empty:** definitions rewritten; the "proofs" need the target's optimum first; one sentence contradicts the project's own output|
|4 retention|**the direction stands in separate worlds; one interval and several sentences do not** (under the study's filter for many ties all signs hold in 20 separate worlds; on all present problems one published claim reverses; the "track record" turns out to be one strategy fitted to the world's average weights)|
|5 consequences|**first half of the proposed reformulation is empty, second half is testable only after four things are fixed;** "robustness" is not what was shown|

## Part A: findings, most serious first

### 1. The main number is nearly blind, and the reading blurs which measures say what
The bill at equal success is governed by one order statistic (the 33rd of 41 structures). Its standard error is 1.1 to 1.3 doublings. To pass the amended rule with 80% probability links would have had to be about **8 times** cheaper than re-dealt links; the made-up list with links has 16. A true halving would need some 400 to 500 structures, so "several times" 50 is about ten times.
The typical bill (geometric mean, each place capped at 10⁶) is a better instrument: on the made-up list with links it shows them clearly, contents/links **2.82 [1.80, 4.36]**, and on the list without links .72 [.59, .89]. On the natural list it gives .91 with an upper end of **1.40** (1.51 when families instead of structures are redrawn). So for this arm a halving of the typical bill is excluded, and "this list can neither show nor exclude a halving" is true of the main number only.
The registered total is no such instrument. Its interval on the natural list ends at 1.59, but on the list where links exist it reaches only 1.40 [.96, 2.55]. Where the typical bill falls almost threefold the total still stays below 2, so its 1.59 excludes nothing.
The verdict does not hinge on 80%. For all thresholds from 32% to 100% the interval of re-dealt/links contains 1. The ratio itself does hinge on it: contents/links is 2.1 to 3.3 at 66 to 76%, 0.3 to 0.7 at 51 to 61%, 0.7 to 0.8 at 85 to 90%. Quoting only 60% and 90% beside 80% shows two unfavourable neighbours and hides the favourable ones.
**The ratio moves with details that should not matter:** .78, .46, .93 with a random valid reduced form, 1.73 and 1.97 with other draws, 1.90 with a fresh sample, 2.21 with near copies removed, 2.24 with the fairer count of links, 3.50 when equal functions written differently count once. Whether it is above 2 says nothing. Only the interval against the control carries the STOP, and it contains 1 in every one of these versions.

### 2. Links were given a slightly unfair chance; a fairer version changes the number, not the verdict
In `links()` the first level (kind of the enclosing thing) already contains the counts that the second level (kind and power) uses again. At the root the two levels are the *same* counts. The strength of the second level, chosen by likelihood, sits at the largest allowed value (64) in every one of 40 test draws on the natural list for two of the three kinds of event, and has no finite optimum if the grid is extended. Effect: whatever has not been seen in a place gets half the probability it should (.006 instead of .012 at the root, contents .099). In the list without links the registered arm pays a factor 1.4 (typical ratio .72) for nothing. (My declaration says the ceiling is reached "always"; for the third kind of event, the shape of sums, it was 33 of 40.)
My declared alternative (one level, strength by the likelihood of each formula given the others, contents as the limit) gives **2.24 [0.27, 8.44]** against contents and **2.45 [0.30, 8.70]** against its own re-dealt control; typical .99 [.65, 1.49]; without links .81 and typical .77. So the double use is not the main cost: without links the fairer arm still pays 1.3, and my forecast of at least .85 missed. **On the natural list it clears the first half of the rule and fails the second.** So the failure of the first half (1.94 against 2) should carry no weight: on fresh draws the registered arm itself gives 1.73, on a fresh candidate sample 1.90. What carries the STOP is the interval against the control.
Not tried, and not excluded: links between neighbours in the same product or sum, links two levels up, links between variables, other amounts of experience.

### 3. "Links cost 4.8 times more in the first ten formulas" is an artefact
It is a mean of 20 ratios, two of which are 48 and 22. The median is **1.01**, the ratio of the summed bills **.86** (contents: 1.18, .82 and .73). Re-dealt links have 3.80 by the same mean and 1.00 by the median. The sentence must go.

### 4. When links help or hurt: a rule replaces "by eye", and the harm is not specific to physics
Per structure, on the raw counts: links are at least three times cheaper for 24% and dearer for 27%, as the reading says. But the comparison that matters, the list *without* links, is left out: there it is 2% and 19%.
A written rule explains the split better than the list of examples. Call a structure "familiar in its places" if every kind of thing with its power has been seen inside the same kind of thing in some *other* structure.
|natural list|structures|mean effect of links|at least 3 times cheaper|at least 3 times dearer|
|---|---|---|---|---|
|familiar in its places|29|1.8 times cheaper|34%|3%|
|something new in its place|12|10 times dearer|0%|83%|

In the list without links the second group (16 structures) also loses (3.5 times dearer, 50% at least three times dearer), while the first gains nothing (3% cheaper, 3% dearer). So the *gain* is specific to physics, the *loss* is what any finer count does at a first occurrence. This is after the fact, and the rule uses the answer: a learner cannot apply it before it searches.
The named examples are partly wrong. "A function of a plain sum" does not occur among the structures that lose. sin⁻⁴ is the same function as (cos + 1)⁻² with fitted numbers; in that form its place is 384 with contents and 203 with links, not 477,000 and 4.2 million, so links *help*. tanh is 1 − 2/(exp + 1); in that form 405 and 1,684 instead of 875 and 17,600, so the loss shrinks from about 20 times to about 4 times but does not vanish. (These places are from my own draws; the registered raw counts give 405,000 and 3.49 million for sin⁻⁴, 810 and 16,200 for tanh.) The largest loss (71 times) belongs to y + (1 + x²)⁻², which the common form rewrites as (1 + x²)⁻²((1 + x²)²·y + 1), at places near 10⁹ to 10¹¹ that the sample cannot measure. The three structures with (cos(_)·_ + 1)⁻¹ and a new factor gain 11, 19 and 35 times, not "7 to 20"; the 35 rests on a place with contents (6.7 million) beyond the limit of 10⁶ tries.
"Complementary orders are worth more than the single best one" is not shown here: the only evidence is 2.18 [.57, 4.96], and .95 [.73, 1.26] in the typical case.

### 5. The store of answers is miscounted in its favour
`place()` raises the probability of the target's own stored form only. The other stored answers, which the learner would try first as well, are missing from its place. With them, on the registered draws: copies allowed, typical gain **1.10 [.88, 1.55]** instead of 1.50; at equal success 1.04 unchanged; for unfamiliar structures the store costs a factor 1.25 (.80 [.71, .90]) instead of nothing.

### 6. "16.4 bits" is a description length, not a search saving of that size
The number itself reproduces (35.3 → 18.9 bits, the same extended grammar on both sides, so the two are comparable as description lengths). Four things are missing from the sentence built on it.
(a) A learner knows which variables its problem has. Under the memoryless grammar only 8% of the probability uses exactly three given variables and 1.8% exactly five, against 59% for one. Conditioning on this gives 31.2 → 17.5, a saving of **13.7** bits.
(b) The smallest of all valid reduced forms is taken; averaged over the valid ones the form after reduction costs 1.0 bit more.
(c) What the tests cost, and the information they supply (which variables are combined, with which exponents), is not charged. Bits are moved from search to measurement, not removed.
(d) "Four times as many bits as everything memory adds": contents and links together save 21.6 − 16.8 = 4.8 bits, so the ratio is 3.4 with the uncorrected number and about **3** with the corrected one; and the two sides average over different things (80 formulas against 41 structures; weighted by structures the saving is 17.1, or 14.5 after (a)).
Bits are also not tries: contents saves 3.6 bits but only 1.7 doublings of the typical bill, and links save 1.2 bits and no doublings at all. Nobody has measured the place of a formula before the reduction. "The largest saving, in bits" is supported; "that is where the room is" is a conjecture. This matters because the loop design builds on it.

### 7. "Structure" still contains near copies
The 41 structures are **25 families** when structures that differ only in the powers of functions and sums are put together: (_ + 1) occurs with powers 1, −1, ½, −½, −2, and (_ + cos(_)·_ + 1) with 1, ½, −½, each as a structure of its own. So "unfamiliar" includes 1/√(1+x²) after 1/(1+x²) and √(1+x²) were seen, and intervals over structures treat them as independent. With all such relatives also removed from experience the result is the same: contents/links 2.21 [.31, 7.98], control 2.27 [.32, 8.48], typical .95; with families of equal weight 1.61 [.17, 4.90] and typical .73 [.41, 1.34].

### 8. The amendment is legitimate; the reason given for it is overstated
Order of events in git: registration 23:30:29, amendment 23:34:08 (both with time stamps), natural candidate files 23:35, crash repair 23:36:08, natural scores 23:37:25. I reproduced all raw counts bit for bit. The repair touches only the numbering of variables in the measurement helper. Links fail the old number (.84) by more than the new one, so the change did not rescue or sink anything, and the other caps and shares tried on the controls are on file. What git cannot show is an unrecorded run.
"The rule could not be passed by any learner", "no arm reaches" and "every arm pays the same" are too strong. On the list with links the five dearest of the 50 structures make 85% of the bill of links; three of them hit the limit in every arm, two do not (links 582,607 against 1,000,000 for contents on one of them). If links cost nothing at all on the other 45, the ratio would still be only 1.65. So the rule could not be passed *without reaching some of the five dearest structures*. A learner that does reach them passes: links with the formula in its experience has 2.65 on the same list, and no memory/contents has 2.59 on the other one and 2.90 on the natural list. The honest reason is that the number is insensitive to everything except a few structures. That is a good enough reason.
"Bill at equal success" is a sensible question (what budget is needed to find 80%?) and a poor main number for 41 structures. For a next gate I would make the typical bill with a cap the main number (it separates the two made-up lists: 2.82 [1.80, 4.36] against .72 [.59, .89]) and report the budget curve beside it.

### 9. The parts arm does not add up to one
With probability φ a factor is a stored part, but plain variables are not charged log(1−φ), and the parts are not scaled to the share of non-variable factors; the probabilities add up to 1 + φ·P(variable) per factor. Two readings of φ are possible. If φ is the share among all factors, normalising makes the arm worse (contents/parts .10 [.04, 1.93], typical .37 [.19, .68]); if it is the share among non-variable factors, .92 [.57, 3.31], typical .74 [.52, 1.04]. Neither brings contents/parts above 1. "Not shown" stands; the numbers for this arm should carry this note.

### 10. Smaller points
- The registration ties the words "no room" or "room, but not reachable" to whether links halve the bill in hindsight. The registered total says 1.93 (no), the new number 5.5 (yes). The reading gives both numbers further down, but the sentence "Room exists only in hindsight" uses only the second.
- The forecast table leaves out the forecasts written into `measure_check.py` and `census.py`. One of them missed (1.61 where more than 1.7 was expected).
- "By the middle": the advantage of contents is 1.5, 2.5, 3.1, 2.9 by quarters, so it is reached in the third quarter.
- `half_nat.txt` and `half_nat_full.txt` are the same file twice; the second name promises something else.
- sin·cos counts as a structure of its own, although it is sin of twice the angle: place 353 with contents instead of 9.

## Part A: the five questions
**1. Is the place computed correctly? Yes.** I enumerated two tiny grammars completely (243 and 13,545 candidates with one and two variables, sums with and without constants, repeated factors; 5,989 candidates with three levels) and computed every probability with my own recursion. No sampled candidate was outside my list; probabilities agree to 10⁻¹⁴ bits; sampled places of 10 or more differ from the exact ones by at most .12 doublings (mean .01 to .03) for none, contents, links and re-dealt links. Weights, mixture density, duplicates, ties and multiset coefficients are right. A tie counts the target itself with one half, which adds half a try. My first enumeration was wrong (it left out two factors of the same shape with different numbers) and was repaired; the comparison found my error, not theirs. Places above about 10⁵ rest on few rare samples; the place of 3·10⁹ quoted in the raw counts is not a measurement.
**Fair between arms? Yes.** I drew three new pools from a broader mixture (the four models, two re-dealt links models, one flattened model) and rescored the registered draws. The place of a formula moves by +.004 doublings on average for contents, +.003 for links, +.014 for re-dealt links, +.012 for parts, +.040 for random parts; the main numbers are 1.90 [.28, 6.25], 2.18 [.32, 6.39] and 32.8. Leaving re-dealt links, parts and tests out of the proposal makes the two parts arms noisier (sd .16 and .41 doublings against .04) but biases nobody. The mixture contains links fitted to the whole list; that affects precision only, because the weights divide by the true density.
**2. Common form.** The rules are sound, and every one of the 78 scored targets is itself a legal candidate of its own search. But two choices matter.
- *Smallest form.* For 37% of the formulas several reduced forms are equally valid, and for 10 of 78 even the structure depends on the choice. The code takes the smallest, which no test tells the learner to do. With a random valid form instead, contents/links falls from 1.97 (my draws, smallest form) to **.78, .46 and .93** in three tries, all with intervals containing 1; the typical ratio stays at .88 to 1.04. So the choice does favour links in the main number, and once more shows how little that number holds still.
- *Equal functions, different forms.* Fitted numbers make some functions equal that the common form keeps apart (finding 4). Counting the cheaper form for the three clear cases gives contents/links **3.50 [.32, 6.67]**, control 4.02 [.38, 6.90], typical .97 [.62, 1.50].
Near copies are not removed by `core` (finding 7).
**Does removing the structure bias against links?** Little. In the list without links the typical ratio is .72 with the structure removed and .76 without removal; on the natural list .91 and 1.09. Most of the cost seen in the list without links is the cost of estimating links at all. The removal does matter in one way: it creates the "never seen in this place" cases of finding 4, for example exp at the outermost place, where four formulas of one structure are removed together.
**3. Amendment:** finding 8. **4. Fair chance:** finding 2. **5. Sentences:** below.

## Part B: findings per section

**Section 1, certificate: stands.** With m the source optimum: a conflict with s ≤ m has t ≤ m + δ, one with s ≥ m has t ≥ m − δ, so U − L ≤ 2δ. The pair (heaviest t among s ≤ m, lightest t among s ≥ m) satisfies s_i ≤ s_j, so it is one of the pairs over which the inversion bound takes its maximum; hence U − L never exceeds that bound. The carried proof uses the old reader's loss (at most U) and a subset of the heavy conflicts (minimum at least L), so its gap lies between the true excess and U − L. The edge cases hold: for m = 0 both sides reduce to the heaviest t among conflicts of source weight 0, which is at most δ, and the inversion bound contains the zero row; for an empty light set U = 0. One word is wrong: U − L can *equal* 2δ (the note's own example (2,2) → (1,3)), so "never 2δ" should be "never less than U − L".

**Section 2, reconciliation: stands.** All table entries agree with `t2.txt`.

**Section 3, all/some/none.** The three conditions are correct and are nothing but the definitions: a strategy is best on a problem exactly when it avoids the conflicts heavier than that problem's optimum. Agreement in 6,138 cases tests the program, not a statement. Three things are overstated:
- H_t is defined through the target's *optimum*. A strategy that avoids H_s and H_t is therefore a proof of transfer only for someone who already has a proof of that optimum. Without it, the strategy proves an upper bound.
- "A small set of such conflicts is the proof": nothing bounds its size.
- "'some' hardly exists" contradicts T2: "some" is 4, 4, 9, 13 and 15% for changes of 5, 10, 20, 50 and 100%, and 6% for unrelated weights.

**Section 4, retention.**
- *Leak?* No pick uses later problems; the "best of the tied", "best winner in hindsight" and T3's "best of all" columns are labelled as hindsight. T4 sets its generator back to the number that had built its pool of earlier problems, so the present problems begin as copies of them; after the filter, 1 of the 200 is a copy. Harmless, but it should be fixed.
- *Units.* All 200 sources share one pool of 120 earlier and one of 400 later problems, so the printed intervals hold for one world sample. I repeated T4 with 20 completely separate worlds (own pools, 60 sources each; intervals over worlds). Everything of substance survives: random − slack .040 (variants), .045 (fresh), .118 (reversed); slack − record 10 among the winners .031 [.026, .035] in the stable world, −.077 [−.082, −.072] after the reversal; hindsight winner − record 1 among all .031 [.023, .039] (this last one only under the filter for many ties, see *Selection*). For these the shared pools add no visible spread. **One interval is wrong:** the advantage of the covering three, [.009, .012], comes from 60 redraws of the same two pools; single worlds range from .003 to .015, so it is about five times too narrow for one world. Over 20 worlds: .009 [.007, .011].
- *Missing control.* The strategy that is optimal for the world's *average weights* (no record used) is, in 20 of 20 worlds, **the same strategy** as the one with the best record over all 120 earlier problems. So the record learns one constant of the world, which positions are usually heavy. T3 and T4 cannot tell "learning which strategies are worth keeping" from "estimating four average weights". Any later test needs this arm.
- *Selection.* Only present problems with 8 to 300 tied winners and a non-zero optimum are used: 200 of 1,878 drawn, 11%. The text says "200 present problems with 8 to 75 tied best strategies" but not that nine of ten were discarded. On *all* present problems (10 worlds, 200 each; median 2 tied winners) the picture is milder and one sentence turns round: random winner .067, slack .045, best winner in hindsight .039; best record among all after 1, 3 and 10 earlier problems .063, .027, .017. After a single earlier problem the winner with most slack is *better* than the record (by .018 [.012, .024]); and so is the best present winner in hindsight (by .024 [.019, .029]), the reverse of the published "even the best of them, chosen in hindsight, loses to a strategy picked after a single earlier problem". The record wins from three on (by .018 [.015, .022] over slack).
- "Three that cover for each other lose .003" is the loss of the best of the three *on each later problem*, picked for free after seeing all three losses. That must be said; otherwise it reads as a retained strategy.
- "The best overall record is the worst rule from three problems on. Only a random winner is worse" is not what T4 shows: after three problems it is .511 against .509 for the record among winners, and the record that includes the present problem is as bad or worse (.515, .535, .539).
- "For changed versions of the *same* problem it adds almost nothing (.005 [−.002, .013])" quotes the record after 10; the record after 100 gives .008 [.0005, .016] in the same output. In 20 worlds the gain is small but real: .006 [.002, .009] after 10, .008 [.005, .011] after 100. And against the best record among *all* strategies, slack is slightly worse from 30 earlier problems on (.004 [.001, .008]), not "as good as".
- "There are two sources" of asymmetry is asserted, not shown. Knowledge of the world other than a record (for example of its usual weights) is a third; see the missing control.

**Section 5, what it means.**
- "The transferable thing here was … robustness against the *kind* of change the world makes." Not shown, and the data point the other way. What transferred is one fixed strategy fitted to the average weights. When the weights reverse it loses .55, almost as much as a random winner (.57) and more than slack (.45). It is knowledge of a constant, not robustness.
- *The reformulation.* "What is worth keeping from a problem is determined by the family it comes from" is empty: for any distribution of later problems and any loss, the best thing to keep is by definition a function of that distribution, and any two problems belong to some family. It could not come out false. "And can be learned from few members at a cost below solving the next ones afresh" has content, but only after the family, "few", the cost and the comparison are fixed. For a listed set of 324 strategies it is true and known (choosing among N strategies to accuracy ε takes of the order of log N / ε² examples); for arbitrary families it is false (no rule beats another on average over all of them). Everything of interest lies in strategies that must be *found*. A testable wording is given below.

## Sentences that must change

### `results/X17/gateA/READING.md`
1. **Old:** "Verdict: STOP, by the registered rule. This list is not used for the claim about links."
   **New:** "Verdict: STOP, by the registered rule and by its amended form. This list is not used for the claim about links. What did not pass is one way of counting links: what stands directly inside what, in two levels, after 50 other formulas. A fairer count, declared in advance by the reviewer, does not pass either (contents/links 2.24 [0.27, 8.44], re-dealt/links 2.45 [0.30, 8.70])."
2. **Old:** "The 1.94 is not "almost": the interval reaches from 3.6 times dearer to 6 times cheaper, and at 60% and 90% success instead of 80% links are *dearer* (1.5 and 1.4 times)."
   **New:** "The 1.94 is not "almost": the interval reaches from 3.6 times dearer to 6 times cheaper. The ratio swings with the success level: links are 2 to 3 times cheaper at 66 to 76%, dearer at 51 to 61% and at 85 to 93%. The interval against re-dealt links contains 1 at every level, so the STOP does not depend on the 80%."
3. **Old:** "**It is not a proof that links are useless.** With 41 structures this list can neither show nor exclude a halving."
   **New:** "**It is not a proof that links are useless.** For the main number this list can neither show nor exclude a halving; links would have had to be about 8 times cheaper to pass with 80% probability. For the typical bill a halving by this arm is excluded (0.91, interval ends at 1.40; the same measure gives 2.82 [1.80, 4.36] on the list where links exist). The registered total excludes nothing: it gives only 1.40 even on that list."
4. **Old:** "**Room exists only in hindsight:** when the formula itself is in the experience, links save 5.5 times. The same measure gives 1.9 where there are no links, so this is a loose upper bound."
   **New:** "**In hindsight,** when the formula itself is in the experience, links save 5.5 times by the new number and 1.93 times by the registered total; the new number gives 1.9 where there are no links. The registration's question "room or no room" therefore gets a different answer from each number and stays open."
5. **Old:** "Any claim of "experience with 100 physics formulas" on this list is really about some 40 different things."
   **New:** "Any claim of "experience with 100 physics formulas" on this list is really about some 25 to 40 different things: the 41 structures are 25 families if structures that differ only in the powers of functions and sums are put together. "Unfamiliar" does not exclude such relatives."
6. **Old (table, representation):** "**16.4 bits per formula**, the same with and without memory"
   **New:** "about **14 bits** of description length per formula (16.4 before allowing for the fact that the learner knows its variables), the same with and without memory; about one bit less if any valid reduced form may come out. The tests are not charged and the number of tries before the change was not measured"
7. **Old (table, links):** "1.2 bits on average, but no smaller bill"
   **New:** "1.2 bits on average; a smaller bill is not shown"
8. **Old (table, retrieval):** "nothing for unfamiliar structures, by construction. Copies allowed: 1.5 times in the typical case, 1.04 at equal success"
   **New:** "for unfamiliar structures a cost of 1.25 times in the typical case, because stored answers are tried first; copies allowed: 1.10 times cheaper [0.88, 1.55] in the typical case, 1.04 at equal success. (Corrected: the first count left out the other stored answers.)"
9. **Old (table, reusable mechanism):** "not shown (1.15 [0.21, 4.4])"
   **New:** "not shown (1.15 [0.21, 4.4]; the arm's probabilities did not add up to one, normalised it does no better)"
10. **Old:** "**The largest saving by far is a change of representation which no learner here discovered.** It is supplied, textbook, and worth about four times as many bits as everything memory adds. If the aim is progressively cheaper discovery, that is where the room is."
    **New:** "**The largest saving in bits is a change of representation which no learner here discovered.** It is supplied, textbook, and worth about three times as many bits as contents and links together (some 14 against 4.8), with the cost of the tests left out. Bits are not tries: contents saves 3.6 bits but 1.7 doublings of the typical bill. That the larger room for cheaper discovery is there is a conjecture worth testing, not a result."
11. **Old:** "The advantage of contents grows from 1.5 to about 3 times by the middle and then stays."
    **New:** "The advantage of contents grows from 1.5 to 2.5 and then about 3 times by the third quarter, and stays there."
12. **Old:** "Links: .47, and in the first ten formulas they cost 4.8 times *more* than no memory."
    **New:** "Links: .47. In the first ten formulas they save little or nothing: median 1.01 of no memory, .86 by summed bills. (Withdrawn: "4.8 times more", a mean of ratios made by two of the 20 orders.)"
13. **Old:** "**Links do carry information, but they cut both ways.** They make 24% of the structures at least three times cheaper and 27% at least three times dearer; re-dealt links do so for 0% and 7%."
    **New:** "**Links help some structures and hurt others.** They make 24% at least three times cheaper and 27% at least three times dearer; re-dealt links 0% and 7%; links learned in the made-up list *without* links 2% and 19%. So the help is specific to this list, much of the harm is not."
14. **Old:** "By eye, they help when a new formula *recombines* known enclosures, such as (cos(\\_)·\\_ + 1)⁻¹ with a new factor (7 to 20 times), and hurt when it contains something not seen in that place: tanh, log, sin⁻⁴, a function of a plain sum (3 to 70 times)."
    **New:** "A written rule separates them (reviewer, after the fact): of 29 structures in which every thing-with-its-power has been seen inside the same kind of thing elsewhere, 34% become at least three times cheaper and 3% dearer; of the 12 that contain something new in its place (tanh, log, exp at the outermost place, sin⁻⁴, …), none becomes cheaper and 83% dearer. The three structures with (cos(\\_)·\\_ + 1)⁻¹ and a new factor become 11 to 35 times cheaper. The largest factors, 35 and 71, rest on places beyond the limit of 10⁶ tries, which are not reliable. Part of the loss is the form in which a function is written: for sin⁻⁴ it disappears when the function is written as (cos + 1)⁻² (links then about twice cheaper), for tanh, written as 1 − 2/(exp + 1), it shrinks from about 20 times to about 4 times."
15. **Old:** "So relational memory sharpens what resembles the past and blinds for what does not."
    **New:** "So counts per place sharpen what is made of known placements and penalise a first occurrence. The second half is a property of any finer count with little data, not of relations: it also appears where there are no links (1.8 doublings lost, against 3.3 here)."
16. **Old:** "This fits the transfer study of the same day: what is worth keeping depends on whether the next problem is a variant or something new, and complementary orders are worth more than the single best one. **Testable next: can a learner tell, before it searches, which of the two cases it is in?**"
    **New:** "Whether running both orders pays is not shown here (2.18 [0.57, 4.96] at equal success, 0.95 [0.73, 1.26] in the typical case). **Testable next: can a learner tell, before it searches, which of the two cases it is in?** The rule above uses the answer itself, so it cannot be applied beforehand; the learner would have to predict it from measurements on the new problem, and must beat always running both side by side."
17. **Old (forecast table):** the table omits the forecasts written into the scripts.
    **New (add rows):** "with the bill limited to 10⁴ the positive control's total ratio rises above 1.7 | .6 | **miss** (1.61)"; "the bill for the easiest 80% separates the controls at 2 | .6 | hit"; "census: at least 35 plain products | .8 | hit (38)"; "at least half need no search or keep one variable | .7 | hit"; "fewer than 50 structures | .65 | hit (43)".
18. **Old:** "about 50 structures suffice to see a halving of the typical bill with 80% power, but the bill at equal success needs several times that."
    **New:** "about 50 structures suffice to see a halving of the typical bill with 80% power (this list had about 70%), but the bill at equal success needs some 400 to 500. A true halving would still fail the rule "ratio at least 2" half of the time."
19. **Old (Limits):** "Parts and tests had no positive list of their own."
    **New (add):** "The parts arm's probabilities do not add up to one (plain variables are not charged for the choice "stored part or not"). Rules such as sin·cos = sin of twice the angle are not applied, so a few formulas are searched for in a dearer form than necessary. Places above about 10⁵ rest on few samples."

### `research/preregistrations/X17_GATE_A.md` (add a dated correction below the amendment; do not edit the stamped text)
20. **Old:** "85 to 95% of the total bill comes from the dearest tenth of the structures, which no arm reaches and for which every arm pays the same. The rule could not be passed by any learner."
    **New:** "85 to 95% of the total bill comes from the dearest tenth of the structures. On the list with links, three of these five cost the limit in every arm, and even if links cost nothing on all the others the ratio would be at most 1.65. So the rule can only be passed by a learner that reaches some of the dearest structures; the number is insensitive to everything else. (Corrected: "no arm reaches", "every arm pays the same" and "could not be passed by any learner" were too strong; with the formula in experience links pass it with 2.65.)"

### `ROADMAP.md`, `HANDOFF.md`, `research/designs/HRLR_LOOP_V1.md`
21. **Old (ROADMAP):** "links not shown, a halving neither shown nor excluded; a supplied change of variables shortens the description by about 16 bits (tests not charged)"
    **New:** "links not shown (a halving of the typical bill is excluded for this arm, for the main number it is open); a supplied change of variables shortens the description by about 14 bits (tests not charged, tries not measured)"
22. **Old (HANDOFF):** "a supplied change of representation is worth about 16 bits." **New:** "a supplied change of representation shortens the description by about 14 bits, about three times what contents and links save together; tries were not measured."
23. **Old (design):** "on physics formulas a supplied change of representation is worth 16 bits; frequencies 4; links and parts nothing shown" **New:** "on physics formulas a supplied change of representation shortens the description by about 14 bits, frequencies by 4 (3 times fewer tries in the typical case); links and parts nothing shown". The consequence "**the thing to be learned is the change of representation**" should read "a reason to try learned changes of representation; not evidence that learning them pays".

### `research/assessments/2026-12-22_TRANSFER_CORRECTION.md`
24. **Old (in brief, 4):** "It is the only way two sets can relate, and a change of one part in a million flips it."
    **New:** "It is the only way two sets can relate, and where several strategies are tied exactly, a change of one part in a million flips it in about half of the cases (16 of 30)."
25. **Old (in brief, 5):** "**Your question has a clear answer in this toy: yes, equally good strategies differ predictably later,** partly without any memory. For fresh problems the strategy worth keeping is usually *not* one that solved the present problem best; for variants of the present problem it is."
    **New:** "**In this toy, equally good strategies differ predictably later,** partly without any memory. For fresh problems from the same world, one strategy fitted to the world's usual weights beats the winners of the present problem; for variants of the present problem the winner with most slack is about as good. Shown for present problems with at least 8 tied winners, 11% of those drawn."
26. **Old (section 1):** ""The smaller of U − L and 2δ" is never 2δ."
    **New:** ""The smaller of U − L and 2δ" is always U − L (the two can be equal)."
27. **Old (section 3):** "That strategy is the proof." … "A small set of such conflicts is the proof."
    **New:** "Given a proof of the target's optimum, that strategy is the proof; without it, it only shows that the loss is no larger than its own." … "A set of such conflicts that every strategy meets is the proof; its size is not bounded here."
28. **Old (section 3):** "These conditions agree with direct solution in all 6,138 grid cases"
    **New:** "These conditions are the definitions rewritten; their agreement with direct solution in all 6,138 grid cases checks the code. They cannot be used before the target is solved, because H_t is defined by its optimum."
29. **Old (section 3):** "With unequal random weights there is usually a *single* optimal strategy (median 1 of 324), so "some" hardly exists."
    **New:** "With unequal random weights there is usually a *single* optimal strategy (median 1 of 324), so "some" is the rarer case: 4 to 15% of the transfers for changes of 5 to 100% (T2)."
30. **Old (section 4):** "So a difference can only come from an asymmetry, and there are two sources."
    **New:** "So a difference can only come from an asymmetry. Two sources are tested here; knowledge of the world's usual weights is a third (see the control below)."
31. **Old (section 4, intervals):** "**Slack alone closes 59 to 76% of the possible gain** without any memory (intervals exclude 0 in every world)." and the bullets with [.022, .043], [−.002, .013], [.073, .101]
    **New:** "**Slack alone closes about 60 to 76% of the possible gain** without any memory." · "**Experience adds to slack in a stable world,** by .031 [.026, .035] after ten problems. For changed versions of the *same* problem it adds little: .006 [.002, .009] after ten, .008 [.005, .011] after a hundred." · "Then slack is better by .077 [.072, .082]." (Intervals over 20 separate worlds, from the review; those printed first hold for one pair of pools.) Also, for changed versions: "the winner with the most slack is nearly as good as the best record after 30 or more problems (.004 [.001, .008] worse), and better than it after one or three."
32. **Old (section 4):** "**When the world reverses, the best overall record is the worst rule from three problems on.** Only a random winner is worse."
    **New:** "**When the world reverses, every pick that uses the record does worse than slack, and the best overall record gets worse with more experience** (.52 after one problem, .55 after thirty). Only a random winner is worse still (.57)."
33. **Old (section 4):** "With room for three strategies, three that cover for each other (chosen on 40 earlier problems) lose .003 later, against .013 for the three individually best ([.009, .012] better) and .255 for three at random."
    **New:** "With room for three strategies: if on each later problem the best of the three may be used, and is known at no charge, three that cover for each other (chosen on 40 earlier problems) lose .003, against .012 for the three individually best (difference .009 [.007, .011] over 20 separate worlds; the first interval, [.009, .012], came from redrawing one pool) and .255 for three at random."
34. **Old (section 4):** "**For fresh problems from a stable world, the winners of the present problem are mostly the wrong thing to keep.** They are fitted to that problem: even the best of them, chosen in hindsight, loses to a strategy picked after a single earlier problem."
    **New:** "**For fresh problems from a stable world, a strategy fitted to the world's usual weights beats the winners of the present problem.** The best record finds exactly that strategy (in 20 of 20 worlds the same as the optimum for the average weights). On all present problems, without the filter for many ties: winner with most slack .045, best record after 1, 3 and 10 earlier problems .063, .027 and .017. So after one earlier problem the present winner is still the better choice, from three on it is not."
35. **Old (section 5):** "**For the conjecture:** the transferable thing here was neither the answer nor the optimal strategy, but robustness against the *kind* of change the world makes."
    **New:** "the transferable thing here was one constant of the world: which positions usually weigh most. The best overall record is the strategy that is optimal for the average weights. It is not robust: when the weights reverse it loses almost as much as a random winner."
36. **Old (section 5):** "I would test: *what is worth keeping from a problem is determined by the family it comes from, and can be learned from few members at a cost below solving the next ones afresh.*"
    **New:** "I would test, for a generator of problems fixed and sealed beforehand: *a learner that has paid for solving m problems, for finding candidate strategies and for scoring them, solves the next M problems from the same generator at a total bill, all of this included, below that of (a) solving each afresh, (b) keeping the present winner with most slack, (c) one strategy designed for the generator's average weights estimated from the same m problems; and does not after the generator is changed without notice.* m, M, the unit of cost and the factor that counts as success are to be fixed first. It is refuted if (b) or (c) does as well."

37. **Section 4, add once:** "Only present problems with 8 to 300 tied winners were used, 200 of 1,878 drawn. T4 set its random numbers back to those that built the earlier problems; one of its 200 present problems is therefore a copy of an earlier one."
38. **Old (`IDEAS-LEDGER.md`, and the added note at the end of `research/ideas/WHICH_OPTIMA_TRANSFER.md` in similar words):** "For fresh problems the best record across problems beats every present winner; for variants of the present problem it does not."
    **New:** "For fresh problems from a stable world the best record across problems beats the present winners from about three earlier problems on, and it is simply the strategy fitted to the world's average weights; for variants of the present problem it is about equal to the winner with most slack."
39. **Old (`research/designs/HRLR_LOOP_V1.md`):** "for variants keep the winner with most slack, for fresh problems the best record across problems; experience harms when the world reverses"
    **New:** "in one toy: for variants the winner with most slack is about as good as the best record, for fresh problems the best record wins from about three problems on, and is the strategy fitted to the average weights; experience harms when the world reverses"

### `research/designs/LONG_TERM_MAP.md` (written during this review)
40. **Old:** "16.4 bits of description on the 80 physics formulas that need a search, 14.5 on all 120, when supplied (not tries, tests not charged)"
    **New:** "16.4 bits of description on the 80 physics formulas that need a search (13.7 for a learner that knows which variables its problem has), 14.5 on all 120, when supplied (not tries, tests not charged)"
41. **Old:** "toy: three covering strategies lose .003 against .013 for the three best ones"
    **New:** "toy: if on each later problem the best of three may be used at no charge, three covering strategies lose .003 against .012 for the three best ones (difference .009 [.007, .011] over 20 worlds)"
42. **Old:** "But for variants of a known problem the present winner with most slack is as good."
    **New:** "But for variants of a known problem the present winner with most slack is about as good (.004 [.001, .008] worse than the best record after 30 or more problems, better after one or three)."

Entries 23 and 39 concern `HRLR_LOOP_V1.md`, which was withdrawn on 23 December while this review was running. They matter only if its table is quoted again. Version 3 does not repeat these claims.

## What I reran, with the numbers
|check|result|
|---|---|
|registered raw counts, natural seeds 1 to 3 and both controls|identical bit for bit|
|main numbers recomputed with my own code|1.94, 2.12, 31.9; totals .84, 1.06, 2.90; typical .91, 1.21, 3.17: agree|
|exact enumeration, two tiny grammars|243 + 13,545 and 5,989 candidates; bits agree to 10⁻¹⁴; places within .12 doublings|
|all thresholds 32 to 100%; one structure left out|control interval always contains 1; at 80% the ratio is 1.74 to 2.17|
|can the measure see links where they exist? (positive list, raw counts)|typical bill 2.82 [1.80, 4.36]: yes; registered total 1.40 [.96, 2.55]: hardly|
|declared alternative for links|2.24 [.27, 8.44]; control 2.45 [.30, 8.70]; typical .99; does not pass|
|fresh candidate sample (three pools, seven proposals), registered draws|1.90 [.28, 6.25]; control 2.18 [.32, 6.39]; no arm shifted by more than .04 doublings on average|
|near copies removed from experience|2.21 [.31, 7.98]; control 2.27 [.32, 8.48]; typical .95|
|random instead of smallest reduced form|.78, .46, .93 (three tries) against 1.97; typical 1.04, .88, .98 against .90|
|stored answers counted; parts normalised in two ways|store, copies allowed, typical 1.10 [.88, 1.55] (was 1.50), unfamiliar .80 [.71, .90] (was 1); contents/parts .10 [.04, 1.93] or .92 [.57, 3.31], typical .74 [.52, 1.04] (was .69)|
|the 16.4 bits|16.4 reproduced; 13.7 given the variables; 19.9 instead of 18.9 bits after reduction for an average valid form|
|first ten formulas of the sequences|mean of ratios 4.77, median 1.01, summed .86|
|equal functions counted once (sin·cos, tanh, sin⁻⁴)|**3.50 [.32, 6.67]**, control 4.02 [.38, 6.90], typical .97 [.62, 1.50]|
|all present problems instead of the tied 11%, 10 worlds|slack .045; record after 1, 3, 10: .063, .027, .017|
|T4 repeated in 20 independent worlds|all signs hold under the filter for many ties; see section 4|
|T1 to T4 rerun in a scratch copy|all four outputs identical to the committed files|
|T4 as published, copies among present problems|1 of 200; 1,878 drawn for 200 used|

## What I could not check
- That no natural score was looked at before the amendment, beyond what git, file times and time stamps show.
- Places above about 10⁵, for any arm: too few samples.
- Whether other definitions of links pass (neighbours, links between variables, more than 50 formulas). I allowed myself one alternative.
- The reduction for noisy data, and whether the 120 formulas in the list are transcribed correctly from their source.
- Their checker for the transfer note was not rerun; I read its saved output and checked its claims by hand and through T1 and T2.
- A concurrent file `experiments/x17/own_check.py` appeared in the repository during the review; I read only its first lines and used nothing from it.

## Appendix: scripts
All were run with `nice -n 19`, one thread, in a scratch copy of the repository (`experiments/x17`, `experiments/transfer`, `experiments/pairs`, `results/X17/gateA`, the text list, and copies of the candidate pools). Nothing was written into the repository except this file.

### `a1.py`
```python
# independent recomputation from the raw counts; own code
import pickle, glob, math, numpy as np, sys
from collections import defaultdict
sys.path.insert(0,'experiments/x17'); sys.argv=['x']; import gate_a as g
def load(pat, mode='unfamiliar'):
    R=[]
    for f in sorted(glob.glob(f'results/X17/gateA/{pat}')): R+=pickle.load(open(f,'rb'))[mode]
    return R
def table(R, core):
    d=defaultdict(lambda: defaultdict(list))
    for n,o in R:
        for a,v in o.items(): d[core[n]][a].append(v)
    C=sorted(d); A=list(R[0][1]); 
    lp={a:np.array([np.mean([math.log(v[0]) for v in d[c][a]]) for c in C]) for a in A}
    tot={a:np.array([np.mean([min(v[0],1e6) for v in d[c][a]]) for c in C]) for a in A}
    lt={a:np.array([np.mean([math.log(min(v[0],1e6)) for v in d[c][a]]) for c in C]) for a in A}
    return C,lp,tot,lt
def bk(v,k): s=np.sort(v); return np.minimum(v,s[k-1]).mean()
if __name__=='__main__':
    for kind,pat in (('nat','run_nat_50_s*.pkl'),('pos','run_pos_50.pkl'),('neg','run_neg_50.pkl')):
        core={x[0]:repr(g.core(x[1])) for x in g.the_list(kind)}
        C,lp,tot,lt=table(load(pat),core); n=len(C); P={a:np.exp(lp[a]) for a in lp}
        print(kind,n,'structures'); 
        k80=math.ceil(.8*n)
        r=np.random.default_rng(11); I=r.integers(0,n,(4000,n))
        for a,b in (('none','contents'),('contents','links'),('re-dealt links','links')):
            x=[bk(P[a][i],k80)/bk(P[b][i],k80) for i in I]; print('  ',a,'/',b,'main %.2f [%.2f,%.2f]'%(bk(P[a],k80)/bk(P[b],k80),*np.quantile(x,[.025,.975])),'total %.2f'%(tot[a].mean()/tot[b].mean()),'typical %.2f'%math.exp((lt[a]-lt[b]).mean()))
        print('   k: contents/links , redealt/links [95%] for every threshold')
        row=[]
        for k in range(math.ceil(.3*n),n+1):
            x=np.array([bk(P['re-dealt links'][i],k)/bk(P['links'][i],k) for i in I[:1000]]); y=np.array([bk(P['contents'][i],k)/bk(P['links'][i],k) for i in I[:1000]])
            row.append(f"{k/n:.0%}:{bk(P['contents'],k)/bk(P['links'],k):.2f}[{np.quantile(y,.025):.2f},{np.quantile(y,.975):.2f}]|{bk(P['re-dealt links'],k)/bk(P['links'],k):.2f}[{np.quantile(x,.025):.2f},{np.quantile(x,.975):.2f}]")
        print('   '+'\n   '.join(row))
        # leave one structure out
        J=[np.delete(np.arange(n),i) for i in range(n)]; k=math.ceil(.8*(n-1)); L=[bk(P['contents'][j],k)/bk(P['links'][j],k) for j in J]; print('   leave one structure out, main: min %.2f max %.2f'%(min(L),max(L)))
```

### `a2.py`
```python
# per structure ratios; merging of near copies; power; sequence; from saved raw counts
import sys; sys.path.insert(0,sys.argv[1]); D=sys.argv[1]
from a1 import *; import re
nat=g.the_list('nat'); core={x[0]:repr(g.core(x[1])) for x in nat}; R=load('run_nat_50_s*.pkl')
C,lp,tot,lt=table(R,core); n=len(C); num={c:sum(core[x[0]]==c and x[2]<3 for x in nat) for c in C}
q=(lp['contents']-lp['links'])
o=np.argsort(-q); print('structure: contents/links factor, re-dealt/links factor, places contents, links')
for i in o: print(f"  {math.exp(q[i]):8.2f} {math.exp(lp['re-dealt links'][i]-lp['links'][i]):8.2f} {math.exp(lp['contents'][i]):12,.0f} {math.exp(lp['links'][i]):12,.0f}  {num[C[i]]}  {g.show(eval(C[i]))}")
# merge near copies: (a) outer powers dropped, (b) all powers dropped
def nopow(s,top=True,allp=False):
    s=eval(s) if isinstance(s,str) else s
    if s==('hole',): return s
    if s[0]=='M': 
        rest=[]
        for a in s[1]:
            if a==('hole',): rest.append(a); continue
            rest.append((nopow(a[0],False,allp), '1' if (top or allp) else a[1]))
        return ('M',tuple(sorted(rest,key=repr)))
    if s[0]=='S': return ('S',tuple(sorted((nopow(m,False,allp) for m in s[1]),key=repr)))
    if s[0]=='F': return ('F',s[1],nopow(s[2],False,allp))
    return s
for lab,ap in (('outer power dropped',False),('all powers of non-variables dropped',True)):
    M={c:repr(nopow(c,True,ap)) for c in C}; F=sorted(set(M.values())); print(lab,':',len(F),'families from',n,'structures; largest',sorted([sum(M[c]==f for c in C) for f in F],reverse=True)[:8])
    # bootstrap families, structures keep equal weight
    mem=[[i for i,c in enumerate(C) if M[c]==f] for f in F]; r=np.random.default_rng(5); P={a:np.exp(lp[a]) for a in lp}
    X=[];Y=[];T=[];TY=[]
    for _ in range(3000):
        ix=np.array(sum((mem[j] for j in r.integers(0,len(F),len(F))),[])); k=math.ceil(.8*len(ix)); X.append(bk(P['contents'][ix],k)/bk(P['links'][ix],k)); Y.append(bk(P['re-dealt links'][ix],k)/bk(P['links'][ix],k)); TY.append((lt['contents']-lt['links'])[ix].mean()); T.append(tot['contents'][ix].mean()/tot['links'][ix].mean())
    f=lambda v:'[%.2f, %.2f]'%tuple(np.quantile(v,[.025,.975])); print('   contents/links main',f(X),' redealt/links main',f(Y),' typical',f(np.exp(TY)),' total',f(T))
    # families weighted equally
    fam={a:np.exp(np.array([lp[a][m].mean() for m in mem])) for a in lp}; k=math.ceil(.8*len(F)); print('   families of equal weight: main contents/links %.2f, redealt/links %.2f; typical %.2f'%(bk(fam['contents'],k)/bk(fam['links'],k),bk(fam['re-dealt links'],k)/bk(fam['links'],k),np.exp(np.mean([q[m].mean() for m in mem]))))
print('spread of log2 ratio per structure %.2f'%(q/np.log(2)).std(ddof=1), 'se typical (doublings) %.2f'%((q/np.log(2)).std(ddof=1)/n**.5))
r=np.random.default_rng(1); I=r.integers(0,n,(4000,n)); P={a:np.exp(lp[a]) for a in lp}; k=33
b=np.log2([bk(P['contents'][i],k)/bk(P['links'][i],k) for i in I]); print('sd of log2 main ratio over structures %.2f doublings; structures for 80%% power at a true halving: typical %.0f, main %.0f'%(b.std(),((1.96+.84)*(q/np.log(2)).std(ddof=1))**2, n*((1.96+.84)*b.std())**2))
```

### `a3.py`
```python
# sequence: what the "4.8 times" is
import pickle,glob,numpy as np
Z=[pickle.load(open(f,'rb')) for f in sorted(glob.glob('results/X17/gateA/seq_*.pkl'))]
B={a:np.concatenate([z[0][a] for z in Z]) for a in Z[0][0]}; new=np.concatenate([z[1] for z in Z])
for a in ('contents','links','re-dealt links','parts','tests'):
    for t in (10,20,40,78):
        x=B[a][:,:t].sum(1)/B['none'][:,:t].sum(1); print(a,t,'mean of ratios %.2f, median %.2f, ratio of totals %.2f, orders dearer than none %d of 20'%(x.mean(),np.median(x),B[a][:,:t].sum()/B['none'][:,:t].sum(),(x>1).sum()), ' sorted', np.round(np.sort(x),2)[-4:])
n=78
for a in ('none','contents','links'):
    print(a,'new structures typical by quarter',[round(2**np.mean(np.log2(B[a][:,u:u+n//4][new[:,u:u+n//4]]))) for u in range(0,n-3,n//4)],'count of new',[int(new[:,u:u+n//4].sum()) for u in range(0,n-3,n//4)])
# side by side sum
for a in B:
    if a!='none': s=np.minimum(np.minimum(2*B[a],2*B['none']),1e6); print(a,'side by side %.2f'%(s.sum(1)/B['none'].sum(1)).mean())
```

### `diag.py`
```python
# what do the likelihood strengths do? which strengths are chosen; one level against two at the root
import sys; sys.path.insert(0,'experiments/x17'); sys.argv=['x']; from gate_a import *; import time
def strengths(E,base):
    o={}
    for kd,b in base.items():
        A,B=defaultdict(lambda:np.zeros(len(b))),defaultdict(lambda:np.zeros(len(b)))
        for q,cx,v,k in E:
            if q==kd: A[par(cx)][IDX[kd][v]]+=k; B[cx][IDX[kd][v]]+=k
        G=GRID+(128,256,1024,1e4,1e6)
        L1={a:sum(dm(c,a*b) for c in A.values()) for a in G}; a1=max(GRID,key=L1.get); t1={x:(c+a1*b)/(c.sum()+a1) for x,c in A.items()}
        L2={a:sum(dm(c,a*t1[par(x)]) for x,c in B.items()) for a in G}; o[kd]=(a1,max(G,key=L1.get),max(GRID,key=L2.get),max(G,key=L2.get),{x:c.sum() for x,c in A.items()})
    return o
for kind in ('nat','neg','pos'):
    L=the_list(kind); b=Bank(); ev_=[events(b,x[1])[0] for x in L if x[2]<3]; r=np.random.default_rng(0); S=[]; miss=[]
    for _ in range(40):
        ex=r.choice(len(ev_),50,False); E=sum((ev_[j] for j in ex),[]); c=contents(E); S.append(strengths(E,c)); th=links(E,c)
        # probability at the root of an event never seen at the root but seen elsewhere, relative to contents and to a single level
        cr=np.zeros(len(TPs)); [cr.__setitem__(tI[v],cr[tI[v]]+k) for q,cx,v,k in E if q=='T' and cx=='root']; un=cr==0; a1=S[-1]['T'][0]; one=(cr+a1*c['T'])/(cr.sum()+a1); two=th['T'](['root'])[0]; miss.append((c['T'][un].sum(),one[un].sum(),two[un].sum()))
    print(kind,'events at root / inside per 50 formulas',{k:round(np.mean([s['T'][4].get(k,0) for s in S]),1) for k in ('root','S','sin','cos','exp')})
    for kd in 'KTS': print('  ',kd,'a1 in grid',Counter(s[kd][0] for s in S).most_common(4),'| a1 wide',Counter(s[kd][1] for s in S).most_common(4),'| a2 in grid',Counter(s[kd][2] for s in S).most_common(4),'| a2 wide',Counter(s[kd][3] for s in S).most_common(4))
    print('   mass at the root on (type,power) never seen at the root: contents %.3f, one level %.3f, as coded %.3f'%tuple(np.mean(miss,0)))
```

### `tiny.py`
```python
# exact enumeration of every candidate of a tiny grammar, own probabilities, against the repository's sampled places
import sys, os, math, itertools, time, re
from collections import Counter, defaultdict
D=sys.argv[1]; MODE=sys.argv[2]; os.environ['X17_SCRATCH']=D+'/tiny/'+MODE; os.makedirs(D+'/tiny/'+MODE,exist_ok=True)
sys.path.insert(0,'experiments/x17'); src=open('experiments/x17/gate_a.py').read(); src=src[:src.index("if __name__ == '__main__'")]
CFG=dict(A=dict(TY=['v','S','sin'],PO=['1','-1','2'],KS=[1,2],SH=[(1,1),(2,0),(2,1)],LIM=0),B=dict(TY=['v','S','sin'],PO=['1','-1'],KS=[1,2],SH=[(1,1)],LIM=1))[MODE]
src=re.sub(r"^TY = .*$",lambda m:f"TY = {CFG['TY']}; PO = {CFG['PO']}; TPs = [(t, p) for t in TY for p in PO]",src,flags=re.M)
src=src.replace("bT = np.array([.5, 1 / 6] + [1 / 24] * 8)","bT = np.array([.5, .25, .25])").replace("KS = [1, 2, 3, 4, 5]; bK = .5 ** np.arange(1, 6)",f"KS = {CFG['KS']}; bK = .5 ** np.arange(1, len(KS) + 1)").replace("SH = [(m, c) for m in (1, 2, 3, 4) for c in (0, 1) if m + c >= 2]",f"SH = {CFG['SH']}").replace("depth > 3",f"depth > {CFG['LIM']}")
sys.argv=['x']; G={'__name__':'tiny'}; exec(compile(src,'tiny','exec'),G); np=G['np']; g=type('g',(),G)
assert G['KS']==CFG['KS'] and G['SH']==CFG['SH'] and len(G['B0']['T'])==len(CFG['TY'])*len(CFG['PO'])
# ---------- own enumeration of legal trees
rk=lambda x: repr(x)
def prods(n,d,memo={}):
    if (n,d) in memo: return memo[n,d]
    F=[(('v',i),p) for i in range(n) for p in CFG['PO']]
    if d>0:
        sub=prods(n,d-1)
        for t in sub:
            for p in CFG['PO']: F.append((('F','sin',t),p))
        for m,c in CFG['SH']:
            for ts in itertools.combinations_with_replacement(sub,m):
                a=('S',tuple(sorted(ts+((('M',()),) if c else ()),key=rk)))
                for p in CFG['PO']: F.append((a,p))
    out=[('M',(f,)) for f in F]
    if 2 in CFG['KS']:
        for f,h in itertools.combinations_with_replacement(F,2):
            if f[0]!=h[0] or f[0][0]!='v': out.append(('M',tuple(sorted((f,h),key=rk))))
    r=np.random.default_rng(0); keep=[]
    for t in out:
        if common(t,r): keep.append(t)
    memo[n,d]=keep; return keep
def num(t,r): # put random numbers on a skeleton
    if t[0]=='v': return t
    if t[0]=='M': return ('M',float(r.uniform(.5,2)),tuple((num(a,r),G['Q'](p)) for a,p in t[1]))
    if t[0]=='S': return ('S',tuple(num(m,r) for m in t[1]))
    return ('F',t[1],num(t[2],r))
def common(t,r):
    try: return G['strip'](G['redo'](num(t,r)))==t
    except (ZeroDivisionError,OverflowError,ValueError,AssertionError): return False
def legal(n,d):
    r=np.random.default_rng(1); return [t for t in prods(n,d) if G['ok'](num(t,r),n,r)==t]
t0=time.time(); LEG={n:legal(n,CFG['LIM']+1) for n in ((1,2) if MODE=='A' else (1,))}; print({n:len(v) for n,v in LEG.items()},'legal candidates enumerated in %.0f s'%(time.time()-t0),flush=True)
# ---------- own probability
def mult(xs): return math.factorial(len(xs))/math.prod(math.factorial(k) for k in Counter(map(repr,xs)).values())
class PM:
    def __init__(s,th,n): s.th,s.n,s.c=th,n,{}
    def e(s,kd,cx,v):
        k=(kd,cx)
        if k not in s.c: s.c[k]=s.th[kd]([cx])[0]
        return s.c[k][G['IDX'][kd][v]]
    def P(s,m,cx='root'):
        fs=m[1]; p=s.e('K',cx,len(fs))*mult(fs)
        for a,q in fs:
            t=a[0] if a[0] in 'vS' else a[1]; p*=s.e('T',cx,(t,q))*s.f(a,(t,q))
        return p
    def f(s,a,c2):
        if a[0]=='v': return 1/s.n
        if a[0]=='F': return s.P(a[2],c2)
        ms=[m for m in a[1] if m[1]]; p=s.e('S',c2,(len(ms),int(len(ms)<len(a[1]))))*mult(ms)
        for m in ms: p*=s.P(m,c2)
        return p
if __name__=='tiny' or True:
    r=np.random.default_rng(3); L=[]
    # a list with some regularity: weights towards sin inside S
    flat=G['flat']; B0=G['B0']; 
    for n in LEG:
        T=LEG[n]; w=np.array([PM(flat(B0),n).P(t)*(4 if 'sin' in repr(t) and "'S'" in repr(t) else 1) for t in T]); 
        for j in r.choice(len(T),16 if MODE=='A' else 30,False,w**.6/(w**.6).sum()): L.append((f't{len(L)}',T[j],n,num(T[j],r)))
    G['LISTS']['nat']=L
    for sd in (1,2,3): G['pool']('nat',sd,60000)
    # every sampled candidate must be in my enumeration
    import pickle
    S={n:set(map(repr,LEG[n])) for n in LEG}; bad=0; tot=0
    for sd in (1,2,3):
        o,_=pickle.load(open(f"{G['SCR']}/pool_nat_{sd}.pkl",'rb'))
        for n in LEG: bad+=sum(repr(t) not in S[n] for t in o[n]); tot+=len(o[n])
    ex_=[repr(t) for sd in (3,) for n in LEG for t in o[n] if repr(t) not in S[n]][:3]; print(ex_)
    print('sampled candidates',tot,'not in my enumeration',bad)
    W=G['World']('nat'); rr=np.random.default_rng(5); res=defaultdict(list)
    for n in LEG: # estimated against exact number of candidates and of probability mass
        t,w,pos,m,_=W.T[n]; print('n',n,'number of candidates: exact',len(LEG[n]),'estimated from the sample %.0f'%w.sum())
    for k in range(len(W.items)):
        O=[j for j in range(len(W.items)) if W.core[j]!=W.core[k]]; ex=list(rr.choice(O,min(12,len(O)),False)); E=sum((W.ev[j][0] for j in ex),[]); c=G['contents'](E); n=W.items[k][2]
        M=dict(none=flat(B0),contents=flat(c),links=G['links'](E,c),redealt=G['links'](G['redeal'](E,rr),c))
        for nm,th in M.items():
            pm=PM(th,n); lp=np.log([pm.P(t) for t in LEG[n]]); me=math.log(pm.P(W.items[k][1])); exact=1+(lp>me+1e-9).sum()+.5*((abs(lp-me)<=1e-9).sum()-1); est,bits=W.place(k,th); res[nm].append((exact,est,-me/math.log(2)-bits))
    for nm,v in res.items():
        v=np.array(v); q=np.log2(v[:,1]/v[:,0]); big=v[:,0]>=10; print(f'{nm:9s} places {v[:,0].min():.1f} to {v[:,0].max():.0f}; log2(sampled/exact): mean {q.mean():+.3f}, mean over places>=10 {q[big].mean():+.3f}, sd {q[big].std():.3f}, largest {abs(q[big]).max():.2f}; largest difference in bits {abs(v[:,2]).max():.1e}')
```

### `tinyb.py`
```python
# exact enumeration of every candidate of a tiny grammar, own probabilities, against the repository's sampled places
import sys, os, math, itertools, time, re
from collections import Counter, defaultdict
D=sys.argv[1]; MODE=sys.argv[2]; os.environ['X17_SCRATCH']=D+'/tiny/'+MODE; os.makedirs(D+'/tiny/'+MODE,exist_ok=True)
sys.path.insert(0,'experiments/x17'); src=open('experiments/x17/gate_a.py').read(); src=src[:src.index("if __name__ == '__main__'")]
CFG=dict(A=dict(TY=['v','S','sin'],PO=['1','-1','2'],KS=[1,2],SH=[(1,1),(2,0),(2,1)],LIM=0),B=dict(TY=['v','S','sin'],PO=['1','-1'],KS=[1,2],SH=[(1,1)],LIM=1))[MODE]
src=re.sub(r"^TY = .*$",lambda m:f"TY = {CFG['TY']}; PO = {CFG['PO']}; TPs = [(t, p) for t in TY for p in PO]",src,flags=re.M)
src=src.replace("bT = np.array([.5, 1 / 6] + [1 / 24] * 8)","bT = np.array([.5, .25, .25])").replace("KS = [1, 2, 3, 4, 5]; bK = .5 ** np.arange(1, 6)",f"KS = {CFG['KS']}; bK = .5 ** np.arange(1, len(KS) + 1)").replace("SH = [(m, c) for m in (1, 2, 3, 4) for c in (0, 1) if m + c >= 2]",f"SH = {CFG['SH']}").replace("depth > 3",f"depth > {CFG['LIM']}")
sys.argv=['x']; G={'__name__':'tiny'}; exec(compile(src,'tiny','exec'),G); np=G['np']; g=type('g',(),G)
assert G['KS']==CFG['KS'] and G['SH']==CFG['SH'] and len(G['B0']['T'])==len(CFG['TY'])*len(CFG['PO'])
# ---------- own enumeration of legal trees
rk=lambda x: repr(x)
def prods(n,d,memo={}):
    if (n,d) in memo: return memo[n,d]
    F=[(('v',i),p) for i in range(n) for p in CFG['PO']]
    if d>0:
        sub=prods(n,d-1)
        for t in sub:
            for p in CFG['PO']: F.append((('F','sin',t),p))
        for m,c in CFG['SH']:
            for ts in itertools.combinations_with_replacement(sub,m):
                a=('S',tuple(sorted(ts+((('M',()),) if c else ()),key=rk)))
                for p in CFG['PO']: F.append((a,p))
    out=[('M',(f,)) for f in F]
    if 2 in CFG['KS']:
        for f,h in itertools.combinations_with_replacement(F,2):
            if f[0]!=h[0] or f[0][0]!='v': out.append(('M',tuple(sorted((f,h),key=rk))))
    r=np.random.default_rng(0); keep=[]
    for t in out:
        if common(t,r): keep.append(t)
    memo[n,d]=keep; return keep
def num(t,r): # put random numbers on a skeleton
    if t[0]=='v': return t
    if t[0]=='M': return ('M',float(r.uniform(.5,2)),tuple((num(a,r),G['Q'](p)) for a,p in t[1]))
    if t[0]=='S': return ('S',tuple(num(m,r) for m in t[1]))
    return ('F',t[1],num(t[2],r))
def common(t,r):
    try: return G['strip'](G['redo'](num(t,r)))==t
    except (ZeroDivisionError,OverflowError,ValueError,AssertionError): return False
def legal(n,d):
    r=np.random.default_rng(1); return [t for t in prods(n,d) if G['ok'](num(t,r),n,r)==t]
t0=time.time(); LEG={n:legal(n,CFG['LIM']+1) for n in ((1,2) if MODE=='A' else (1,))}; print({n:len(v) for n,v in LEG.items()},'legal candidates enumerated in %.0f s'%(time.time()-t0),flush=True)
# ---------- own probability
def mult(xs): return math.factorial(len(xs))/math.prod(math.factorial(k) for k in Counter(map(repr,xs)).values())
class PM:
    def __init__(s,th,n): s.th,s.n,s.c=th,n,{}
    def e(s,kd,cx,v):
        k=(kd,cx)
        if k not in s.c: s.c[k]=s.th[kd]([cx])[0]
        return s.c[k][G['IDX'][kd][v]]
    def P(s,m,cx='root'):
        fs=m[1]; p=s.e('K',cx,len(fs))*mult(fs)
        for a,q in fs:
            t=a[0] if a[0] in 'vS' else a[1]; p*=s.e('T',cx,(t,q))*s.f(a,(t,q))
        return p
    def f(s,a,c2):
        if a[0]=='v': return 1/s.n
        if a[0]=='F': return s.P(a[2],c2)
        ms=[m for m in a[1] if m[1]]; p=s.e('S',c2,(len(ms),int(len(ms)<len(a[1]))))*mult(ms)
        for m in ms: p*=s.P(m,c2)
        return p
if __name__=='tiny' or True:
    r=np.random.default_rng(3); L=[]
    # a list with some regularity: weights towards sin inside S
    flat=G['flat']; B0=G['B0']; 
    for n in LEG:
        T=LEG[n]; w=np.array([PM(flat(B0),n).P(t)*(4 if 'sin' in repr(t) and "'S'" in repr(t) else 1) for t in T]); 
        for j in r.choice(len(T),16 if MODE=='A' else 30,False,w**.6/(w**.6).sum()): L.append((f't{len(L)}',T[j],n,num(T[j],r)))
    G['LISTS']['nat']=L
    for sd in (1,2,3): G['pool']('nat',sd,60000)
    # every sampled candidate must be in my enumeration
    import pickle
    S={n:set(map(repr,LEG[n])) for n in LEG}; bad=0; tot=0
    for sd in (1,2,3):
        o,_=pickle.load(open(f"{G['SCR']}/pool_nat_{sd}.pkl",'rb'))
        for n in LEG: bad+=sum(repr(t) not in S[n] for t in o[n]); tot+=len(o[n])
    ex_=[repr(t) for sd in (3,) for n in LEG for t in o[n] if repr(t) not in S[n]][:3]; print(ex_)
    print('sampled candidates',tot,'not in my enumeration',bad)
    W=G['World']('nat'); rr=np.random.default_rng(5); res=defaultdict(list)
    for n in LEG: # estimated against exact number of candidates and of probability mass
        t,w,pos,m,_=W.T[n]; print('n',n,'number of candidates: exact',len(LEG[n]),'estimated from the sample %.0f'%w.sum())
    for k in range(len(W.items)):
        O=[j for j in range(len(W.items)) if W.core[j]!=W.core[k]]; ex=list(rr.choice(O,min(12,len(O)),False)); E=sum((W.ev[j][0] for j in ex),[]); c=G['contents'](E); n=W.items[k][2]
        M=dict(none=flat(B0),contents=flat(c),links=G['links'](E,c),redealt=G['links'](G['redeal'](E,rr),c))
        for nm,th in M.items():
            pm=PM(th,n); lp=np.log([pm.P(t) for t in LEG[n]]); me=math.log(pm.P(W.items[k][1])); exact=1+(lp>me+1e-9).sum()+.5*((abs(lp-me)<=1e-9).sum()-1); est,bits=W.place(k,th); res[nm].append((exact,est,-me/math.log(2)-bits))
    for nm,v in res.items():
        v=np.array(v); q=np.log2(v[:,1]/v[:,0]); big=v[:,0]>=10; print(f'{nm:9s} places {v[:,0].min():.1f} to {v[:,0].max():.0f}; log2(sampled/exact): mean {q.mean():+.3f}, mean over places>=10 {q[big].mean():+.3f}, sd {q[big].std():.3f}, largest {abs(q[big]).max():.2f}; largest difference in bits {abs(v[:,2]).max():.1e}')
    # tail check: exact number of candidates against the estimate, by proposal density
    t,w,pos,m,_=W.T[1]; mo=G['models_for_pool']('nat'); T1=LEG[1]; q=np.mean([[PM(th,1).P(x) for x in T1] for th in mo.values()],0) if False else None
    pms=[PM(th,1) for th in mo.values()]; q=np.array([np.mean([p.P(x) for p in pms]) for x in T1]); key={repr(x):i for i,x in enumerate(T1)}
    ks=[]; o_=[]; 
    for sd in (1,2,3): o_+=pickle.load(open(f"{G['SCR']}/pool_nat_{sd}.pkl",'rb'))[0][1]
    N=90000; cn=Counter(key[repr(x)] for x in o_); lq=np.array([math.log10(q[i]) for i in range(len(T1))])
    print('sum of my q over legal',q.sum(),'share of draws that were legal',len(o_)/N)
    for lo,hi in ((-3,0),(-4,-3),(-5,-4),(-6,-5),(-7,-6),(-20,-7)):
        s=[i for i in range(len(T1)) if lo<=lq[i]<hi]; print(f'proposal density 1e{lo} to 1e{hi}: exact number {len(s)}, estimated {sum(cn[i]/N/q[i] for i in s):.0f}, distinct sampled {sum(cn[i]>0 for i in s)}')
```

### `alt.py`
```python
# the ONE declared alternative for links, with the registered arm on the same draws. usage: alt.py KIND SEED DRAWS
import sys, time; KIND,SEED,DR=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); OUT=sys.argv[4]
sys.path.insert(0,'experiments/x17'); sys.argv=['x']; from gate_a import *
GR=[.5*2**i for i in range(12)]+[np.inf]
def links1(Ej):   # Ej: list of event lists, one per experienced formula
    E=sum(Ej,[]); base=contents(E); out={}; pick={}
    for kd,b in base.items():
        cx=sorted({par(e[1]) for e in E if e[0]==kd},key=str); ci={c:i for i,c in enumerate(cx)}; N=np.zeros((len(Ej),len(cx),len(b)))
        for j,Q_ in enumerate(Ej):
            for q,c,v,k in Q_:
                if q==kd: N[j,ci[par(c)],IDX[kd][v]]+=k
        A=N.sum(0); tot=A.sum(0)
        # contents without formula j, same recipe with the strength found on all of them
        def cont(c):
            b0=B0[kd]
            if kd=='T': C=c.reshape(len(TY),-1); t=(C.sum(1)+2*bT)/(C.sum()+2); p=(C.sum(0)+2*bP)/(C.sum()+2); b0=np.outer(t,p).ravel()
            return b0,c
        b0,c0=cont(tot); aa=max(GRID,key=lambda a:dm(c0,a*b0)); BJ=[]
        for j in range(len(Ej)): b0,c=cont(tot-N[j].sum(0)); BJ.append((c+aa*b0)/(c.sum()+aa))
        BJ=np.array(BJ); LO=A[None]-N; n=LO.sum(2,keepdims=True); ll={}
        for a in GR:
            P=np.broadcast_to(BJ[:,None],LO.shape) if a==np.inf else (LO+a*BJ[:,None])/(n+a); ll[a]=(N*np.log(P)).sum()
        a=max(GR,key=ll.get); pick[kd]=a
        out[kd]=(lambda q,A=A,ci=ci,a=a,b=b: np.array([b if (a==np.inf or par(x) not in ci) else (A[ci[par(x)]]+a*b)/(A[ci[par(x)]].sum()+a) for x in q]))
    return out,base,pick
def redeal1(Ej,r):
    flat_=[(j,i,e) for j,Q_ in enumerate(Ej) for i,e in enumerate(Q_)]; O=[list(Q_) for Q_ in Ej]
    for kd in B0:
        L=[x for x in flat_ if x[2][0]==kd]; q=r.permutation(len(L))
        for s,(j,i,e) in zip(q,L): O[j][i]=(kd,L[s][2][1],e[2],e[3])
    return O
W=World(KIND); r=np.random.default_rng(1000+SEED); res=[]; PK=defaultdict(Counter); t0=time.time()
for k in range(len(W.items)):
    O=[j for j in range(len(W.items)) if W.core[j]!=W.core[k]]
    for _ in range(DR):
        ex=list(r.choice(O,min(50,len(O)),False)); Ej=[W.ev[j][0] for j in ex]; E=sum(Ej,[]); c=contents(E)
        th,_b,pk=links1(Ej); [PK[kd].update([a]) for kd,a in pk.items()]; tr,_,_=links1(redeal1(Ej,r))
        res.append((W.items[k][0],{'contents':W.place(k,flat(c)),'links':W.place(k,links(E,c)),'re-dealt links':W.place(k,links(redeal(E,r),c)),'links1':W.place(k,th),'re-dealt links1':W.place(k,tr)}))
pickle.dump(res,open(f'{OUT}/alt_{KIND}_{SEED}.pkl','wb')); print(KIND,SEED,len(res),'cases, %.0f s'%(time.time()-t0),{k:v.most_common(5) for k,v in PK.items()})
```

### `altrep.py`
```python
import sys; sys.path.insert(0,sys.argv[1]); OUT=sys.argv[2]; TAG=sys.argv[3] if len(sys.argv)>3 else 'alt'
from a1 import *
def rep(kind,R,pairs):
    core={x[0]:repr(g.core(x[1])) for x in g.the_list(kind)}; C,lp,tot,lt=table(R,core); n=len(C); P={a:np.exp(lp[a]) for a in lp}; r=np.random.default_rng(0); I=r.integers(0,n,(3000,n)); k=math.ceil(.8*n); ci=lambda f:'[%.2f, %.2f]'%tuple(np.quantile([f(i) for i in I],[.025,.975]))
    print(kind,len(R),'cases',n,'structures; bills at 80%:',{a:round(bk(P[a],k)) for a in P})
    for a,b in pairs:
        f=lambda i:bk(P[a][i],k)/bk(P[b][i],k); t=lambda i:tot[a][i].mean()/tot[b][i].mean(); y=lambda i:math.exp((lt[a]-lt[b])[i].mean()); z=np.arange(n)
        print(f'  {a} / {b}: main {f(z):.2f} {ci(f)}  total {t(z):.2f} {ci(t)}  typical {y(z):.2f} {ci(y)}')
    print('  thresholds 60,70,75,80,85,90%: contents/links1',[round(bk(P['contents'],math.ceil(q*n))/bk(P['links1'],math.ceil(q*n)),2) for q in (.6,.7,.75,.8,.85,.9)] if 'links1' in P else '')
if __name__=='__main__':
    PR=[('contents','links'),('re-dealt links','links'),('contents','links1'),('re-dealt links1','links1'),('links','links1')]
    for kind in ('nat','pos','neg'): rep(kind,sum((pickle.load(open(f,'rb')) for f in sorted(glob.glob(f'{OUT}/{TAG}_{kind}_*.pkl'))),[]),PR)
```

### `fix.py`
```python
# registered draws repeated exactly; then the parts arm normalised and the store arm counted with the other stored answers. usage fix.py KIND SEED DRAWS MODE OUT
import sys; KIND,SEED,DR,MODE,OUT=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],sys.argv[5]
import warnings; warnings.filterwarnings('ignore')
sys.path.insert(0,'experiments/x17'); src=open('experiments/x17/gate_a.py').read(); src=src[:src.index("if __name__ == '__main__'")]
if 'parts' in MODE:   # with probability phi a factor is a stored part, otherwise it is drawn from contents: variables pay log(1-phi) as well
    a="            P[r_] = e @ l + c @ P + s.fc[r_] - s.fv[r_] * ln\n"; assert src.count(a)==1; src=src.replace(a,a+"            if parts is not None: P[r_] += s.fv[r_] * math.log1p(-parts[0])\n")
    a="        return s.RE @ l + s.RC @ P + s.rc - s.rv * ln\n"; assert src.count(a)==1; src=src.replace(a,"        return s.RE @ l + s.RC @ P + s.rc - s.rv * ln + (s.rv * math.log1p(-parts[0]) if parts is not None else 0)\n")
    # a hole with several different variables can be written in several orders
    a="H = np.array([sum(math.log(pv[PO.index(v)]) if q == 'PV' else math.log(kv[kI[v]]) for q, v in h[1]) for h in b.hol])"; assert src.count(a)==1; src=src.replace(a,"H = np.array([sum(math.log(pv[PO.index(v)]) if q == 'PV' else math.log(kv[kI[v]]) + math.lgamma(v + 1) for q, v in h[1]) for h in b.hol])")
if MODE=='mild':   # other reading: phi is the share of stored parts among NON-variable factors, so parts together get phi * (1 - P(variable))
    a="math.log(phi) + np.log(w[k])"; assert src.count(a)==1; src=src.replace(a,"math.log(phi * (1 - float(np.exp(T1V)))) + np.log(w[k])")
    a="P = np.zeros(len(s.b.f)); ln = math.log(n)"; assert src.count(a)==1; src=src.replace(a,a+"; T1V = math.log(th['T'](['root'])[0][:len(PO)].sum())")
if 'store' in MODE:   # every stored answer with the right number of variables is tried where its own probability puts it
    a="        if store is not None:"; i=src.index(a); j=src.index("\n",i); 
    src=src[:i]+"""        extra = 0
        if store is not None:
            rho, forms = store; lp = lp + math.log1p(-rho); q = forms.get(s.form[k], 0.); base = lp.copy()
            if q: lp[pos[k]] = np.logaddexp(lp[pos[k]], math.log(rho * q))
            seen = set()
            for kk in pos:
                f = s.form[kk]
                if f in seen or f == s.form[k] or not forms.get(f): continue
                seen.add(f); v = np.logaddexp(base[pos[kk]], math.log(rho * forms[f]))
                if base[pos[kk]] - lp[pos[k]] <= 1e-9 and v - lp[pos[k]] > 1e-9: extra += 1
                elif base[pos[kk]] - lp[pos[k]] <= 1e-9 and abs(v - lp[pos[k]]) <= 1e-9: extra += .5"""+src[j:]
    src=src.replace("return 1 + w[d > 1e-9].sum()","return 1 + extra + w[d > 1e-9].sum()")
G={'__name__':'g'}; exec(compile(src,'g','exec'),G); import pickle
W,res=G['main'](KIND,DR,50,SEED); res['hind']=G['hindsight'](W,G['np'].random.default_rng(3))
o={m:[(W.items[k][0],{x:tuple(map(float,y)) for x,y in v.items()}) for k,v in R] for m,R in res.items()}
pickle.dump(o,open(f'{OUT}/fix_{MODE}_{KIND}_{SEED}.pkl','wb'))
if MODE=='same':
    f=f'results/X17/gateA/run_{KIND}_50'+(f'_s{SEED}' if KIND=='nat' else '')+'.pkl'; q=pickle.load(open(f,'rb')); mx=0
    for m in q:
        for (n1,a),(n2,b) in zip(q[m],o[m if m in o else 'hind']): assert n1==n2; mx=max(mx,max(abs(G['math'].log(a[x][0]/b[x][0])) for x in a))
    print(KIND,SEED,'registered raw counts reproduced; largest |log ratio| %.1e'%mx)
```

### `fixrep.py`
```python
import sys; sys.path.insert(0,sys.argv[1]); OUT=sys.argv[2]; AR=list(sys.argv)
from a1 import *
TAGS=AR[3].split(',') if len(AR)>3 else ('same','parts_store')
for kind,pat in ((('nat','nat_*'),('pos','pos_0'),('neg','neg_0')) if len(AR)<4 else (('nat','nat_*'),)):
    core={x[0]:repr(g.core(x[1])) for x in g.the_list(kind)}
    for mode in ('unfamiliar','as it comes','hind'):
        for tag in TAGS:
            R=sum((pickle.load(open(f,'rb'))[mode] for f in sorted(glob.glob(f'{OUT}/fix_{tag}_{pat}.pkl'))[:1 if mode=='hind' else 9]),[]); C,lp,tot,lt=table(R,core); n=len(C); P={a:np.exp(lp[a]) for a in lp}; r=np.random.default_rng(0); I=r.integers(0,n,(2000,n)); k=math.ceil(.8*n); s=[]
            for a,b in (('contents','parts'),('random parts','parts'),('contents','store of answers')):
                f=lambda i:bk(P[a][i],k)/bk(P[b][i],k); y=lambda i:math.exp((lt[a]-lt[b])[i].mean()); z=np.arange(n); s.append(f"{a}/{b} main {f(z):.2f} [{np.quantile([f(i) for i in I],.025):.2f}, {np.quantile([f(i) for i in I],.975):.2f}] total {tot[a].mean()/tot[b].mean():.2f} typical {y(z):.2f} [{np.quantile([y(i) for i in I],.025):.2f}, {np.quantile([y(i) for i in I],.975):.2f}]")
            print(kind,mode,tag,'|',' | '.join(s))
```

### `mech.py`
```python
# when do links hurt? count, for each structure, the events of its formulas never seen in that place among formulas of other structures (all others as experience)
import sys; sys.path.insert(0,sys.argv[1]); OUT=sys.argv[2]
from a1 import *
for kind,pat in (('nat','run_nat_50_s*.pkl'),('neg','run_neg_50.pkl')):
    L=[x for x in g.the_list(kind) if x[2]<3]; core={x[0]:repr(g.core(x[1])) for x in L}; b=g.Bank(); ev={x[0]:g.events(b,x[1])[0] for x in L}; C,lp,tot,lt=table(load(pat),core); q={c:(lp['contents'][i]-lp['links'][i])/math.log(2) for i,c in enumerate(C)}; rows=[]
    for c in C:
        S=set(); T=set()
        for n in ev:
            if core[n]!=c:
                for e in ev[n]:
                    if e[0]=='T': S.add((g.par(e[1]),e[2])); T.add(e[2])
        un=[]; ne=[]
        for n in ev:
            if core[n]==c: es=[e for e in ev[n] if e[0]=='T']; un.append(sum((g.par(e[1]),e[2]) not in S and e[2] in T for e in es)); ne.append(sum(e[2] not in T for e in es))
        rows.append((q[c],np.mean(un),np.mean(ne),g.show(eval(c))))
    rows.sort(); A=np.array([[x[0],x[1],x[2]] for x in rows]); z=A[:,1]+A[:,2]==0
    print(kind,'structures with every (thing, power) already seen in its place:',z.sum(),'mean doublings links save %.2f, share at least 3 times dearer %.0f%%, cheaper %.0f%%'%(A[z,0].mean(),100*(A[z,0]<-math.log2(3)).mean(),100*(A[z,0]>math.log2(3)).mean()),'| with something new in its place:',(~z).sum(),'%.2f, dearer %.0f%%, cheaper %.0f%%'%(A[~z,0].mean(),100*(A[~z,0]<-math.log2(3)).mean(),100*(A[~z,0]>math.log2(3)).mean()))
    if kind=='nat': [print('   %.2f doublings; known things in a new place %.1f, new things %.1f  %s'%x) for x in rows]
    r=np.random.default_rng(0); 
    if kind=='nat': print('   leave one out by eye rule: correlation of saving with number of unseen %.2f'%np.corrcoef(A[:,0],A[:,1]+A[:,2])[0,1])
# how much of the spread is there with the one-level links, same draws
R=sum((pickle.load(open(f,'rb')) for f in sorted(glob.glob(f'{OUT}/alt_nat_*.pkl'))),[]); core={x[0]:repr(g.core(x[1])) for x in g.the_list('nat')}; C,lp,tot,lt=table(R,core)
for a in ('links','links1','re-dealt links','re-dealt links1'): x=(lp['contents']-lp[a])/math.log(2); print(a,'at least 3x cheaper %.0f%%, dearer %.0f%%, sd %.1f'%(100*(x>math.log2(3)).mean(),100*(x<-math.log2(3)).mean(),x.std()))
R=sum((pickle.load(open(f,'rb')) for f in sorted(glob.glob(f'{OUT}/alt_neg_*.pkl'))),[]); core={x[0]:repr(g.core(x[1])) for x in g.the_list('neg')}; C,lp,tot,lt=table(R,core)
for a in ('links','links1'): x=(lp['contents']-lp[a])/math.log(2); print('neg',a,'at least 3x cheaper %.0f%%, dearer %.0f%%, sd %.1f'%(100*(x>math.log2(3)).mean(),100*(x<-math.log2(3)).mean(),x.std()))
```

### `fair.py`
```python
# is any arm favoured by the proposal? 1) relative standard error of each sampled place per arm; 2) fresh pool, broader proposal that contains the re-dealt, one-level and flattened models; same registered draws
import sys,os; STEP,D=sys.argv[1],sys.argv[2]; import warnings; warnings.filterwarnings('ignore')
NEW=D+'/pools_new'; os.makedirs(NEW,exist_ok=True)
if STEP in('pool','new'): os.environ['X17_SCRATCH']=NEW
sys.path.insert(0,'experiments/x17'); src=open('experiments/x17/gate_a.py').read(); src=src[:src.index("if __name__ == '__main__'")]
if STEP in('pool','new'):
    assert src.count('nm[i % 4]')==1 and src.count('- math.log(4); s.T[n]')==1
    src=src.replace('nm[i % 4]','nm[i % len(nm)]').replace('- math.log(4); s.T[n]','- math.log(len(mo)); s.T[n]')
    a="return dict(none=flat(B0), contents=flat(c), links=links(E, c), mid=flat(u))"; assert src.count(a)==1
    src=src.replace(a,"rr = np.random.default_rng(909); hot = {k: v ** .6 / (v ** .6).sum() for k, v in c.items()}; return dict(none=flat(B0), contents=flat(c), links=links(E, c), mid=flat(u), rd1=links(redeal(E, rr), c), rd2=links(redeal(E, rr), c), hot=flat(hot))")
if STEP=='old':
    a="return 1 + w[d > 1e-9].sum()"; assert src.count(a)==1; src=src.replace(a,"SE.append(math.sqrt((w[d > 1e-9] ** 2 / CNT[n][d > 1e-9]).sum()) / (1 + w[d > 1e-9].sum())); return 1 + w[d > 1e-9].sum()")
G={'__name__':'g','SE':[],'CNT':{}}; exec(compile(src,'g','exec'),G); import pickle,glob; np=G['np']; from collections import Counter
if STEP=='pool': G['pool']('nat',int(sys.argv[3]),int(sys.argv[4])); sys.exit()
seeds=(1,2,3)
if STEP=='old':
    P=[pickle.load(open(f,'rb')) for f in sorted(glob.glob(f"{G['SCR']}/pool_nat_*.pkl"))]
    for n in (1,2):
        tr=[t for o,_ in P for t in o[n]]; cnt=Counter(map(repr,tr)); U={}; [U.setdefault(repr(t),1) for t in tr]; G['CNT'][n]=np.array([cnt[k] for k in U],float)
    W,res=G['main']('nat',1,50,1); se=np.array(G['SE']); A=['none','contents','links','re-dealt links','parts','random parts','tests','re-dealt tests','store']; se=se.reshape(-1,9); pl=np.array([[v[0] for v in o.values()] for m in ('unfamiliar','as it comes') for k,o in res[m]]) if False else None
    print('relative standard error of a sampled place (one draw, both modes), median / 90% / largest:'); [print(f'  {a:16s} {np.median(se[:,i]):.3f} {np.quantile(se[:,i],.9):.3f} {se[:,i].max():.3f}') for i,a in enumerate(A)]
if STEP=='new':
    s=int(sys.argv[3]); W,res=G['main']('nat',4,50,s); o={m:[(W.items[k][0],{x:tuple(map(float,y)) for x,y in v.items()}) for k,v in R] for m,R in res.items()}; pickle.dump(o,open(f'{D}/out/new_nat_{s}.pkl','wb')); print(s,{n:W.T[n][3] for n in (1,2)})
```

### `fairrep.py`
```python
import sys; sys.path.insert(0,sys.argv[1]); OUT=sys.argv[2]
from a1 import *
core={x[0]:repr(g.core(x[1])) for x in g.the_list('nat')}
for mode in ('unfamiliar','as it comes'):
    N=sum((pickle.load(open(f,'rb'))[mode] for f in sorted(glob.glob(f'{OUT}/new_nat_*.pkl'))),[]); O=load('run_nat_50_s*.pkl',mode); assert [x[0] for x in N]==[x[0] for x in O]
    for a in N[0][1]:
        x=np.array([math.log2(p[1][a][0]/q[1][a][0]) for p,q in zip(N,O)]); pl=np.array([q[1][a][0] for q in O]); print(mode,f'{a:17s} log2(fresh pool/registered pool): mean {x.mean():+.3f}, places below 1e5 {x[pl<1e5].mean():+.3f} sd {x[pl<1e5].std():.2f}; above {x[pl>=1e5].mean():+.3f} sd {x[pl>=1e5].std():.2f}')
    C,lp,tot,lt=table(N,core); n=len(C); P={a:np.exp(lp[a]) for a in lp}; r=np.random.default_rng(0); I=r.integers(0,n,(2000,n)); k=math.ceil(.8*n)
    for a,b in (('none','contents'),('contents','links'),('re-dealt links','links')): x=[bk(P[a][i],k)/bk(P[b][i],k) for i in I]; print('  fresh pool',a,'/',b,'main %.2f [%.2f, %.2f] total %.2f typical %.2f'%(bk(P[a],k)/bk(P[b],k),*np.quantile(x,[.025,.975]),tot[a].mean()/tot[b].mean(),math.exp((lt[a]-lt[b]).mean())))
```

### `forms.py`
```python
# reduction to common form: own check. (1) is every natural target itself a legal candidate? (2) how many equally valid reduced forms does the solver choose between? (3) places with the best and with a random valid choice instead of the smallest. (4) equal families written differently
import sys; sys.path.insert(0,'experiments/x17'); sys.argv=['x']; import warnings; warnings.filterwarnings('ignore'); from gate_a import *
r=np.random.default_rng(1); rows=[]; bad=[]
def allforms(t,r):
    """the reduction as coded, but returning every form reachable by another choice of variables set to one in the last scaling step"""
    cur=[t]; done={}
    for _ in range(6):
        nxt=[]
        for t in cur:
            V=sorted(vars_(t)); hit=next(((i,j,s) for i,j in itertools.combinations(V,2) for s in (1,-1) if shifted(t,i,j,s,V,r)),None); go=False
            if hit:
                for a in hit[:2]:
                    try: nxt.append(sub(t,a,0)); go=True; break
                    except ZeroDivisionError: pass
            if go: continue
            fr=rank_free(scalings(t),V)
            if fr=={frozenset()}: done[rename(strip(M(1.,t[2])))]=M(1.,t[2]); continue
            for f in fr:
                u=t
                try:
                    for v in f: u=sub(u,v,1)
                    nxt.append(u)
                except ZeroDivisionError: pass
        cur=list({repr(strip(x)):x for x in nxt}.values())
        if not cur: break
    return done
N=the_list('nat'); src={nm:(e,C) for nm,e,C in load()}; F={}
for nm,s,n,u in N:
    q={v:i for i,v in enumerate(sorted(vars_(u)))}
    if n>2: continue
    # relabel numeric tree and test legality
    def rl(t): return ('v',q[t[1]]) if t[0]=='v' else ('M',t[1],tuple((rl(a),p) for a,p in t[2])) if t[0]=='M' else ('S',tuple(rl(m) for m in t[1])) if t[0]=='S' else ('F',t[1],rl(t[2]))
    if ok(rl(u),n,r) is None: bad.append((nm,show(rl(strip(u))) if False else show(core(s))))
    e,C=src[nm]; F[nm]=allforms(conv(e,C),r); 
    if s and rename(strip(u)) not in F[nm]: bad.append((nm,'coded form not among mine'))
print('targets that are not themselves legal candidates:',bad)
k=np.array([len(F[x[0]]) for x in N if x[2]<3]); print('number of valid reduced forms per formula: mean %.1f, median %.0f, more than one in %.0f%%, mean log2 %.2f'%(k.mean(),np.median(k),100*(k>1).mean(),np.log2(k).mean()), '; forms with another number of variables', sum(len({len(vars_(u)) for u in F[x[0]].values()})>1 for x in N if x[2]<3))
pickle.dump({a:{f:(len(vars_(u)),u) for f,u in b.items()} for a,b in F.items()},open(sys.argv[0] if False else '/private/tmp/claude-501/s/973041216138/scratchpad/rev_x17.BurW/out/forms.pkl','wb'))
c=Counter(repr(core(eval(f,{}))) for x in N if x[2]<3 for f in F[x[0]]); ch=sum(len({repr(core(eval(f,{}))) for f in F[x[0]]})>1 for x in N if x[2]<3); print('formulas whose structure (core) depends on the choice:',ch,'of',len(k))
```

### `forms2.py`
```python
# (a) the list with a RANDOM valid reduced form for every formula instead of the smallest; (b) the same function written another way (fitted numbers): cheapest of the two forms. usage forms2.py OUT
import sys; OUT=sys.argv[1]; sys.path.insert(0,sys.argv[2]); from a1 import *; import warnings; warnings.filterwarnings('ignore')
from gate_a import *; import gate_a as G
F=pickle.load(open(OUT+'/forms.pkl','rb')); N0=[x for x in the_list('nat')]; MO=models_for_pool('nat'); G.models_for_pool=lambda kind: MO
def okf(f):
    try: Table(Bank(),[eval(f,{})],[1]).logp(flat(B0),1); s=eval(f,{}); b=Bank(); ks=events(b,s)[0]; return all(v in IDX[k] for k,_,v,_ in ks)
    except Exception: return False
def run(L,seed,draws,skip=()):
    LISTS['nat']=L; W=World('nat'); r=np.random.default_rng(seed); res=[]
    for k in range(len(W.items)):
        O=[j for j in range(len(W.items)) if W.core[j]!=W.core[k] and W.items[j][0] not in skip]
        for _ in range(draws): ex=list(r.choice(O,min(50,len(O)),False)); E=sum((W.ev[j][0] for j in ex),[]); c=contents(E); res.append((W.items[k][0],{'contents':W.place(k,flat(c)),'links':W.place(k,links(E,c)),'re-dealt links':W.place(k,links(redeal(E,r),c))}))
    return W,res
def rep(tag,W,res):
    core={x[0]:c for x,c in zip(W.items,W.core)}; C,lp,tot,lt=table(res,core); n=len(C); P={a:np.exp(lp[a]) for a in lp}; k=math.ceil(.8*n); I=np.random.default_rng(0).integers(0,n,(1500,n)); z=[bk(P['contents'][i],k)/bk(P['links'][i],k) for i in I]; y=[bk(P['re-dealt links'][i],k)/bk(P['links'][i],k) for i in I]
    print(tag,n,'structures; contents/links main %.2f [%.2f, %.2f], total %.2f, typical %.2f; re-dealt/links main %.2f [%.2f, %.2f]'%(bk(P['contents'],k)/bk(P['links'],k),*np.quantile(z,[.025,.975]),tot['contents'].mean()/tot['links'].mean(),math.exp((lt['contents']-lt['links']).mean()),bk(P['re-dealt links'],k)/bk(P['links'],k),*np.quantile(y,[.025,.975])),flush=True)
for seed in (1,2,3):
    r=np.random.default_rng(seed); L=[]; ch=0
    for x in N0:
        if x[2]>2: L.append(x); continue
        f=[a for a,(n,u) in F[x[0]].items() if n in(1,2) and okf(a)]; f=f or [repr(x[1])]; a=f[r.integers(len(f))]; n,u=F[x[0]].get(a,(x[2],x[3])); ch+=a!=repr(x[1]); L.append((x[0],eval(a,{}),n,u))
    W,res=run(L,seed,4); rep(f'random valid form, seed {seed}, {ch} formulas changed:',W,res)
W,res=run(N0,9,4); rep('smallest form (as coded), own draws:',W,res)
v=lambda i,p='1':(('v',i),p); m=lambda *a:('M',tuple(sorted(a,key=repr))); S=lambda *t:('S',tuple(sorted(t,key=repr))); one=('M',()); cosx=m((('F','cos',m(v(0))),'1')); ex=m((('F','exp',m(v(0))),'1'))
alt={'cos(_) sin(_)':m((('F','sin',m(v(0))),'1')),'sin(_)^2':m((S(cosx,one),'1')),'sin(_)^-4':m((S(cosx,one),'-2')),'tanh(_)':m((S(m((S(ex,one),'-1')),one),'1')),'sin(_)^-1':None}
L=list(N0); A=[]
for x in N0:
    c=show(core(x[1])); 
    if alt.get(c) is not None and x[2]==1 and not any(q[0][0]=='v' for q in x[1][1]): L.append((x[0]+'|alt',alt[c],1,('M',1.,x[3][2]))); A.append((x[0],c))
r=np.random.default_rng(4); LISTS['nat']=L; W=World('nat'); ix={x[0]:k for k,x in enumerate(W.items)}
for nm,c in A:
    k,q=ix[nm],ix[nm+'|alt']; O=[j for j in range(len(W.items)) if W.core[j]!=W.core[k] and '|alt' not in W.items[j][0]]; Z=[]
    for _ in range(6):
        ex_=list(r.choice(O,50,False)); E=sum((W.ev[j][0] for j in ex_),[]); cc=contents(E); Z.append([math.log(W.place(i,t)[0]) for i in (k,q) for t in (flat(B0),flat(cc),links(E,cc))])
    z=np.exp(np.mean(Z,0)); print(f'{nm} {c}: place none/contents/links as coded {z[0]:,.0f} / {z[1]:,.0f} / {z[2]:,.0f}; same function as {show(W.items[q][1])}: {z[3]:,.0f} / {z[4]:,.0f} / {z[5]:,.0f}')
```

### `equiv2.py`
```python
# main number AND its control when the cheaper of two ways of writing the same function counts (sin cos = sin; tanh = 1 - 2/(exp + 1); sin^-4 = (cos + 1)^-2). 12 fresh draws for these three, both forms, same experiences for all arms
import sys; sys.path.insert(0,sys.argv[1]); from a1 import *; raw_counts=load; import warnings; warnings.filterwarnings('ignore'); from gate_a import *; import gate_a as G
N0=list(the_list('nat')); MO=models_for_pool('nat'); G.models_for_pool=lambda kind: MO
v=lambda i,p='1':(('v',i),p); m=lambda *a:('M',tuple(sorted(a,key=repr))); S=lambda *t:('S',tuple(sorted(t,key=repr))); one=('M',()); cosx=m((('F','cos',m(v(0))),'1')); ex=m((('F','exp',m(v(0))),'1'))
alt={'cos(_) sin(_)':m((('F','sin',m(v(0))),'1')),'sin(_)^-4':m((S(cosx,one),'-2')),'tanh(_)':m((S(m((S(ex,one),'-1')),one),'1'))}
C,lp,tot,lt=table(raw_counts('run_nat_50_s*.pkl'),{x[0]:repr(core(x[1])) for x in N0}); A=('contents','links','re-dealt links'); P={a:np.exp(lp[a]) for a in A}; sh=[show(eval(c)) for c in C]; L=list(N0)+[(x[0]+'|alt',alt[show(core(x[1]))],1,x[3]) for x in N0 if show(core(x[1])) in alt and x[2]==1]; LISTS['nat']=L; W=World('nat'); ix={x[0]:k for k,x in enumerate(W.items)}; r=np.random.default_rng(41)
for nm in [x[0] for x in L if x[0].endswith('|alt')]:
    k,q=ix[nm[:-4]],ix[nm]; O=[j for j in range(len(W.items)) if W.core[j]!=W.core[k] and '|alt' not in W.items[j][0]]; Z=[]
    for _ in range(12): ex_=list(r.choice(O,50,False)); E=sum((W.ev[j][0] for j in ex_),[]); c=contents(E); Z.append([min(math.log(W.place(i,t)[0]) for i in (k,q)) for t in (flat(c),links(E,c),links(redeal(E,r),c))])
    z=np.exp(np.mean(Z,0)); i=sh.index(show(W.core and core(W.items[k][1]))); print(sh[i],'cheaper form, contents / links / re-dealt: %.0f %.0f %.0f'%tuple(z)); [P[a].__setitem__(i,b) for a,b in zip(A,z)]
n=41; r=np.random.default_rng(0); I=r.integers(0,n,(3000,n)); 
for q in (.6,.7,.8,.9):
    k=math.ceil(q*n); f=lambda a,i:bk(P[a][i],k)/bk(P['links'][i],k); z=np.arange(n); print(int(100*q),'percent: contents/links %.2f [%.2f, %.2f]; re-dealt/links %.2f [%.2f, %.2f]'%(f('contents',z),*np.quantile([f('contents',i) for i in I],[.025,.975]),f('re-dealt links',z),*np.quantile([f('re-dealt links',i) for i in I],[.025,.975])))
T={a:np.log(np.minimum(P[a],1e6)) for a in A}
for a in ('contents','re-dealt links'): d=T[a]-T['links']; print(a,'/ links typical %.2f [%.2f, %.2f]'%(np.exp(d.mean()),*np.exp(np.quantile(d[I].mean(1),[.025,.975]))))
```

### `chk.py`
```python
# which formula is the 71-times case; is (cos + 1)^-2 = sin^-4 and tanh = 1 - 2/(exp + 1), numerically
import sys; sys.path.insert(0,'experiments/x17'); from formulas import *
for nm,e,C in load():
    u=reduce(conv(e,C),np.random.default_rng(1))
    if vars_(u) and show(core(strip(u))) in ('(_ + 1)^-2 ((_ + 1)^2 _ + 1)','sin(_)^-4','tanh(_)','cos(_) sin(_)'): print(nm,ast.unparse(e),'->',show(strip(u)) if len(vars_(u))<3 else '')
x=np.linspace(.2,1.3,7); print(np.allclose(np.sin(x)**-4,4*(1-np.cos(2*x))**-2.),np.allclose(np.tanh(x),1-2/(np.exp(2*x)+1)),np.allclose(np.sin(x)*np.cos(x),.5*np.sin(2*x)))
```

### `three.py`
```python
# the structures quoted as largest gains and losses: places by contents and links, raw counts
import sys; sys.path.insert(0,sys.argv[1]); from a1 import *; raw_counts=load
from formulas import *; from gate_a import the_list
C,lp,tot,lt=table(raw_counts('run_nat_50_s*.pkl'),{x[0]:repr(core(x[1])) for x in the_list('nat')})
o=np.argsort(lp['contents']-lp['links'])
for i in list(o[:9])+list(o[-9:]): print(show(eval(C[i])),'| contents %.3g links %.3g contents/links %.2f'%(np.exp(lp['contents'][i]),np.exp(lp['links'][i]),np.exp(lp['contents'][i]-lp['links'][i])))
```

### `quotes.py`
```python
# every quoted "Old" sentence must occur in the repository file named by its heading
import re,sys,glob
R='/Users/overlord/Projects/AXIOM/'; t=open(R+'research/reviews/REVIEW_X17_GATE_A.md').read(); t=t[t.index('## Sentences that must change'):t.index('## What I reran')]
norm=lambda s: re.sub(r'\s+',' ',s.replace('**','').replace('*','').replace('\\','').replace('“','"').replace('”','"'))
files={f:norm(open(R+f).read()) for f in ('results/X17/gateA/READING.md','research/preregistrations/X17_GATE_A.md','ROADMAP.md','HANDOFF.md','IDEAS-LEDGER.md','research/designs/HRLR_LOOP_V1.md','research/designs/LONG_TERM_MAP.md','research/assessments/2026-12-22_TRANSFER_CORRECTION.md','research/ideas/WHICH_OPTIMA_TRANSFER.md') if glob.glob(R+f)}
print(list(files))
for m in re.finditer(r'(?m)^(\d+)\. \*\*Old[^:]*:\*\* (.*?)(?=\n +\*\*New| \*\*New)',t,re.S):
    for q in re.split(r'" … "|" and the bullets',m.group(2)):
        q=norm(q).strip().strip('"').strip(); q=re.sub(r'^"|"$','',q)
        hit=[f for f,s in files.items() if q in s]
        print(m.group(1),'OK' if hit else 'NOT FOUND',[h.split('/')[-1] for h in hit],'' if hit else q[:200])
```

### `postyp.py`
```python
# positive control for "a halving is excluded": typical bill and registered total (both as registered: every place capped at 1e6 before averaging) on all three lists, raw counts, bootstrap over structures
import sys; sys.path.insert(0,sys.argv[1]); from a1 import *; raw_counts=load
from formulas import *; from gate_a import the_list
r=np.random.default_rng(0)
for k,pat in (('pos','run_pos_50*.pkl'),('neg','run_neg_50*.pkl'),('nat','run_nat_50_s*.pkl')):
    C,lp,tot,lt=table(raw_counts(pat),{x[0]:repr(core(x[1])) for x in the_list(k)}); n=len(C); I=r.integers(0,n,(4000,n))
    for a in ('contents','re-dealt links'):
        q=lambda f:'%.2f [%.2f, %.2f]'%(f(np.arange(n)),*np.quantile([f(i) for i in I],[.025,.975])); d=lt[a]-lt['links']
        print(k,n,'structures',a,'/ links: typical',q(lambda i:np.exp(d[i].mean())),'| registered total',q(lambda i:tot[a][i].mean()/tot['links'][i].mean()))
```

### `rep.py`
```python
# the 16.4 bits: given that the learner knows which variables the formula has, and charging the choice of form
import sys; OUT=sys.argv[1]; sys.path.insert(0,'experiments/x17'); sys.argv=['x']; import warnings; warnings.filterwarnings('ignore'); from gate_a import *
out=[]; representation(lambda s:print('repository:',s))   # also extends the grammar in place, as there
r=np.random.default_rng(0); pK,pT,pS=B0['K'],B0['T'].reshape(len(TY),-1).sum(1),B0['S']; KA=np.array(KS)
def nv(d): # number of variable factors of one random tree; None if deeper than the sampler allows
    v=0
    for _ in range(KA[np.searchsorted(cK,r.random())]):
        t=np.searchsorted(cT,r.random())
        if t==0: v+=1; continue
        if d>3: return None
        for _ in range(SH[np.searchsorted(cS,r.random())][0] if t==1 else 1):
            q=nv(d+1)
            if q is None: return None
            v+=q
    return v
cK,cT,cS=[np.minimum(np.cumsum(x),1) for x in (pK,pT,pS)]; NS=200000; X=[nv(0) for _ in range(NS)]; cnt=Counter(x for x in X if x is not None); 
def surj(v,n): return sum((-1)**j*math.comb(n,j)*((n-j)/n)**v for j in range(n+1))
mass={n:sum(c*surj(v,n) for v,c in cnt.items())/NS for n in range(1,11)}; print('share of the memoryless grammar that uses exactly the n variables of the problem:',{n:'%.2g'%m for n,m in mass.items()})
rows=[]; b=Bank(); F=pickle.load(open(OUT+'/forms.pkl','rb'))
def bits(s,n): return -Table(b_:=Bank(),[s],[n]).logp(flat(B0),n)[0]/math.log(2)
N=[]
for nm,e,C in load():
    t=conv(e,C); u=reduce(t,np.random.default_rng(1))
    if not vars_(u): continue
    n0,n1=len(vars_(t)),len(vars_(u)); b0=bits(eval(rename(strip(M(1.,t[2]))),{}),n0); b1=bits(eval(rename(strip(u)),{}),n1); al=[]
    for f,(n,_) in F.get(nm,{}).items():
        try: al.append(bits(eval(f,{}),n))
        except KeyError: pass
    rows.append((n0,n1,b0,b1,b0+math.log2(mass[n0]),b1+math.log2(mass[n1]),np.mean(al) if al else b1,repr(core(eval(rename(strip(u)),{})))))
A=np.array([x[:7] for x in rows]); print(len(A),'formulas; variables before %.2f, after %.2f; bits before %.1f, after %.1f, saving %.1f'%(A[:,0].mean(),A[:,1].mean(),A[:,2].mean(),A[:,3].mean(),(A[:,2]-A[:,3]).mean()))
print('given that the candidate uses exactly the variables of the problem: before %.1f, after %.1f, saving %.1f'%(A[:,4].mean(),A[:,5].mean(),(A[:,4]-A[:,5]).mean())); print('after, averaged over all valid reduced forms instead of the smallest: %.1f (smallest %.1f)'%(A[:,6].mean(),A[:,3].mean()))
c=[x[7] for x in rows]; w=np.array([1/c.count(x) for x in c]); w/=w.sum(); print('structures weighted equally: saving %.1f as coded, %.1f given the variables'%(w@(A[:,2]-A[:,3]),w@(A[:,4]-A[:,5])))
s=A[:,2]-A[:,3]; print('formulas with no saving: %.0f%%; saving of the middle half %.1f to %.1f bits'%(100*(s<.5).mean(),*np.quantile(s,[.25,.75])))
```

### `nopow.py`
```python
import re
def nopow(s,top=True,allp=False):
    s=eval(s) if isinstance(s,str) else s
    if s==('hole',): return s
    if s[0]=='M': 
        rest=[]
        for a in s[1]:
            if a==('hole',): rest.append(a); continue
            rest.append((nopow(a[0],False,allp), '1' if (top or allp) else a[1]))
        return ('M',tuple(sorted(rest,key=repr)))
    if s[0]=='S': return ('S',tuple(sorted((nopow(m,False,allp) for m in s[1]),key=repr)))
    if s[0]=='F': return ('F',s[1],nopow(s[2],False,allp))
    return s
```

### `fam.py`
```python
# near copies really removed: experience contains no formula that differs from the target's structure only by powers of non-variable factors
import sys; sys.path.insert(0,sys.argv[1]); from a1 import *; import warnings; warnings.filterwarnings('ignore'); from gate_a import *; from nopow import nopow
W=World('nat'); core=list(W.core); fam=[repr(nopow(c,True,True)) for c in core]; res=[]; r=np.random.default_rng(77); left=[]
for k in range(len(W.items)):
    O=[j for j in range(len(W.items)) if fam[j]!=fam[k]]; left.append(len(O))
    for _ in range(12): ex=list(r.choice(O,min(50,len(O)),False)); E=sum((W.ev[j][0] for j in ex),[]); c=contents(E); res.append((W.items[k][0],{'none':W.place(k,flat(B0)),'contents':W.place(k,flat(c)),'links':W.place(k,links(E,c)),'re-dealt links':W.place(k,links(redeal(E,r),c))}))
print('formulas available for experience: at least',min(left),'; families',len(set(fam)))
for lab,cr in (('structures',core),('families',fam)):
    cm={x[0]:c for x,c in zip(W.items,cr)}; C,lp,tot,lt=table(res,cm); n=len(C); P={a:np.exp(lp[a]) for a in lp}; k=math.ceil(.8*n); I=np.random.default_rng(0).integers(0,n,(3000,n))
    for a,b in (('none','contents'),('contents','links'),('re-dealt links','links')):
        z=[bk(P[a][i],k)/bk(P[b][i],k) for i in I]; y=[math.exp((lt[a]-lt[b])[i].mean()) for i in I]; print(f'near copies removed, {n} {lab} of equal weight, {a}/{b}: main {bk(P[a],k)/bk(P[b],k):.2f} [{np.quantile(z,.025):.2f}, {np.quantile(z,.975):.2f}], total {tot[a].mean()/tot[b].mean():.2f}, typical {math.exp((lt[a]-lt[b]).mean()):.2f} [{np.quantile(y,.025):.2f}, {np.quantile(y,.975):.2f}]')
```

### `amend.py`
```python
# the amendment's stated reason, on the positive control: who pays what in the dearest tenth?
import sys; sys.path.insert(0,sys.argv[1]); from a1 import *
for kind,pat in (('pos','run_pos_50.pkl'),('neg','run_neg_50.pkl')):
    core={x[0]:repr(g.core(x[1])) for x in g.the_list(kind)}; C,lp,tot,lt=table(load(pat),core); n=len(C); o=np.argsort(-tot['links'])[:n//10]
    print(kind,'dearest tenth by links; capped bills contents / links / re-dealt:'); [print('    %9.0f %9.0f %9.0f'%(tot['contents'][i],tot['links'][i],tot['re-dealt links'][i])) for i in o]
    m=np.setdiff1d(np.arange(n),o); print('   total bill contents/links: all %.2f, dearest tenth only %.2f, the rest %.2f; best possible ratio if links cost nothing outside the dearest tenth %.2f'%(tot['contents'].mean()/tot['links'].mean(),tot['contents'][o].sum()/tot['links'][o].sum(),tot['contents'][m].sum()/tot['links'][m].sum(),tot['contents'].sum()/tot['links'][o].sum()))
    for mode in ('unfamiliar','hind'):
        if mode=='hind': C,lp,tot,lt=table(load(pat,'in hindsight: experience contains the formula itself'),core)
        print('   registered total,',mode,{a:round(tot['contents'].mean()/tot[a].mean(),2) for a in tot if a!='contents'},'none/contents %.2f'%(tot['none'].mean()/tot['contents'].mean()))
```

### `b1.py`
```python
# Part B. T3/T4 repeated with everything drawn afresh for each seed (own past pool, own later pool); spread over seeds is the honest interval. usage b1.py SEED0 NSEEDS NSOURCES
import sys; S0,NS,NSRC=map(int,sys.argv[1:4]); OUT=sys.argv[4]; import warnings; warnings.filterwarnings('ignore')
src=open('experiments/transfer/t3_retention.py').read(); head=src[src.index('import numpy'):src.index('while len(res')]; import pickle
def world(seed):
    G={'__name__':'t'}; exec(head.replace('default_rng(31415)',f'default_rng({seed})'),G); return G
out=[]
for s in range(S0,S0+NS):
    G=world(50000+s); np=G['np']; r=G['r']; E=G['E']; n=4; TILT,lamb,problem,exc,PE,later,ES=[G[k] for k in ('TILT','lamb','problem','exc','PE','later','ES')]; tried=0; R={w:[] for w in 'abd'}
    base=np.exp(.7+TILT); W0=G['table'](G['task'](G['G'],4,base),4)[0][G['ROWS']]; L0=(G['SV']*W0); st=L0.max(1); S_=np.sort(np.round(L0,9),1)[:,::-1]; tilt_pick=int(np.lexsort(S_.T[::-1])[0])   # strategy for the world's average weights, full list, ties by slack: no track record at all
    while len(R['a'])<NSRC:
        lam=lamb(TILT); W,L,LL=problem(lam); O=np.flatnonzero(L<=L.min()+E); tried+=1
        if L.min()<E or len(O)<8 or len(O)>300: continue
        S=np.sort(np.round(LL[O],9),1)[:,::-1]; slack=O[np.lexsort(S.T[::-1])[0]]; own=exc(L,W); near=np.stack([exc(l,w) for w,l,_ in (problem(lam*np.exp(r.uniform(-1,1,n)*np.log(1.5))) for _ in range(60))]); SA=np.sort(np.round(LL,9),1)[:,::-1]
        for w in 'abd':
            F=(near if w=='a' else later[w][r.choice(400,60,False)]).mean(0); P=PE[r.permutation(120)]; row=[F[O].mean(),F[slack],F[O].min(),F[tilt_pick],F.min()]
            for e in ES: t=P[:e].mean(0); u=(P[:e].sum(0)+own)/(e+1); j=1e-9*r.random(324); row+=[F[O[np.argmin((t+j)[O])]],F[np.argmin(t+j)],F[np.argmin(u+j)]]
            R[w].append(row)
    D=[]
    for _ in range(10):
        T,V_=PE[r.permutation(120)[:40]],later['b'][r.choice(400,100,False)]; top=np.argsort(T.mean(0))[:3]; gr=[]
        for _k in range(3): cur=T[:,gr].min(1) if gr else np.full(40,9.); gr.append(int(np.argmin(np.minimum(cur[:,None],T).mean(0))))
        D.append([V_[:,top[0]].mean(),V_[:,top].min(1).mean(),V_[:,gr].min(1).mean()])
    out.append(dict(seed=s,tried=tried,R={w:np.mean(R[w],0) for w in R},D=np.mean(D,0),best=int(PE.mean(0).argmin()),tilt=tilt_pick,pol=(G['POL'][int(PE.mean(0).argmin())],G['POL'][tilt_pick])))
pickle.dump(out,open(f'{OUT}/b1_{S0}.pkl','wb')); print('seeds',S0,'to',S0+NS-1,'acceptance',[round(NSRC/o['tried'],2) for o in out],'best record / tilt pick',[(o['best'],o['tilt']) for o in out][:4],out[0]['pol'])
```

### `b2.py`
```python
# T4 as published, with one added line: is the accepted present problem identical to one of the 'earlier' problems?
import warnings; warnings.filterwarnings('ignore'); src=open('experiments/transfer/t4_overall_record.py').read(); src=src[src.index("src = open"):src.index("out.clear()")]
a="    S = np.sort(np.round(LL[O], 9), 1)[:, ::-1]; slack"; assert src.count(a)==1; src=src.replace(a,"    DUP.append([i for i, q_ in enumerate(past) if np.array_equal(q_[0], W)])\n"+a).replace("    lam = lamb(TILT); W, L, LL = problem(lam); O","    TRY.append(1); lam = lamb(TILT); W, L, LL = problem(lam); O")
G={'__name__':'t','DUP':[],'TRY':[]}; exec(src,G); np=G['np']; D=G['DUP']; print('present problems accepted',len(D),'of',len(G['TRY']),'drawn; identical to an earlier problem in the pool:',sum(map(bool,D)),'first ones',D[:5]); R=np.array(G['res']['b']); print('reproduces T4 b: random %.3f slack %.3f hindsight %.3f'%tuple(R.mean(0)[:3]))
```

### `b3.py`
```python
import sys,pickle,glob,numpy as np; OUT=sys.argv[1]; o=sum((pickle.load(open(f,'rb')) for f in sorted(glob.glob(f'{OUT}/b1_*.pkl'))),[]); n=len(o); ES=(1,3,10,30,100)
from scipy.stats import t as T
q=T.ppf(.975,n-1); h=lambda v:f'{v.mean():+.4f} [{v.mean()-q*v.std(ddof=1)/n**.5:+.4f}, {v.mean()+q*v.std(ddof=1)/n**.5:+.4f}] (single worlds {v.min():+.3f} to {v.max():+.3f})'
print(n,'independent worlds'); 
for w in 'abd':
    R=np.array([x['R'][w] for x in o]); m=R.mean(0); print(w,f'random {m[0]:.3f} slack {m[1]:.3f} hindsight winner {m[2]:.3f} strategy for the average weights {m[3]:.3f} best of all in hindsight {m[4]:.3f} | record among winners',np.round(m[5::3],3),'| among all',np.round(m[6::3],3),'| all incl. present',np.round(m[7::3],3))
    print('   random - slack',h(R[:,0]-R[:,1]),'| share of gap',np.round(((R[:,0]-R[:,1])/(R[:,0]-R[:,2])).mean(),2)); 
    for i,e in enumerate(ES): print(f'   {e}: slack - record among winners',h(R[:,1]-R[:,5+3*i]),'| slack - among all',h(R[:,1]-R[:,6+3*i]),'| hindsight winner - among all',h(R[:,2]-R[:,6+3*i]))
    print('   strategy for the average weights - record 100 among all',h(R[:,3]-R[:,18]))
D=np.array([x['D'] for x in o]); print('three kept: best single %.4f, three best %.4f, covering %.4f; difference'%tuple(D.mean(0)),h(D[:,1]-D[:,2])); print('best record equals the average-weight pick in',np.mean([x['best']==x['tilt'] for x in o]),'acceptance %.2f'%np.mean([200/x['tried'] if False else 1/x['tried'] for x in o]))
```

### `b4.py`
```python
# T3/T4 use only present problems with 8 to 300 tied winners. The same comparison on every present problem with a non-zero optimum, fresh problems of the stable world, 10 independent worlds
import warnings; warnings.filterwarnings('ignore'); src=open('experiments/transfer/t3_retention.py').read(); head=src[src.index('import numpy'):src.index('while len(res')]; rows=[]; ties=[]; zero=0; tot=0
for s in range(10):
    G={'__name__':'t'}; exec(head.replace('default_rng(31415)',f'default_rng({70000+s})'),G); np=G['np']; r=G['r']; R=[]
    while len(R)<200:
        W,L,LL=G['problem'](G['lamb'](G['TILT'])); tot+=1
        if L.min()<G['E']: zero+=1; continue
        O=np.flatnonzero(L<=L.min()+G['E']); ties.append(len(O)); S=np.sort(np.round(LL[O],9),1)[:,::-1]; slack=O[np.lexsort(S.T[::-1])[0]]; F=G['later']['b'][r.choice(400,60,False)].mean(0); P=G['PE'][r.permutation(120)]; R.append([F[O].mean(),F[slack],F[O].min()]+[F[np.argmin(P[:e].mean(0)+1e-9*r.random(324))] for e in (1,3,10)])
    rows.append(np.mean(R,0))
A=np.array(rows); h=lambda v:'%+.3f [%+.3f, %+.3f]'%(v.mean(),v.mean()-2.26*v.std(ddof=1)/10**.5,v.mean()+2.26*v.std(ddof=1)/10**.5)
print('present problems with optimum zero %.0f%%; tied winners median %.0f, share with 8 or more %.0f%%'%(100*zero/tot,np.median(ties),100*np.mean(np.array(ties)>=8))); print('random winner %.3f, slack %.3f, best winner in hindsight %.3f, record among all after 1, 3, 10: %.3f %.3f %.3f'%tuple(A.mean(0))); print('slack - record 1',h(A[:,1]-A[:,3]),' record 3',h(A[:,1]-A[:,4]),' record 10',h(A[:,1]-A[:,5]),'; hindsight winner - record 1',h(A[:,2]-A[:,3]))
```
