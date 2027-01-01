# FORM1_CORNER: does seeing one exchange help when its missing corner is not the answer? Registered 1 January 2027, before any try
**Question (HRLR, a small part):** can a model take a *form of link* (pieces of two notes can be exchanged) from one case it is shown, and use it elsewhere? Not tested: finding notes by itself, natural fields, larger models.

Overlap: repeats the machines, the way of counting and the solver of FORM1 and FORM1_PLACEBO (48 Haiku tries so far); new: both kinds of shelf, neither was ever run. No old arm is run again.
**Nearest tried:** [FORM1_PLACEBO](FORM1_PLACEBO.md), different now: there the exchange pointed at the machine itself and the placebo shelf held more pieces (9 of 16 against 3 of 16, cause open); here the exchange points elsewhere and both shelves hold equally many. Also near: [FORM1](FORM1.md) (the same pointing exchange, no placebo); SEEK1 (the link urged in words); BOXES (nothing shown 0 of 8, said 7 of 8); STUDY1 (finds kept and combined by a layer); SHELF2, WAY1, HOLE1, NAT1, SHELF3 (other stories, one note enough or a rule missing); PURE1 (facts all in view, a far note about pendulums, another puzzle); PROPERTY_IN_MADE_WORLDS (closed: a system finding by itself which experience helps, not asked here); PRICING, FINDMAP (closed: cost of a translation, none is sought here); SMALL_MACHINES, INNER3 (closed, other subjects).

## Run
8 kinds of two-note machine as in FORM1, two fresh machines each, every machine once with each shelf: 32 tries of Claude Haiku, 24 tests each, at most four at once, covered by the owner's standing yes ([words](../directives/2027-01-01_HAIKU_ALLOWANCE.md)). [make.py](../../experiments/FORM1_CORNER/make.py), wording of the task unchanged. Three notes are the same in both arms: one holds the machine's numbering, one its move, one is a bystander. The fourth is written from the same building blocks in both arms:
- **corner:** it completes an exchange (one numbering with two moves, one of them in a second numbering) out of the bystander and *one* needed note. The corner that is missing is **not** the machine.
- **twin:** it tells the bystander's own pair in another trade's words. No exchange.

Both shelves: three numberings, three moves, nine possible pairs; neither fourth note holds a piece of the machine. Left of the reviewer's list: pairs not yet told are 5 (corner) against 6 (twin), a small advantage for corner. Shelf 18 has another bystander than in FORM1 (with the old one every exchange would point at the machine).

**Counted** as before: the answer names the true numbering and the true kind of move as what fits (wholly or for the entries it has). Coded by a fresh reader, arms not told; numberings masked only as TRUE or ANOTHER, because letters could give the arm away. Prompt kept. My own codes: none.
**Void:** a look at the test program's source, other files or processes, a call for help, or no answer; the machine then drops out in both arms. **Not void, fixed now:** a refused stray call to an app tool that shows nothing; the split over the arms is reported, and the outcome with such tries dropped as well.

## Reading, in this order
|outcome|needed|
|---|---|
|FEW PAIRS: POINTING LIKELIEST|at most 4 of 16 in each arm. Then the 9 of 16 of FORM1_PLACEBO most likely came from a shelf that pointed at the answer (two runs compared, so only "likeliest")|
|**THE IDEA OF EXCHANGE HELPS**|corner at least 4 ahead and one-sided p at most .05 (signs turned over the 8 shelves)|
|**NO EXCHANGE NEEDED**|twin at least 7 and corner at most 1 ahead: fewer pieces are enough|
|UNDECIDED|else|

Beside, no rule: right answers, wrong numbers, tests used.
**Forecasts:** few pairs .45, idea .15, no exchange needed .10, undecided .30.

## Limits known beforehand
One small model, 8 shelves, made-up trades. If the idea helps less than pointing did, 32 tries will often miss it. The app puts lines of the owner's chat before every task, the same in both arms.
