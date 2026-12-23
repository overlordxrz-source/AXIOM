# Review: gate K0 and the ceiling for capability 4
*Fresh reviewer, 23 December 2026, on commit 5ff3190. Own Python, outside the repository. Exploratory. Same kind of model as the author; a second model advised on tests and draft.*

**In short.** Gate K0 holds and is stronger than reported. The bound in section 2 holds. Three conclusions do not: "only by stairs", "many short fields, not few long ones", and the stop rule.

|question|verdict|
|---|---|
|1 sections 2, 3|UPHELD, conditions missing; summary TOO STRONG|
|2 section 4|numbers UPHELD, general conclusion WRONG|
|3 section 5|numbers UPHELD, "only by stairs" WRONG|
|4 made-up world|TOO STRONG|
|5 section 7|"upper limit" row WRONG; two rows TOO STRONG; stop rule undecidable|
|6 gate K0|UPHELD; one cost comparison WRONG|
|7 when experience can pay|TOO STRONG twice; parking justified for capability 4 only|
|arXiv claims|NOT CHECKED|

## 1. The ceiling
- **Section 2 is right** for a fresh learner that mixes *all* ways, M included. The 4,000 random families test an identity: no evidence.
- **Bits and tries** are kept apart in the text. The summary contrasts "at most ℓ bits" with "up to 2^ℓ in computing" as if only the second were large; in section 4 the 9.9 bits *are* the factor 965.
- **The bound does not carry over to tries, even in doublings.** 1,024 ways of 10 bits, 300 problems drawn from M, three settings: surprise saved 10.0 each time, doublings of tries 10.0, 11.4, 19.6 (*total* tries differed by only 4 to 14%).
- **Unstated in section 3:** M must *list* candidates in order; its time includes the checks; with several valid solutions, each way must run on its own history.
- **M is any ℓ bits.** Stored contents obey the same ceiling; section 4's "way" is itself a stored pattern. Nothing here is specific to capability 4.

## 2. The example
Exact. But the ratio is 1 + (2^ℓ − 1)/n, so "long" means n far above 2^ℓ. Bill of 20 fields, with / without carrying over:

|length|1,000 problems|10,000|1,000,000|
|---|---|---|---|
|9.9 bits|.53|.92|1.00|
|20 bits|.05|.06|.51|
|30 bits|.05|.05|.05|

So the conclusion is an artefact of 9.9 bits and contradicts section 3 ("at 50 bits no fresh start catches up"). That one solved problem gives the way away is *not* the cause: what counts is the fresh learner's whole search bill against n.
*Use:* "It pays while a field is short compared with the tries a fresh start needs to find the way."

## 3. Stairs
- **"Found cheaply only by stairs" is false.** Which of 30 places count towards an even/odd answer? A rule wrong in one place agrees with 50% of answers, so no step is rewarded. Blind search: 5.4·10⁸ tries. Elimination: 32 solved examples, about 510 row operations. (Elimination must be supplied.) K0 also *calculates*: 46 classes (median), no rewarded step.
- **Largest omission: false steps that are rewarded.** With f such choices per rung of 1,024, three rungs cost (full breadth) 3,072 tries at f = 0, 136,000 at f = 10, 11 million at f = 102.
- Reading costs are left out.

## 4. The made-up world
The builder sets the *ceiling*, not the gain: in X16 gate 2 the structure was there and the network did not recover it. "Can a learner do this at all?" is decidable there, and failure with stairs supplied would count against the idea. "Is nature like this?" is not.

## 5. The fair test
- **"Told the builder's family = upper limit": WRONG.** Section 4's *fresh* learner is told the family and is 965 times worse. The limit is being told M.
- **"Best short hint": TOO STRONG.** M is itself a hint of ℓ bits, so this can remove the effect by construction. Cap the length below ℓ, fix who chooses, charge the choosing.
- **"Saving exceeds the length": TOO STRONG.** Fails in tries. Contents hidden *inside* the kept part count towards ℓ and stay invisible.
- **Missing:** contents kept but way reset; number of lives; margin; new fields with and without stairs.
- **Stop rule.** (a) Measured lengths are upper bounds: they never show that a step is over 40 bits. (b) *As measured, it would fire on a library people did build:* 300 Lean definitions, import order, own names masked: 83, 98, 99% over 40 bits by three measures; shuffled 95 to 99%. (Each definition taken as one step; "largest single step" is undefined.) (c) "Shuffled just as good" has no measure. In a made-up collection resting on a shared library, order changes nothing (1,118 bits either way), so the rule stops although experience helps. (d) It measures kinds *given earlier kinds*: contents, not a way of discovering. (e) Fixing the language first does not prevent gaming if its makers knew the kinds.

## 6. Gate K0
- **Replay:** my builder and checker agree on all 342 machines (setting, side, size): 250 of 342, 81 of 110, 15 of 32.
- **Validity** rests only on the checker and on class 0 being the blank half. For all 250 a separate pass confirmed that the reached set is closed and holds no stop. Controls: 0 of 172 stopping machines proved with room for 1,000; a deliberately broken checker accepts 119.
- **More room** (the author's code confirms 255):

|classes allowed|of 342|of 110|
|---|---|---|
|200|250|81|
|255|258|84|
|1,000|288|93|
|4,000|**294**|**96**|

With both human kinds 13 remain, not 17.
- **Name:** fair. Language and settings were supplied too. The threshold was committed beforehand; whether other settings were tried first I cannot tell.
- **WRONG: "Failures cost more than for blocks (96,638 against 39,550)".** The second figure holds only blocks' successes. On all 142 machines windows leave: reactions 111,820 moves, 96 proved; blocks 242,177, 110 proved.

## 7. When experience can pay
- **"Little room" counts machines opened, not cost.** On the 250: whole ladder 27,058 moves on average; told the setting 8,003; handed the description and only checking 108.
- **Parking is a sensible use of time, not a finding.** 30 kinds is a requirement for capability 4. For capability 3 no reason is given, and this is the one world in its table where experience seemed to add much.

## 8. Not noticed
**Stairs help a fresh start too.** 30 bits, two fields, tries:

|stairs in old / new field|saved by carrying over|paid first|
|---|---|---|
|yes / yes|1,536|1,536|
|yes / no|537 million|1,536|
|no / no|537 million|537 million|

With a budget below 2^ℓ, a large gain needs stairs in the *old* field and none in the *new* one. "Where problems come with stairs" is the wrong condition; counting one collection cannot decide it.

**Next test.** While I worked the author drafted a [new count](../designs/STAIRS_COUNT.md) (9db5014), which already withdraws "only by stairs" and the 40-bit rule. I read it afterwards. Its count B (form of steps, contents wiped, field A to B, against a learner starting in B) is the cheapest test that could refute capability 4 there. Add: does B have stairs of its own? Its "a shuffled order always looks worse" is false: counted tokens give 190 bits in true order, 182 shuffled. *Disclosure:* item 5b opened Lean's core library before its controls ran; I saw lengths only, no forms.
