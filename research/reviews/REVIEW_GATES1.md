# Review of GATES1 (24 December 2026)
*Independent reviewer, no stake; own code, theirs not imported. Reviewed: [reading](../../results/GATES/READING.md), [registration](../preregistrations/GATES1.md). Scripts in brackets are not in the repository but in `/private/tmp/claude-501/s/578582102183/scratchpad/review_gates1/` (temporary).*

**In short**
1. **Every figure in the table is right, and dropping this world is right.** Two figures say less than they seem to: 85.8% becomes 13% when words are counted, and the 8.5% test cannot tell whether a problem gives its helper away.
2. **"Cannot both be met by counting tries, in *any* world" is wrong.** It holds where the only answer is right or wrong and calculating is free. A small world with other questions breaks it (section 3).
3. **What survives:** "the language cannot write it within the size allowed" is no evidence *by itself* once rivals may define helpers. Most of this was already in CARRIED_OVER, sections 3 and 5b.
4. **The three-account proposal is not yet a definition.** It has no pass mark, omits calculation and what we supply, and its amounts depend on the order of booking. As written, trying all 12 helpers blindly meets it.

## 1. The counts [classes.py, size.cpp, read.py, decomp.py]
- 14 classes, 12 with at least two inputs. All 12 helpers and the case without one recomputed at four inputs; all twelve table rows agree. Mean 7.913, largest 15; 65,478 shortened (99.9%); 56,218 with the definition charged (85.8%); class 25 saves 4.97 for 4 gates; test 5,550 of 65,478 (8.5%).
- The 85.8% is one helper alone, "a and (b or c)". Its table came only from the pair program (n4 was stopped on it), so the reading's cross-check did not cover the headline. Mine does.
- "Paid by the first one" is true of the average only: class 25 pays for itself on 55.4% of single functions.

|price|shortened, definition not charged|definition charged to one function|
|---|---|---|
|one gate per use (theirs)|99.9%|85.8%|
|**words: size = number of leaves**|96.5%|**13.0%** (8,490, all by xor); 13.4% if constants are free|
|leaves, definition charged one less|96.5%|31.9%|
|every symbol, operation names too|99.9%|39.5%|

Control: with words counted, "a and b and c" and "a and (b or c)" must save nothing, and they save on 0 functions. So the forecast "under 20%" fails at their price and holds at the word price.
- **The decomposition test is implemented as registered, but it is a poor measure.** *Always* answering "a and (b or c)", without looking at the problem, names a saving helper for 99.85%. Fixing one input of f and reading off the rest (up to 8 candidates) does so for 100%. Letting one input be used inside and outside the helper gives at least 53.5%, above the registered limit of half. On average 10.6 of the 12 helpers save, so "names one that saves" tests almost nothing. (It names a *best* one for 6.9%.)
- **Stop rule: applied as registered** (first half fires, second does not). But the first half could not fail: 14 classes is fixed on paper. The gate decided nothing the registration did not already contain. The 12 also assumes one helper at a time; singles and pairs are already 78.
- The registration file holds no forecasts; they are in the ledger, on time. "At least half" was entered at 45%, so it leaned slightly to "no". Calling it "my forecast, wrong" misstates it.

## 2. The factor 1/p [recog.py]
- **Right as an upper limit** if success can be checked, all helpers run side by side, and the told price includes building the helper. Calculation charged changes nothing then (this is section 3 of CARRIED_OVER with p = 2^−ℓ).
- **"Once per field" needs more: a failure must count against a helper.** Here it does. Keeping a helper until it fails wastes at most 11 searches per field, .4 to 5.9 on average. It often ends with a different helper that is good enough.
- With luck in it, *recognising* the helper can take far longer than 1/p suggests (trying the likeliest first; not a lower limit). 1,024 helpers, the right one solving half: 1/p suggests about 2,048 problems. Known at 99% after 2,030 if wrong ones solve 5%, 7,028 if they solve 25%; right 10% against wrong 5%: 60,509 instead of 10,240. The first success (problem 19, 4, 22) does not name the helper. Running all side by side for ever still costs at most 1/p times the told price, but then on every problem, not once.

