# ARRANGE1: a small search finds for 18 of 22 textbook loops how to read a list in pieces (25 December 2026)
*[Registered before](../../research/preregistrations/ARRANGE1.md) · [score](score.txt) · raw: [full](arm0.txt), [no companions](arm1.txt), [blind](arm2.txt) · [work](work.txt). Run once, seed 1. **Not yet reviewed.** Question B of Astra. A rediscovery of known results, not a new method.*

**All three rules met.**
|rule|result|
|---|---|
|R1: at least 14 of 22 loops right on 40 new lists of 1,000 and 4,096 items|**18 of 22**|
|R2: no false find among 22 loops and 4 controls|none in any arm|
|R3: at least 5 found only with a companion (an extra running value the search invents)|**7**: mts, is-sorted, atoi, balanced, 0\*1\*, count-1s, 0after1|
|R4, described only: companions drawn blindly|**17 of 22**|

**What it does.** It sees a loop only on lists of up to 6 items (8 for 0/1 lists), finds which running values two pieces must hand over and how to join them, and tries 18 patterns of joining. When waiting is free it keeps reading left to right; when waiting is dear it joins in pairs. A list of 4,096 items then takes 12 rounds of joining instead of 4,096 steps in a row. The rule is found on lists of at most 8 items, checked on 20 lists of 64, and is then right at 1,000 and 4,096, because it does not depend on the length.
*Example (balanced brackets):* it invents "the lowest depth reached so far inside this piece" and the rule "left depth plus lowest depth of the right piece must not fall below zero".

**What it costs.** Total work goes **up**, by 1.3 to 3 times (median 2): shorter waiting is bought with more calculation. The search itself costs 117 million to 1.2 billion word applications per loop. If one step in a row costs as much as one word, it pays back after about 5,400 to 99,000 lists of 4,096 items.

**What this does not show, and what I supplied.**
- **Inventing companions is not the hard part here.** 200 blindly drawn ones do nearly as well (17 against 18). What carries the result is the supplied test "do both pieces' values decide the whole?" and the listing of short rules.
- The frame "cut, read separately, combine", the six words and the list of patterns are mine. That pairs win when waiting is dear was to be expected from any such list.
- Nothing is kept from loop to loop. This is a search, not a learner, and no evidence on the wipe test.
- For loops with few states a plain table "start state to end state" does the same without any search; at least min, max, 2nd-min, is-sorted, 0\*1\*, line-sight and 0after1 are of that kind on these items (3 to 9 different effects, no longer growing with length).

**Not found:** mss, mts-p, mps-p, max-block-1. All were *refused*, none was answered wrongly. mts-p and mps-p were expected. mss is a textbook case that needs two companions. The search looks for pairs only if no single companion passes the test, and on lists this short a single one passed by accident.

**Correction to my registration.** I called the four controls loops "in which pieces have as many different effects as there are lists, so that no short summary exists". The conclusion does not follow: poly and atoi also show 81, 243 and 729 (726) effects for as many lists, and short summaries exist for both. For cube, sumsquared and quad the better argument is that the effect of n items is a polynomial of degree 3^n or 2^n in the starting value; I have not proved that these stay different for long lists. For maxmod the statement was false as well (57 of 81, 135 of 243, 304 of 729). What R2 does show: in 26 loops the program never claimed an arrangement that was wrong on long lists.

**Forecasts:** #208 to #212 all came true (.88, .5, .85, .85, .75).
