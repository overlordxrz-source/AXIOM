# ARRANGE1: given a loop's text, a search over short formulas finds a joining rule for 18 of 22 textbook loops (25 December 2026)
*11 of them need no extra value, 7 need one. The frame "cut, read, join" is supplied. ~~One rule (is-sorted) holds only if no item is 0.~~ All 18 rules are proved for the items listed for each loop. Outside those lists some fail: is-sorted as soon as 0 is an item, 0\*1\*, count-1s and 0after1 with items other than 0 and 1.*
*[Registered before](../../research/preregistrations/ARRANGE1.md) · [score](score.txt) · raw: [full](arm0.txt), [no companions](arm1.txt), [blind](arm2.txt) · [work](work.txt). Run once, seed 1. **[Reviewed](../../research/reviews/REVIEW_ARRANGE1.md): the counts stand (outputs replayed byte for byte, ~~17 of the 18~~ all 18 rules proved for all items the loop allows; is-sorted allows 1, 2, 3 and is right there, proved by Astra and again by [check](../../research/reviews/CHECK_ASTRA_25DEC.md) ); several sentences did not and are corrected below, old wording struck through.** Question B of Astra. A rediscovery of known results, not a new method.*

**All three rules met.**
|rule|result|
|---|---|
|R1: at least 14 of 22 loops right on 40 new lists of 1,000 and 4,096 items|**18 of 22**|
|R2: no false find among 22 loops and 4 controls|none in any arm|
|R3: at least 5 found only with a companion (an extra running value the search invents)|**7**: mts, is-sorted, atoi, balanced, 0\*1\*, count-1s, 0after1|
|R4, described only: companions drawn blindly|17 of 22 in this run; 13 to 17, mean 15.8, over 12 draws (review)|

**What it does.** ~~It sees a loop only on lists of up to 6 items (8 for 0/1 lists)~~ It searches on all lists of up to 6 items (8 for 0/1 lists), reads the loop's inner values and constants, and uses eight lists of 64 items to limit the size of companions. It finds which running values two pieces must hand over and how to join them. ~~It tries 18 patterns of joining. When waiting is free it keeps reading left to right; when waiting is dear it joins in pairs.~~ *Withdrawn as a finding: the choice of pattern never looks at the loop. All patterns that finish need n-1 joins, pairs have the fewest in a row, so pairs win at any price of waiting above zero; with free waiting all tie and the first in my list is printed.* Joined in pairs, a list of 4,096 items then takes 12 rounds of joining instead of 4,096 steps in a row. The rule is found on lists of at most 8 items, checked on 20 lists of 64, and is then right at 1,000 and 4,096, ~~because it does not depend on the length~~ because it is a true joining rule for these items (proved in the review).
*Example (balanced brackets):* it invents "the lowest depth reached so far inside this piece" and the rule "left depth plus lowest depth of the right piece must not fall below zero, and neither may the left piece's own lowest depth".

**What it costs.** Total work goes **up**, by 1.3 to 3 times (median 2) if every piece is one item; with pieces of 64 items by 1.01 to 1.68 times (median 1.02, review). The search itself costs 117 million to 1.2 billion word applications for a find and up to 2.8 billion for a miss. ~~If one step in a row costs as much as one word, it pays back after about 5,400 to 99,000 lists of 4,096 items.~~ *That counted waiting only. With the extra work charged at the same price, only 3 of 18 loops ever pay back with pieces of one item; with pieces of 64 all 18 do, after 5,900 to 101,000 lists (review).*

**What this does not show, and what I supplied.**
- ~~**Inventing companions is not the hard part here.** 200 blindly drawn ones do nearly as well (17 against 18). What carries the result is the supplied test "do both pieces' values decide the whole?" and the listing of short rules.~~ *Wrong: 17 was a lucky draw. Of the 7 loops that need a companion, blind draws find 2 to 6 (mean 4.8), the full search 7 with each of 6 seeds. Trying all companions does help. No arm isolates the supplied test, and all four controls passed that test; only the limit of 4 words stopped them.*
- **How the loops are written matters.** Mirrored loops count twice (mps is mts read from the right, poly is atoi with 3 for 10), so 22 loops are fewer than 22 separate cases, and "7 need a companion" becomes 9 in another way of writing them. Two development loops (minsuffix, horner3) were twins of mts and atoi; the registration did not say so.
- **Supplied words that matter:** without the leaf -1 count-1s is lost, without the loop's own numbers atoi is lost (review).
- The frame "cut, read separately, combine", the six words and the list of patterns are mine.
- Nothing is kept from loop to loop. This is a search, not a learner, and no evidence on the wipe test.
- For loops with few states a plain table "start state to end state" does the same without any search; at least min, max, 2nd-min, is-sorted, 0\*1\*, line-sight and 0after1 are of that kind on these items (3 to 9 different effects, no longer growing with length).

**Not found:** mss, mts-p, mps-p, max-block-1. All were *refused*, none was answered wrongly. mts-p and mps-p were expected. mss is a textbook case that needs two companions. The search looks for pairs only if no single companion passes the test, and on lists this short a single one passed by accident. *That is not the whole cause: made to look at pairs anyway ([run after the result](after/pairs_always.txt), exploratory), the search still refuses mss. It then has 3,656 sufficient sets and tries only the 120 smallest. The reviewer wrote solutions for mss and max-block-1 inside the language, so the limits of my search missed them, not the language.*

**Correction to my registration.** I called the four controls loops "in which pieces have as many different effects as there are lists, so that no short summary exists". The conclusion does not follow: poly and atoi also show 81, 243 and 729 (726) effects for as many lists, and short summaries exist for both. For cube, sumsquared and quad the better argument is that the effect of n items is a polynomial of degree 3^n or 2^n in the starting value; ~~I have not proved that these stay different for long lists.~~ *Proved in the review modulo 10007 up to 8 items (cube) or 13 (the other two), beyond that by cited theorems for cube and measured for the others.* For maxmod the statement was false as well (57 of 81, 135 of 243, 304 of 729): ***it is no control at all**, long pieces forget their start. Three controls remain.* What R2 does show: in 26 loops the program never claimed an arrangement that was wrong on long lists.

**Forecasts:** #208 to #212 all came true (.88, .5, .85, .85, .75).

## Added 25 December, 06:20: the same search, companions listed only when needed (Astra's idea, exploratory)
My program always listed all companions first, even for loops whose own values are already enough. Astra moved the listing behind that test. I rebuilt the change myself ([program](../../experiments/lift/arrange_late.cpp), [output](after/late_listing.txt), [comparison](after/late_read.txt)): **all 26 decisions, rules and tests stay the same; the bill of the 22 loops falls from 10,459 to 6,665 million, 36.3%** (Astra on Linux: 31.6%, because max-block-1 cost more there). One measurement of computing time each: 101 to 59 seconds.
|loops|bill saved|
|---|---|
|11 finds without a companion|99.5% (3,331 to 16 million)|
|7 finds with a companion|**0**|
|4 misses|8% (only mps-p)|

So one percentage is no fair headline: it depends on how many easy loops the list holds. The search costs named above for finds without a companion were mostly waste of mine. The step was found by a person reading the program, not by a system. Astra also gives a sortedness rule that survives 0, with the same number of words: mul(mul(o_L,o_R),eq(min(l_L,c_R),l_L)); proved for all whole numbers ([check](../../research/reviews/CHECK_ASTRA_25DEC.md)).
