# Review of KNOWN1, stage 2 (packet of 26 December 2026, part B)
*Independent reviewer, 26 December 2026. Nothing in the repository was changed except this file. Scratch: `rev_b` (recount `mine.py`, estimate `fold.py`).*

**Overall: ESTABLISHED WITH CAVEATS.** "At least 75" holds. "94" is one point in a range, "firm" should be dropped, and "hold" means "the same under the usual idealisation, with a page that links the two *kinds* of things".

## Table rows
|row|verdict|evidence|
|---|---|---|
|rule and changes|PASS|Each change was committed before the count it applies to. The 03:37 rule (6ebb05c) precedes the answers of batches 8 to 11 (first file 06:55, last 07:13). Audit claims were written 03:28:23, verdicts 03:36.|
|count|PASS|Output identical to `stage2_full.txt`: `hold 111 of 165, without arguable 103 \| times 22/24: 94.4 -> ENOUGH \| times .74: 76.2 -> FIRM (firm needs 101.4)`|
|side numbers|PASS|Output identical to `stage2_robust.txt` (100 rules, 91.7 / 74.0; 71.5; 74 to 110, .97)|
|audit|PASS|`refused: swapped sources 4 of 4, one-sided pages 4 of 4 -> counts`; `upheld 22 of 24 (stated 22, same 24); audited number 75 of 82` (with batches 1 to 7 only; with all eleven it prints 102 of 111). Redrawing gives the same 24 cards.|

**Own recount, own code:** 165 checked, 111 and 103 hold; 82/110 against 29/55, Fisher p = .0079; planted 22 of 22 and 22 of 22; 103 different source pages. All agree.

## Attack points
**1. Rule moved after a result? PARTIAL.** Not in its favour: of three readings (75.2, 73.3, 70.6) the author took the one that failed. But the final rule was written *knowing* 22/24 and 77 held. Only 5 of 55 further cards were needed, so it could hardly fail. The write-up half says so.

**2. Is 22/24 fair for batches 8 to 11? PARTIAL.** The premise "their checkers were stricter" is not shown. The task text was the same from batch 2 on, apart from one sentence on filters. A lower yield can also mean less luck in searching. In my small draw the late yeses were no cleaner than the early ones (3 of 12 without both fields named). The verdict does not need the factor there: 70.6 from the early part plus the 9 late cards I confirmed outright is 79.6.

**3. Twelve late cards (seed 5813, from the 26 without arguable ones). PARTIAL.** Pages were read with the summarising tool; seven also by word search in the raw text.
- *Page links these two things (9):* 147, 211, 207, 169, 141, 150, 182, 159, 192. Generous: 141 (a "foggy atmosphere", not sunlit clouds), 192 (a gas filter and orchard trees).
- *Page links only the general kinds (3):* 196 (engineered flow networks; no pipeline, oil or yearly cost in the raw text), 168 (two surfaces with bonds; no rubber in the abstract), 171 (small solid particles; no drug).
- A further search (196, 168) or page (196, 171) found nothing better.
- The auditor was not consistent here: it refused 100 and 026 on this ground but upheld 017, noting that mantle rock and rubber "are not named".
- *Relation:* the same in all 12. Exact as it stands in 211, 207, 182; in the other nine only under an idealisation (147: the page itself limits Bell's form to weak force; 192: equal infectiousness; 159: a model of behaviour, not a law).

|reading of my draw|late share|estimate|pooled lower end (Wilson)|
|---|---|---|---|
|strict, 9 of 12|.75|90|73.5|
|general kinds allowed, 12 of 12|1|97|84.3|

"Enough" survives both; "firm" fails the strict one.

**4. The same rule twice? PARTIAL.** I read all 103. 007 and 181 are both plain power laws: one rule. 039/139 and 018/155 are doubtful; the frozen rule says "in doubt the same", so 100 is the better count. I would also question 053/061 (closed loop, 1/(1-f), and its blow-up at f = 1) and 139/211 (two laws of one circuit). Floor about 98: times 22/24 is 89.8, times .74 is 72.5. Enough, not firm.

**5. Anything stronger than the numbers? FAIL, in four places.**
- *The idealisation caveat names the wrong cards.* Of 156, 157, 170, 183, 188, 190, 206 only 156 and 206 are among the 103; the other five failed for lack of a source. At least 15 others that are among them carry such conditions in the checkers' own formulas (006, 010, 056, 094, 104, 111, 150, 153, 171, 181 and more). Idealisation is the normal case.
- *"About 75 to 110":* the program says 74 to 110, and 71.5 if all checkers had been like the last four.
- *COARSE_LOOK, "About 94 different sourced links can be had":* no range, no "different" correction. A link is also not yet a set.
- *"Firm by the letter":* true, but it falls with 100 rules or with my strict draw.
- Small: "60 builds" in batches 8 to 11 are 57 (55 checked).

## Premises I think weak
- **"Same" was never really tested.** It is 1 for all 165 natural cards and all 32 audit claims; only 8 different planted false links show it can say no. In effect "holds" counts "a page was found".
- Namers, mergers, checkers, auditor and I are one model family; shared errors stay invisible.
- 22/24 rests on one auditor and a sample that included arguable cards (19 of 21 without them, .905: no real change).

## Not done
No failed card was re-searched, so missed links are not estimated. The APS page showed my browser a bot check; I left it, and card 168 rests on the page tool's reading of the abstract. No safety filter refused anything.
