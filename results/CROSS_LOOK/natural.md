# NATURAL: does a hidden structure measured on textbook problems foretell the best method in a field left out?
*28 December 2026. Exploratory, not registered, not reviewed. Problem list from memory.*

**Verdict: do not run this as it stands.** Structure is readable across fields, but its lead is not secure without a known theorem's cases, and simply trying the methods on small cases is a serious rival.

**Question.** VC, second half: do problems of unrelated fields share a hidden structure that decides which method is cheapest?

**Nearest tried.** LOOK2: one puzzle world; a plain count beat the rule's build. SAME_MAP: same laws, same bills. X9: ordering rules from several fields. HANDOFF lists the crossing over fields as never done. New: 27 problems from six fields, each with its own data and test, steps counted.

**Set-up.** Form: things with a worth; choose the worthiest allowed set. Fields: graphs, timetables, text, geometry, whole numbers, packing; two densities, two kinds of worth: 108 cases. Methods: best first; best first with one repair; table of subproblems; meeting in the middle; search with cutting off. (Halving left out.) Best = fewest steps among methods right in at least 90% of a case's instances.
Structure, seen only through "is this set allowed?" on 10 things:
- **Exchange:** how often a smaller allowed set can take a thing from a larger one.
- **Width:** how many different situations the first half can leave for the second.

Foretelling: three nearest cases from the other fields.

**First count** (`scratch/vc_cross/natural_run.py`; problems `natural_fams.py`; outputs `natural_read.txt`, `natural_more.txt`, `natural_more14.txt`). Control: the three exact methods matched full listing (same front-ends) on all 959 small instances; an earlier disagreement exposed one wrong front-end, repaired. At 20, 13 instances and one case dropped out.

|share foretold right|20 things|14 things|20, no theorem cases|14, no theorem cases|
|---|---|---|---|---|
|most frequent elsewhere|.57|.25|.70|.28|
|look (raw input)|.64|.44|.69|.34|
|number of allowed sets|.65|.37|.68|.31|
|**structure**|**.72**|**.40**|**.77**|**.31**|
|winner of a small run|.66|.58|.59|.49|

- **Winners differ enough? Not at 20:** table .57, best first .22, cutting off .16. At 14 yes: .38, .34, .23 (three instances per case, noisier).
- **Readable? Yes.** Structure dealt out at random: .41 at size 20 (95% of deals below .52).
- **Look and structure disagree** in 46 of 107 cases at 20 (structure right 25, look 16), 68 of 108 at 14 (20, 24).
- **Crossing, pairs from different fields, size 20:** same best method in .42 with structure near and look far, .15 with structure far and look near, .38 overall. Without theorem cases: .52, .32, .51. *Different* structure warns; *equal* structure barely promises.
- **Against the small run the sign flips.** Without theorem cases: +.18 [+.03, +.33] at 20, -.18 [-.33, -.03] at 14.
- **The theorem does much of it.** In five problems exchange always works, so best first is right (Rado, Edmonds). Without them, structure minus most frequent is +.07 [-.06, +.21] at 20 and +.02 [-.12, +.18] at 14 (95%, over problems).
- **Cost** (median steps): measuring 1,385, small run 2,767, solving one full case 1,722. 

*Forecasts:* three winners .60: missed at 20, met at 14. Readable .90: yes. At least .15 over most frequent .55: missed by a hair (16 of 107, 16 of 108). Better than look .70, than small run .20: both yes at 20 (within noise), no at 14.

**Strongest rival.** The "structure" is a small trial run in disguise: width follows the table method's relative bill on the same small cases (rank correlation .89), and exchange nearly says whether best first is right. The small run also loses least when wrong (cost x1.14 against x1.35 at 20).

**If tested anyway.** At least 80 problems, listed by someone who knows neither methods nor measures; theorem cases and problems that are one in disguise reported apart; two sizes; the small run given equal steps.
- **Refutes this form:** outside the theorem cases structure is no better than the most frequent winner, while a small run is.
- **Supports it:** structure beats most frequent, look *and* small run at both sizes, intervals over problems above zero.
- **Changes:** refuted: "structure" must mean more than exchange and width. Supported: a short description that carries over fields, a target for HRLR. Beats look but not small run: "try small", not "see structure".

**Cost.** About 1 hour of computing (scaled from this count's 170 seconds), 1 to 2 hours of agents' work and review (a guess).

**Probability.** Full support: **.08**. Beating only look and most frequent: .30. This concerns these two measures, not all of VC.

**Weakest point.** I wrote by hand, per problem, what the table must remember. That *is* finding the structure, and its cost is not counted. I also knew the methods when listing the problems. Better question: can a program find that memory itself, and does it save work in another field?
