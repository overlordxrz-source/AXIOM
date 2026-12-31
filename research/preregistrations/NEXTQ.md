# NEXTQ: is "what to ask next" decided by the same thing in every field? (31 December 2026)
**Asks:** the second half of the Vagalinski Conjecture ("which ways are best is decided by hidden structure that problems from unrelated fields share"), for one kind of problem: finding something out by yes/no questions, average number of questions counted. Here the best way is known *exactly* for every problem.
Nearest tried: [TABLES1](TABLES1.md), different now: TABLES1 let a chooser trained on other fields pick among eleven ways to fill a table (6.6, 3.9, 6.8% saved, five tries did as well) and the best way was unknown; here the best is computed, the price of every choice is exact, and one control has no field at all. Also near: [SKIP1](SKIP1.md) (no job for a recogniser of the sort of rule), [LOOK2](LOOK2.md) (build of the rule foretells the cheapest *kind* of asking worse than a count), CROSSLOOK, CLOSECALL1 (traits did not carry over), [ONEIDEA](../foundations/H1/ONE_IDEA.md) (exact best ways). **Not** a crossing of look and build: every field is handed over in one common table (worlds, answers, result), so nothing is said about finding the common form.
**Published nearby** (one search, abstracts): asking the most influential question first is known to give trees of size about s^O(log s) against best size s, with matching bad cases (Blanc, Lange, Tan 2019). So bad cases exist; whether natural problems of many fields are such is not answered there.

## Measures and rivals
- *Decides*: chance that changing this one answer alone changes the result (0 where the changed world is impossible). *Tells*: uncertainty about the result taken away (bits). **Sum** = both added, the short common description, one number per question and state.
- *By lot*: any question that can still matter. *List*: order fixed once at the start by the sum. *Sum30*: the sum from 30 worlds drawn by lot instead of all (side measure, first 20 problems of each field, decides nothing).
- *Networks* (same small net, nine traits of a question, each also relative to the best in its state; 560 problems, 3,000 steps, one seed): trained on the seven practice fields (**far**), on **no field** (rules by lot), on far with the losses **dealt by lot** (control), and on the **own** field (other problems of it).
**Practice** ([room](../../results/NEXTQ/room.log), [practice](../../results/NEXTQ/practice.log)): seven fields, used to choose the sum, the traits and the net. Extra over the best way: by lot 40%, decides 2.3%, net from the other six 0.7%, own .5%.

## Test
Ten new fields ([code](../../experiments/NEXTQ/fields_new.py), written before any problem of them was drawn): signposts, diagnosis, board, percolation, machine, game, automaton, row, puzzle, jobs. 100 problems each, 7 to 9 questions (game sometimes 6), best price at least 1.2. One run of [test.py](../../experiments/NEXTQ/test.py). The unit is the field.
- **C1, a short common measure nearly decides:** the sum gets at least .80 of the avoidable (from *by lot* down to best) in at least 8 of 10 fields.
- **C2, more carries over than one measure:** the far net is cheaper than the best of the three simple measures (picked afterwards, for each field) in at least 8 of 10, and its mean extra is at most 2/3 of theirs.
- **C3, the field itself adds little:** far reaches at least .75 of the gain of own over those measures.
- **C4, what is it that carries over?** Gain from *no field* against gain from *far*: at least .75 → a general law of asking questions, not something fields share; at most .25 → fields share something that rules by lot lack; between → both.
**Reading, fixed now.** C1, C2, C3 hold and C4 ≤ .25: support for VC's second half in this kind of problem. C1 to C3 hold and C4 ≥ .75: the best way is decided by one law for all fields, but *shared hidden structure of fields* is not needed to explain it. C3 below .25: against it here, each field has its own.
**Control:** the net with losses dealt by lot must not beat the simple measures.

## Forecasts
C1 holds 75%. C2 holds 70%. C3 holds 75%. C4: at least .75 45%, between 40%, at most .25 15%. Worst field for the sum: signposts or automaton (50%). Mean extra: by lot 30%, sum 2.5%, far .9%, own .6%, no field 1.1%.

## Limits known beforehand
I chose the fields and the traits and knew the measure while writing them. The traits are worked out from the full table, which costs far more than it saves; only sum30 is cheap. At most 9 questions. Nothing here finds the common form by itself.
