# Counting stairs: draft (23 December 2026, night)
*Draft, nothing run, nothing registered, no learner. **After the [review](../reviews/REVIEW_CARRIED_OVER.md):** (1) count B must also report whether field B has stairs of its own, since a large gain needs them in A and not in B; (2) "a shuffled order always looks worse" is false for one of the reviewer's three measures (190 bits in true order, 182 shuffled); (3) disclosure: the reviewer opened Lean's core library for the lengths of 300 definitions before these controls ran, no forms were looked at. Replaces the count proposed in section 7 of the [ceiling note](../foundations/H3/CARRIED_OVER.md), which has four faults (below). That note is with a reviewer and stays untouched until the review is in.*

## What was wrong with my first version
1. **"Cheap only by stairs" is too strong.** It holds when a try says only right or wrong. [Gate K0](../assessments/2026-12-23_WHEN_EXPERIENCE_CAN_PAY.md) built automata with 46 classes in the median, some hundreds of bits written out, in about 13,500 moves, because it *asked the machine questions* instead of guessing. So there are two cheap roads to a long description: **stairs, and questions that reveal it piece by piece.** (In K0 we supplied the rule for asking. Finding such a rule is open, and is itself a way of discovering.) A limit of 40 bits for the description would stop exactly where the second road works.
2. **Wrong level.** "How long is a kind, given the earlier kinds" measures the value of *keeping* kinds. For capability 4 the kinds are wiped.
3. **Settled by construction.** In a library written by people a shuffled order always looks worse, and unfolding everything makes "without them" huge.
4. **Reward was missing.** A rung helps only if it already pays before it is needed for something else.

## The count, in two separate questions
**Collection for the exploratory round: Lean's core library, already on this Mac** (dependencies explicit, several fields; used in LIVE1 and LIVE2, so exploratory only). No download.

|question|count|control|stop|
|---|---|---|---|
|**A. Accumulation** (capability 3 at most): are the rungs paid for in time?|for each notion or lemma T that many later ones use: what share of the parts T needs were already used for some *unrelated* target stated before T?|same dependency graph, uses re-dealt with every item's number of uses and its date kept|share not above the control: rungs exist only because the author knew the goal|
|**B. Way of discovering** (capability 4): does the *form* of steps carry over?|describe each step only by its form (which kind of move, how many parts, how they are put together), all names and contents wiped. Learn the frequencies of forms on field A. How many tries does that save on the first steps of field B?|(i) a learner that starts in B and adapts there; (ii) forms re-dealt at equal frequency; (iii) one short hint a person could write down|saving over (i) below one doubling on the first 20 steps, or not above (ii) or (iii)|

**First, both on made-up data:** once with stairs and shared forms built in (must be found), once without (must be refused). The real library is opened only after that.

## What it can and cannot say
- **One-sided.** People wrote the library, so it contains what people could reach. A pass does not show that nature comes with stairs. A failure of B would say: even where people built step by step, the form of their steps carries little into a new field, for this description of "form".
- "Form" is my choice of language. It is fixed before opening the data, and a second, coarser one is reported beside it.
- **Difference from [X17 gate A](../../results/X17/gateA/READING.md)** (closed, STOP): that asked whether links *between contents* save tries on physics formulas. Here contents are wiped, and only the form of steps is carried into another field. Its warning stands: for new structures the typical bill *rose* along the sequence (1,130 to 4,693 tries), because what is still new late is harder. So costs are compared at the same place of the sequence, never over time alone.
- Neither question tests a learner. If B passes, the learner with the arms of the ceiling note comes next. If it fails, a second collection from another field is the only reason to go on; [Metamath's database](https://github.com/metamath/set.mm) would be a candidate (public domain, some tens of megabytes by a rough estimate, not checked at the source) and would need the owner's yes.

**My odds before looking:** A passes .6; B passes .25. They go into the ledger, with the definitions of field, form and unrelated, before the first real number.
