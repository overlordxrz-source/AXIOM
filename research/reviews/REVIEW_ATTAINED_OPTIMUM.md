# Review: "When does every question have a cheapest route?" (25 December 2026)
*Independent reviewer; nothing existing changed. Note: [ATTAINED_OPTIMUM](../foundations/H1/ATTAINED_OPTIMUM.md). Exact checks: `results/ATTAINED_OPTIMUM_review/` (illustration, not proof).*

**Verdict: both statements are proved, "if" and "only if". Four sentences drawn from them must be repaired; the rest is wording or true.**

## The two statements
**My own proof.** Let c be the least price above 0. A bill below (n+1)c is 0, or one price p plus a bill t below nc. If p + t falls without end, some endless part has p never falling, so t falls without end. By induction no bills do: (1). In the same way a fixed bill p + t allows only finitely many p, each with finitely many steps, and t has finitely many routes by induction: (2). "Only if": the note's examples suffice.

**The note's proof is correct, line by line.** Small gaps: c exists only if some price is above 0 (else all bills are 0); the empty route is not mentioned (both statements survive it); "list of steps" should be "set"; "only if" needs *every* non-empty set of routes to count as a question.

**Attempts to break it failed**, in all the cases asked for. With 2 − 1/n, bill 5 has exactly 10 routes of up to 3 steps. With 1 + 1/n the cheapest single step keeps falling.

## Must be repaired
1. **"Programs priced by … running steps": wrong.** With unused code added, infinitely many programs share one running time; N can be infinite. *Write: by length, or length plus running steps.* *"Digital machines"* is true under the general condition just before it, for one fixed machine and price list. For running time alone a cheapest route still exists, but N can be infinite.
2. **"It cannot hold … continuum": too strong.** If every setting costs 1, every question has a cheapest route; only "finitely many" fails. *Write: (2) cannot hold; (1) fails too if the prices are uncountably many.*
3. **"Trying routes in order of their bill finds a cheapest one": wrong if "listed" allows an endless list, as the note's conditions do.** With prices 2 − 1/n infinitely many routes cost less than 2, so a single valid route of bill 5/2 is never reached. No cleverer search always works: let step n be valid if a machine halts exactly at its n-th step, and add a valid step of price 2; the cheapest would decide halting. *Add: only finitely many steps up to each price; none free; a valid route exists; bills can be compared exactly.*
4. **"Closed, bounded range … no downward jumps": wrong as written.** Bill 1 + x on [0,1] with only x > 0 valid has no cheapest. Nor has 2 − x for x < 1 with 2 at x = 1, which jumps only upward. *Write: the valid settings of finitely many knobs form a closed, bounded set, and the bill at a limit is never above what nearby bills tend to.*

## Wording
1 + 1/n has no *least* price, only a floor (also in HYPOTHESES). · Finitely many steps are enough for (2) only if none is free. · Blum's cost *is* defined; what fails is "best on all large inputs".

## Against HYPOTHESES
No contradiction on bills. But the inserted "every question has a cheapest route exactly when" clashes with "No valid route: N = 0"; add "with a valid route". By plain count N = 0 also fits 1 + 1/n; say which case is meant. Largest-step bills: (1) stays true, N is infinite for a, aa, aaa … The older, stricter condition does allow the search of point 3.

## Known?
Yes, both "if" parts: B. H. Neumann, Trans. AMS 66 (1949), restated and proved by [Haddad](https://arxiv.org/abs/2203.01119) for strictly positive elements. I did not read the original, and found no source for the exact "if and only if".
