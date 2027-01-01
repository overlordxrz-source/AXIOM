# TWOPROOFS: does what is already proved decide which proof is cheapest? Stopped at the first count (1 January 2027)
Overlap: repeats the library of X18, GROUPS1, LIVE1 and gate C (Lean's core library); new: theorems proved more than once, thrown out as copies until now, are the subject.
**Nearest tried:** [GROUPS1](../../results/GROUPS1/READING.md), different now: two proofs per statement, so a choice of way exists.
Also near: FINDMAP (closed; no correspondence between two questions is sought here, the statements are identical); CHART (our own Lean proof about preserved quantities, another subject); LEANBALANCE (our own Lean proof about walks, another subject); LEANALIKE (our own Lean proof that best views of a made-up question are one idea; no library of proofs); X18 (does memory help one problem), ONLINE, DETOUR, SHARED_WORK, INTERACT (the same question on paper), FORESEEN_GROUPS (the open question this was to serve), PRICING (closed; no translation is priced here), LEANVIEWS, LEANALIKE, FIXEDPRICE, PRICERULE (best ways of made-up questions, proved).

[Plan with its stops, fixed beforehand](../../research/designs/TWOPROOFS_COUNT.md), [extraction](extract.lean), [count](count.py), [output](../../results/TWOPROOFS/count.txt).

|statements with two or more theorems named by people|756|
|---|---|
|one proof rests on the other|510|
|the same facts cited (more than .8 shared)|64|
|both cite nothing|67|
|**two really separate proofs**|**115** (200 needed)|

**STOP by the rule.** Prices were not computed, so nothing is known about the question itself. My forecast of .35 for 200 or more pairs was on the right side.
**What it does say:** in this library people rarely leave two separate ways to the same statement; mostly the second is a renaming of the first. 43 of the 115 pairs are about whole numbers (Int and Nat).
**Not checked:** statements that say the same in other words (the count needs the same expression), which would give more pairs but needs a judgement of sameness.
**What could still carry it:** Metamath's set.mm, for which the plan was first written (a collection that keeps second proofs on purpose). Needs the owner's yes to 52 MB. Same stops. Not reviewed.
