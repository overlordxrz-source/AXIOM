# Review of FIXEDPRICE (1 January 2027, independent reviewer)
**Verdict: stands with caveats.** Both Lean statements are true, proved and not empty. The caveats: the conclusion about PRICERULE is worded too strongly, the price matters only beyond the plain average, and the checker has a new hole (this proof does not use it).

Programs and logs: [experiments/FIXEDPRICE/review/](../../experiments/FIXEDPRICE/review/).

## 1. Statements: PASS
- Committed at 954c17ac (03:03), before the proof at 8a16873d (03:15). Spec, PriceSpec, FixedSpec, the registration and look.py are unchanged since; the hash in check.py fits. The commit order shows when things were committed, not that no proof had been tried.
- They say what the plain sentences say. BestWay: right in every world, and no right way costs less in total, all worlds equal. "Three or fewer" includes 0.
- Not empty: I proved in Lean ([Extra.lean](../../experiments/FIXEDPRICE/review/Extra.lean)) that each of the two prices does have a best way for the example. Only the common one is missing.
- phi 0 adds the same amount to every way, so it cannot matter here. Repeated questions are allowed in the statements and covered by the proof; they never help when the price rises.

## 2. Proof and checker: proof PASS, checker PARTIAL
- Only the three standard axioms. `decide +kernel` is computed by Lean's kernel and adds no axiom. The `_root_` names are the intended theorems. No macro, axiom, option or file access in FixedSpec or FixedProof.
- Full check.py run once by me: exit 0, 23 of 23 wrong versions refused, output equal to check.log.
- My attacks ([log](../../experiments/FIXEDPRICE/review/attack.log)): a local `PriceMattersAtFour := True` inside the namespace Fixed is refused by FixedCompare. Local `BestWay` and `Strict` are refused too, because the proof breaks.
- **New hole:** a proof file that puts its own "Lean" package into the build folder **passes everything** with `axiom cheat : False`: comparison, axiom check, replay and list. FixedCompare and AxiomCompare then import the false package, and the replay does not object to an extra axiom. It takes intent, not an accident. Suggested repair (not tried): do both comparisons in a fresh folder that holds only the expected finished files, refuse any unexpected file, and refuse any other axiom in the export.

## 3. Count: PASS
Own program, other method (all undominated ways per question, [recount.py](../../experiments/FIXEDPRICE/review/recount.py)): 0 of 4, 16 and 256 for one, two and three things; **7,920 of 65,536** (12.1%) for four. For three things also confirmed by listing every way up to depth 3, repeats included.
For **all 7,920** there are two *strict* prices with no best way in common. So the README's wording is right and could be stronger.

## 4. How much is lost: small under plain prices, and it hangs on a tie
- In the example **both ways cost 48, so both are best on average** (in Lean). The average price does not separate them. The same kind of tie occurs in 6,768 of the 7,920.
- Under d^2, 2^d, sqrt d and early, *some* way that is best on average is also best, for all 7,920: loss 0. Whoever picks the wrong one of the tied ways loses:

| price | example | 7,920: mean | 7,920: most |
|---|---|---|---|
| d^2 | 5.3% | 5.1% | 11.1% |
| 2^d | 12.5% | 12.8% | 28.6% |
| sqrt d | 0.7% | 0.7% | 1.5% |
| early (3, 3, 3, 1) | 6.3% | 5.6% | 12.5% |

- So: nothing with the right tie-break; otherwise small to moderate. Over all questions multiply the means by 0.12.
- It is not small for extreme prices. With a last question 1,000 times dearer, even the luckiest choice loses in 1,152 questions. Over all strict prices the loss has no limit for 384 questions, where every way that is best on average sometimes needs four questions although three would always do.
- **early** was made to fit, but the effect is not contrived: d^2 and sqrt d already have no common best way, in the example (in Lean, with 1000 sqrt d rounded down) and in the same 6,768 questions. What matters is whether later questions get dearer or cheaper.

## 5. "So PRICERULE's theorem needs the free choice of representation": PARTIAL
- Not justified as written. PRICERULE's registered theorem is about *representations*. If only one is allowed, "one idea at every price" is trivially true. FIXEDPRICE is about *ways to ask*. What fails without rewriting is the matching statement for ways (`one_way` in PriceExtra).
- "Needs the free choice" also suggests all of it. With xor views only, earlier counts found one best way for all prices for everything up to four things (not rechecked by me).
- Better: "Without any rewriting, the matching statement for ways to ask holds up to three things and fails at four."

## 6. Strongest fair sentence
"For a yes/no question on three yes/no things or fewer, asked as it stands and with all worlds counted equally, one way of asking is best for every price that rises with the number of questions; with four things this fails for some questions (by count 7,920 of 65,536), for example between d^2 and sqrt d."

**May not be said:** that the plain average misleads at four things under ordinary prices (some average-best way stayed best under all four); that the loss is large in general; that it happens for most questions; that all renamings are needed; anything about five or more things, unequal worlds, or shared structure. Nor "the best way depends on the price from four things on" without "for some questions".

## Not checked
Novelty; the older theorems beyond the checker run; the xor-view counts; five or more things; unequal worlds; the repair of the checker. Files I was told not to open were not opened.

## Run after seeing results
The Lean guards (both best on average, d^2 against sqrt d) were written after my recount showed the tie. log(1+d) and the 1,000-fold prices were my additions to the list asked for. The attacks were chosen after reading check.py.