## 3. The general argument [toy.py, bounds.py]
- **Where it holds.** Right/wrong answers, free calculation, one problem: every solver is an order, also one that rewrites itself midway (proof of 5b). There (b) and "not merely an order" do conflict.
- **Counterexample, counted in tries.** The answer is 10 random bits. Of 1,000 yes/no instruments 10 show those bits, always the same ones in a field; the others flip coins. A test reads one instrument or proposes one answer. *Capped at 11 tests per problem:* any order of answers, whatever its experience, 1.07%; any method without memory at most 1.2%; a learner *told* its instruments 100%. *Total bill, nothing told, practice charged, no cap:* a learner that finds its instruments on about 15 problems solves all 400 with 26,332 tests; any order needs 205,000, and with 26,332 solves about 51. (The best method without memory was computed only for a cap on each problem: 66 tests, at most 12.2%.) It pays from about 50 problems on.
- **What it refutes:** "in any world". Not "gains from experience *alone* are an order", for here experience says what to ask and the problem answers. But that is the interesting case, and "alone" leaves it out.
- One may call this "a better order over helpers". Then everything is one, as 5b already says of programs, and the sentence excludes nothing. Definition (b) says "budget", not "tries", and requirement 9 already allowed other questions and charged calculation. So "the wrong search" does not follow; only the third way in requirement 9 falls.
- **Short but expensive helpers are missing from "short / long".** A table for discrete logarithms (group of 1,000,002) has a short recipe but costs 100,000 steps. With it every problem takes at most 11 look-ups; a fresh start with 100 steps (standard method, half table, half search) solves .25%. The table is paid back after about 70 problems. Tries are equal, bits nearly none, the gain is all *work*. The same holds for any helper that only makes *checking* cheaper: same order, same number of tries, smaller bill (argued, not tested). So tries are the wrong currency there. Even/odd rules, where definitions are known to shorten proofs exponentially, are of this kind (from memory, not checked); but rivals may define those too, so they do not rescue the language criterion.
- **The list (i) to (iii) is incomplete and overlaps.** Missing: *calculation* (CARRIED_OVER, point 3, still had "asking and calculating"), the *statement* of the problem, and *what we supply* (the language sets p; in K0 the rule for asking was supplied). Paying steps (ii) are answers from problems, not a source of their own. The later three accounts are a different list again.

## 4. The proposal
- **Not additive.** In the toy, experience alone says nothing about the answer, readings alone next to nothing, both together all 10 bits. Whichever is booked second gets everything.
- **Measurable only for a learner that states its chances.** For others, 30 bits cannot be measured by repeating runs; only removal tests remain, and they need not add up.
- **Trivial systems pass.** Trying the 12 helpers here: nothing stored; without the helper 5% instead of 100% of functions fit into 4 gates; 3.6 bits, all "blind"; rivals may define. An editor changing one word of a stored rule passes too. No point says how much must come from where, or that rivals must be beaten.

## 5. Strongest version I believe
> That the starting language cannot write the answer within a size is never enough by itself: a rival that may define helpers pays at most 1/p times the told price if success can be checked, and only once per field if failures also count against a helper; p is set by the language we supply. With right/wrong answers and free calculation, experience can only improve an order. With other questions, or calculation charged, it can do more, and there capability 3 can be tested.

**Such a test needs:** (1) the total bill, practice and calculation included; (2) language and rivals frozen: blind definer, word-level editor, the same experience used only as an order, a fresh start with the same questions; (3) the helper on the table, not stored and not a small edit of something stored; success vanishes without it, and separately without the experience; (4) a margin over *every* rival, fixed beforehand. Bits can be reported besides: the chance of drawing *any working* helper before and after each source, in both orders, with work and supplied parts listed separately. They describe; they do not decide.

## Not checked
Helpers of four inputs, several helpers at once (78 is only a count), fields of real problems, the literature on proofs with definitions, arXiv 2603.08033. The toys are mine and made to break a general sentence; they do not show that a natural world of this kind exists.
