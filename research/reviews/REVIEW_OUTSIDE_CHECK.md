# Review of the check of the outside review (24 December 2026)
Fresh reviewer, own code and seeds.

|question|verdict|
|---|---|
|5 builder test|**TOO STRONG**: counts reproduce, "notation, not insight" is not shown|
|4 map bill|**WRONG** for "never" and "101 questions"; "one question never pays" UPHELD|
|1 first success|**UPHELD**; scope is equal *size*, not "equal ways"|
|2 information limit|**UPHELD**; two figures imprecise|
|3 pairs|**UPHELD**; two uncorrected copies left|
|6 forecasts|**UPHELD** to the minute; one unfavourable reading not reported|

## Question 5
**Reproduced.** My rule checker agrees with theirs on 8,000 of 8,000 rules, on both map sets. Seed 101 repeats their log exactly. Twelve own seeds:

|two-exit rule, practised : fresh|ratio|
|---|---|
|full language|4.9 [3.8, 6.3] (theirs 5.7)|
|"=" only|.08 [.06, .11] (theirs .14)|
|**≤, ≥ for <, >: three choices, same base rate**|**.22 [.16, .30]**|
|**full language, builder keeps condition and number as one pair**|**.14 [.11, .18]**|

1. **The language swap was not clean, but its direction survives.** It raised the fresh rate (28 to 91) and removed a choice. The third row does neither; practice still hurts.
2. **Notation is not the only cause** (4b "Why"; HANDOFF line 9; IDEAS-LEDGER I-6). In the fourth row language, practice and maps are unchanged, only the builder's bookkeeping differs, and the sign flips. The gain needs "=" from "=1" recombined with "2" from "<2", so it comes from spelling *together with* a builder that treats the two as independent.
3. **Part of the gain survives the spelling change.** The action part alone (given "=2", practice hits that already solve the test removed) improves 831 : 567 = 1.47 [1.30, 1.65] in the full language and 724 : 514 = 1.41 [1.25, 1.57] with "=" only. Whether this is content or the shared word "drop" is open. "The gain **turned out to be** spelling" should read "mostly".
4. **The sign already changes inside the full language.** Their own logs, finds that are not "=2": 113 fresh, 21 practised (.19). "A new rule 5.7 times easier" holds for the kind singled out; all kinds together 1.28 [.99, 1.65].
5. **Practice is not charged.** Expected draws to the first two-exit find: 17,100 fresh, 3,000 + 4,000 practised, so 2.4 times, not 5.7. Any sound rule: 3,400 against 6,650, a loss.
6. **An interval is too narrow.** Luck only, "=" only: .73 [.59, .88] excludes 1, though luck should do nothing. Counts 66 : 91 alone give about [.53, 1.0]; my value is .95 [.67, 1.31]. All seeds share three test maps, so map variation is not covered.
7. **The size is a setting.** With 20 made-up uses per word instead of 5: 4.1 and .33.
8. **Leak: negligible.** 6 of 2,679 practice hits already solved the test maps.

**Missing controls:** joint-choice builder; base-rate-preserving swap; resetting one word group at a time; second target.

## Question 4
- **Unfair arm** (`first_counts.py`, `ask`): the rival searches from both ends, the joined map from one. With a two-ended search there too (same units, own maps, 1,000 questions per row, no wrong answers):

|40 × 40|pays back after, one end (theirs)|both ends (mine)|
|---|---|---|
|no loops|3.8|3.7|
|few|8.6|6.4|
|more|**101**|**11**|
|many|**never**|**34**|

- "One question never pays" is right and can be stronger: joining first bills every cell and every corridor end, which already covers plain search. Joining along the way was not tested.
- "Removing dead ends 5 of 30" should be **6** (all six rules for one exit pass; the seventh acts on three exits). 27 of 400,000 is right.
- "Sound" means right on three or four small maps: 42 of 831 practised two-exit finds fail on three new ones.

## Question 1
Four own cases match both formulas; 855.5, 8.385 and 13/16 against 7/8 reproduce. With equal sizes and **unequal weights** the plans agree in 160 of 160 settings: any find is then worth the same. So "only for equal ways" should be "equal size". With unequal sizes they differ in 44 of 128: "is *not* the plan" should be "need not be".

## Question 2
.1, .2 and the best-newcomer figures (.20, .31, .41, .51) reproduce. "Fault of the greedy newcomer" is fair in the long run; at 8 problems the best newcomer still loses .505 of the greedy .80. The 7.5 is one noisy run: mine is 9.2 ± 2.7. That newcomer settles on the wrong world in about .8% of lives, so its deficit still grows in proportion (49 ± 43 at 40,000). The one-bit reading is fair.

## Question 3
Join and all four intervals reproduce (last 4: 11 to 20, −9.4 [−25.6, 6.3]). The withdrawal follows. "Much larger" is generous for 60 against 77. HANDOFF line 29 (older block) and `research/exports/LIMIT_START_HERE.md` line 67 still carry the withdrawn sentence; the correction in `READING_RUNGS.md` is not committed.

## Question 6
#46 to #53 precede their scores, #52 and #53 are stamped 03:41, outputs 03:43. #51 was scored a hit on four seeds; its stop condition, "interval includes 1", is met by the eight-seed repeat [.99, 1.65]. The ledger says so, the check does not mention #51.

## Question 7
Not noticed: points 2 to 5 of question 5, the one-ended search. In 4c, a sign change with spelling would not show that what is carried over is "bound to notation": the builder flips the sign too. Vary both.

**Not checked:** general recognition bounds, cited sources, the outline, 3,000 random cases of section 2.
