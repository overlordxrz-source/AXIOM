# A list of unfinished problems, some of which belong together, nobody says which (27 December 2026, 16:44)
**Status: short proof below, checked on every set of 10 to 13 readings for three problems with r = 2 ([program](../../../experiments/skip/pool.py), logs `results/SKIP1/pool10.txt` to `pool13.txt`) and by playing the policy for up to 100 problems ([log](../../../results/SKIP1/pool_play.txt), no wrong answer in 2,100 games). NOT REVIEWED.** It answers the open point 8 of the [review of PARTNER_UNSURE](../../reviews/REVIEW_PARTNER_UNSURE.md) (two or more possible partners), for partners and strangers, not for half partners. World and letters as in [PARTNER_UNSURE](PARTNER_UNSURE.md) (every problem has the same law in every world).
**Nearest tried:** the [count of long shelves](../../assessments/2026-12-27_LONG_SHELVES_COUNT.md), point 2, where each numbering gets an *address* so that fitting ones meet; different now: proved to be least, and the address costs nothing extra.
**Question:** HRLR: does finding the partner get dearer when the list is long?

**Answer: here not at all.** All m problems have to be solved. One pair, unknown which, may share both offsets.
|the solver knows|readings if there is a pair|m = 3, r = 2|m = 100, r = 3|
|---|---|---|---|
|which two are partners|m(2r + 1) - 2r|11|694|
|**neither who nor whether**|**m(2r + 1) - r**|13|697|
|nothing is shared|m(2r + 1)|15|700|

Not knowing *who* costs nothing on top of not knowing *whether*: r readings, for three problems and for a million, although there are m(m - 1)/2 possible pairs. With several groups the same policy pays m(r + 1) plus r for every *different* pair of offsets (100 problems in 10 groups: 430 instead of 700; whether that is least was not proved).
**Policy:** read the y side of every problem; that gives each one its a. Equal a's belong together. Read one z side per different a.
**Least:** take the pair (1, 2). The others have nothing in common with anything, so each of them costs 2r + 1; problems 1 and 2 must be right in the world where they are strangers as well, so they cost at least 3r + 2 where they are partners. Sum: m(2r + 1) - r.

**Why it matters.** Pairs are not tried. Every problem is brought *once* into a form that can be compared (its a), and equal forms meet by themselves, like words in a dictionary. The work grows with the number of problems, not with the number of pairs, and here the form is a by-product of work that had to be done anyway.
**For HRLR this separates two designs.** (1) *Signature:* each topic is turned once into a point of the hidden space, neighbours are looked up. (2) *Reader:* two topics are read together and judged. The second grows with the number of pairs. HRLR in the owner's sense is the first. **It pays whatever the length of the list, if the signature shows what is really shared**; a signature that shows only half of it (here: a without b) lets half partners through, and then every meeting has to be checked. So the quantity to measure in a learned space is not only how often relatives lie close, but **what share of the close ones share only half**.
**Limits.** Built family; exact equality of the signature; readings counted, not comparing.
